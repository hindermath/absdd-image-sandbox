"""Conservative Bash outcome probes. Operates on bytes of isolated test copies only.

Use tree-sitter==0.25.2 and tree-sitter-bash==0.25.0 with CPython 3.11.
No command text, arguments, or expansion results are emitted to the trace.
The preliminary register deliberately leaves uninstrumented sites outstanding.
"""
from __future__ import annotations

import ast
import collections
import hashlib
import re
import subprocess

from tree_sitter import Language, Parser
import tree_sitter_bash


def digest(data):
    return hashlib.sha256(data).hexdigest()


def walk(node):
    yield node
    for child in node.children:
        yield from walk(child)


# Status probes are placed *after* the actual test. They emit its integer
# result and return that same status. Event probes use a separate code path
# so a nonzero incoming status cannot trip errexit on entry to a case arm.
PRELUDE = b"""
__ade004_result() {
  printf '%s %s %s\\n' "$BASHPID" "$1" "$2" >&"$ADE004_TRACE"
  return "$1"
}
__ade004_event() {
  printf '%s 0 %s\\n' "$BASHPID" "$1" >&"$ADE004_TRACE"
}
__ade004_choice() {
  if [[ -n "$1" ]]; then __ade004_event "$2"; else __ade004_event "$3"; fi
}
"""


def python_fragment(node):
    """Recognize Python as data in the parent and as code in the child."""
    if node.type == "heredoc_body":
        redir = node.parent
        header = redir.parent.text.split(b"\n", 1)[0]
        if re.search(rb"\bpython[03.]*\b", header) or re.match(rb"<<-?\s*['\"]?PY(?:THON)?\b", redir.text):
            return node.text, node.start_point.row + 1, redir.start_point.row + 1, "Heredoc"
    if node.type in ("raw_string", "string") and node.parent.type == "command":
        leader = node.parent.text[:node.start_byte - node.parent.start_byte]
        if re.search(rb"\bpython[03.]*(?:\s+-I)?\s+-c\s*$", leader):
            return node.text[1:-1], node.start_point.row + 1, node.start_point.row + 1, "Literal"
    return None


# Only literal, reviewed Python fragments with no shell expansion get
# child probes. Replacing a test with its truth value evaluates it once.
CHILD_PROBE = b"""
def __ade004_truth(value, key):
    import os
    result = bool(value)
    os.write(int(os.environ["ADE004_TRACE"]), ("%d %d %d" % (os.getpid(), int(not result), key)).encode() + bytes([10]))
    return result
"""
TRACED_CHILDREN = {
    "scripts/lib/hg-forgejo.sh": {18},
    "scripts/templates/antigravity-statusline.sh": {4},
    "scripts/setup-antigravity-settings.sh": {43},
}


def parser_input(path, source):
    """Mask lexemes unsupported by this grammar. Never execute the masked bytes."""
    if path == "scripts/hooks/pre-push":
        # Escaped quote inside a constant regex swallows the remaining file.
        source = re.sub(rb'(?m)^secret_content_regex="([^\n]*)"$',
                        lambda m: b'secret_content_regex="' + b'x' * len(m[1]) + b'"', source)
    if path.startswith(".specify/scripts/bash/"):
        source = source.replace(b"$((10#$", b"$((   $").replace(b"${s:$i:1}", b"${s: i:1}")
    return source


def expansion_context(node):
    """Return a prefix location only when the expansion is reached unconditionally.

    Never evaluate a fallback or inspect a value. The shell can test presence
    with ${name+x}, or presence and non-emptiness with ${name:+x}. Limit
    this to plain names and positions in reviewed, status-independent contexts.
    """
    match = re.match(rb"\$\{([A-Za-z_][A-Za-z_0-9]*|[1-9][0-9]*)(:?[-+?=])", node.text)
    if not match or node.has_error:
        return None
    name, op = match.groups()
    if name in (b"_", b"PIPESTATUS", b"LINENO", b"RANDOM", b"SRANDOM", b"SECONDS"):
        return None
    # Reject nested defaults, substitutions, computed subscripts and operands
    # after other expansions. An earlier operation might mutate the variable.
    value = node
    if node.parent.type == "string" and node.parent.text == b'"' + node.text + b'"':
        value = node.parent
    if value.parent.type == "array" and re.fullmatch(rb"\(\s*[-\w]+\s+", value.parent.text[
            :value.start_byte - value.parent.start_byte]):
        value = value.parent
    statement = value.parent
    if statement.type == "variable_assignment" and statement.child_by_field_name("value") == value:
        if statement.children[0].type != "variable_name":
            return None
        if statement.parent.type == "declaration_command":
            if len(statement.parent.children) != 2:
                return None
            statement = statement.parent
    elif statement.type == "binary_expression" and statement.children[0] == value:
        if statement.parent.type != "test_command":
            return None
        statement = statement.parent
    elif statement.type != "case_statement" or statement.children[1] != value:
        return None
    if statement.parent.type not in ("program", "compound_statement", "case_item", "do_group",
                                     "if_statement", "elif_clause", "else_clause", "while_statement"):
        return None
    if statement.has_error or re.search(rb"\$\{?(?:\?|PIPESTATUS|_\b)", statement.text):
        return None
    return statement.start_byte, name, op


def collect(path, source, bash, child_sources=None):
    """Return inventory, synthetic-only copy and trace-index-to-outcome map."""
    masked = parser_input(path, source)
    if len(masked) != len(source) or source.count(b"\n") != masked.count(b"\n"):
        raise ValueError("Invalid source offsets")
    tree = Parser(Language(tree_sitter_bash.language())).parse(masked)
    sites, regions, gaps, index = [], [], [], []
    counters = collections.Counter()
    insert = collections.defaultdict(list)

    def site(kind, line, outcomes=("taken", "other-or-failure"), *, child=False):
        key = f"{path}:{line}:{kind}"
        counters[key] += 1
        identifier = key if counters[key] == 1 else f"{key}:{counters[key]}"
        item = dict(id=identifier, line=line, construct=kind, candidateOutcomes=list(outcomes),
                    reviewStatus="NestedPythonCandidate" if child else "BashParserCandidate")
        if not child:
            sites.append(item)
        return item

    def probe(offset, item, ok, fail=None, lead=b"", tail=b""):
        number = len(index)
        index.append((item["id"], ok, fail))
        call = b'__ade004_result "$?" ' if fail else b"__ade004_event "
        insert[offset].append(lead + call + str(number).encode() + tail)

    def nested(node, data, start, launch, form):
        enabled = launch in TRACED_CHILDREN.get(path, set())
        if enabled:
            child_offset = node.start_byte + int(form == "Literal")
            if source[child_offset:child_offset + len(data)] != data:
                raise ValueError("Child source mismatch")
            lines = data.splitlines(keepends=True)
            insert[child_offset].append(CHILD_PROBE)
        decisions = []
        end = start + max(0, len(data.splitlines()) - 1)
        try:
            body = ast.parse(data)
        except (ValueError, SyntaxError):
            gaps.append(f"{start}:nested-python-syntax")
        else:
            for stmt in ast.walk(body):
                if isinstance(stmt, (ast.If, ast.IfExp, ast.While, ast.For, ast.ExceptHandler,
                                     ast.Assert, ast.Match, ast.BoolOp, ast.comprehension)):
                    count = len(stmt.values) - 1 if isinstance(stmt, ast.BoolOp) else 1
                    for _ in range(count):
                        child_line = getattr(stmt, "lineno", getattr(getattr(stmt, "iter", None), "lineno", 1))
                        item = site("python-child", start + child_line - 1, child=True)
                        decisions.append(item)
                        if enabled and isinstance(stmt, (ast.If, ast.IfExp, ast.While, ast.Assert)):
                            test = stmt.test
                            first = child_offset + sum(map(len, lines[:test.lineno - 1])) + test.col_offset
                            last = child_offset + sum(map(len, lines[:test.end_lineno - 1])) + test.end_col_offset
                            insert[first].append(b"__ade004_truth((")
                            insert[last].insert(0, b"), " + str(len(index)).encode() + b")")
                            index.append((item["id"], "taken", "other-or-failure"))
        record = dict(parentPath=path, parentSourceHash=digest(source), launcherLine=launch,
                      firstChildLine=start, lastChildLine=end, language="Python",
                      normalizedChildSha256=digest(data.replace(b"\r\n", b"\n")),
                      sourceForm=form, decisionSites=decisions,
                      candidateOutcomeCount=sum(len(s["candidateOutcomes"]) for s in decisions),
                      extractionStatus="Python test probes available. Other outcomes remain open." if enabled else
                      "Python source inventory only. Runtime outcomes remain open.")
        if form == "Heredoc":
            record["closingLine"] = end + 1
        if child_sources is not None:
            key = path, launch
            offset = node.start_byte + int(form == "Literal")
            if key in child_sources or source[offset:offset + len(data)] != data:
                raise ValueError("Ambiguous inline Python source")
            child_sources[key] = (record, data)
        regions.append(record)

    for node in walk(tree.root_node):
        line, kind = node.start_point.row + 1, node.type
        if node.is_error or node.is_missing:
            gaps.append(f"{line}:parse-{kind}")
            continue
        fragment = python_fragment(node)
        if fragment:
            nested(node, *fragment)
        if kind in ("if_statement", "elif_clause", "while_statement"):
            rule = site(node.children[0].type, line)
            boundary = next((i for i, c in enumerate(node.children) if c.type in ("do_group", "then")), None)
            if boundary is None:
                gaps.append(f"{line}:condition")
                continue
            conditions = [c for c in node.children[1:boundary] if c.is_named and c.type != "comment"]
            if conditions and not conditions[-1].has_error and b"<<" not in conditions[-1].text:
                probe(conditions[-1].end_byte, rule, "taken", "other-or-failure", b"; ")
        elif kind == "list":
            op = next((c for c in node.children if c.type in ("&&", "||")), None)
            rule = site("conditional-chain", op.start_point.row + 1 if op else line)
            left = node.children[0]
            # Do not regroup a cascade or pipeline: that can change &&/|| and ! precedence.
            supported = left.type in ("command", "test_command", "negated_command", "subshell")
            if left.type == "redirected_statement" and left.children[0].type == "command":
                supported = b"<<" not in left.text
            if left.type == "variable_assignment" and left.text == b"_paths_output=$(get_feature_paths)":
                # Single reviewed assignment. The enclosing group preserves the
                # exit status of the path resolver before the eval boundary.
                supported = True
            if op and supported and not left.has_error:
                insert[left.start_byte].append(b"{ ")
                choices = ("taken", "other-or-failure")
                if op.type == "||":
                    choices = choices[::-1]
                probe(left.end_byte, rule, *choices, lead=b"; ", tail=b"; }")
        elif kind in ("for_statement", "c_style_for_statement"):
            rule = site(node.children[0].type, line)
            group = next((c for c in node.children if c.type == "do_group"), None)
            if group and group.children[0].type == "do":
                probe(group.children[0].end_byte, rule, "taken", lead=b" ", tail=b"; ")
                # Break, return and exhaustion cannot be conflated.
        elif kind == "case_statement":
            arms = [c for c in node.children if c.type == "case_item"]
            outcomes = []
            default = False
            for arm in arms:
                key = f"arm:{arm.start_point.row + 1}"
                if key in outcomes:
                    key += f":{arm.start_point.column + 1}"
                outcomes.append(key)
                if re.match(rb"^\(?\s*\*\s*\)", arm.text):
                    default = True
            if not default:
                outcomes.append("unmatched-or-default")
            rule = site("case", line, outcomes)
            for arm, outcome in zip(arms, outcomes):
                stop = next((c for c in arm.children if c.type == ")"), None)
                if stop:
                    probe(stop.end_byte, rule, outcome, lead=b" ", tail=b"; ")
            if not default and arms and arms[-1].text.endswith(b";;") and node.children[-1].type == "esac":
                probe(node.children[-1].start_byte, rule, "unmatched-or-default", lead=b"*) ", tail=b";; ")
        elif kind in ("binary_expression", "binary_expression_statement") and any(
                c.type in ("&&", "||") for c in node.children):
            site("conditional-chain", line)
        elif kind == "expansion" and any(c.type in (":-", ":+", ":?", ":=", "-", "+", "?", "=")
                                          for c in node.children):
            rule = site("parameter-expansion", line)
            context = expansion_context(node)
            if context is None:
                gaps.append(f"{rule['id']}:unprobed-context")
                continue
            offset, name, op = context
            # 'taken' means the operator selected its word, including error
            # and assignment forms. Skip cases stay Open, never infer hits.
            number = len(index)
            outcomes = ("taken", "other-or-failure")
            if not op.endswith(b"+"):
                outcomes = outcomes[::-1]
            index.extend((rule["id"], outcome, None) for outcome in outcomes)
            check = b":+x" if op.startswith(b":") else b"+x"
            insert[offset].append(b'__ade004_choice "${' + name + check + b'}" %d %d; ' %
                                  (number, number + 1))
        elif kind == "command" and node.children[0].text == b"trap":
            rule = site("trap-handler", line, ("handler", "other-or-failure"))
            # Count only a real invocation of a literal cleanup handler.
            # Registration, cancellation, and lack of an event prove no outcome.
            if re.fullmatch(rb"""trap 'rm -r?f (?:-- )?(?:"\$\{?\w+\}?" ?)+' EXIT""", node.text):
                probe(node.children[1].start_byte + 1, rule, "handler", tail=b"; ")
            else:
                gaps.append(f"{rule['id']}:unprobed-handler")
        elif kind == "command" and node.children[0].text == b"eval":
            gaps.append(f"{line}:dynamic-eval")

    parts, last = [], 0
    for pos in sorted(insert):
        parts.append(source[last:pos])
        parts.extend(insert[pos])
        last = pos
    parts.append(source[last:])
    traced = b"".join(parts)
    if subprocess.run([bash, "-n"], input=traced, capture_output=True, env={}, timeout=10).returncode:
        # Keep the whole denominator, with no synthetic hits on unparseable probes.
        gaps.append("instrumented-syntax")
        traced, index = source, []
    candidates = [s for group in [sites] + [r["decisionSites"] for r in regions] for s in group]
    possible = [s["id"] + ":" + outcome for s in candidates for outcome in s["candidateOutcomes"]]
    record = dict(path=path, sourceHash=digest(source), decisionSites=sites,
                  nestedExecutableRegions=regions, unmeasuredNestedRegionCount=len(regions),
                  possibleOutcomes=possible, candidateOutcomeCount=len(possible),
                  branchDenominator=len(possible), parserGaps=gaps,
                  parserInputMasked=masked != source)
    return record, traced, index
