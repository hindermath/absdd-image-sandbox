"""Mount-free offline Git and preset fixtures. Requires one explicit local image ID."""
import argparse
import json
from pathlib import Path
import re
import subprocess

LOCK = Path(__file__).resolve().parents[2] / "home-baseline.lock.json"
# Independent pin. The image must never supply its own expected digest.
PACKAGE_SHA256 = "ea2dd112aab42486b23cfec38b941c5257de7f0d39864b45f530d81b195150ab"

MANIFEST_SHA256 = "6ff4d5c5d10737cf26ec00b91b45bdbdd4863a13a5e2cff666ba198adaf86493"

# Executed before importing anything from the candidate. Keep this verifier
# external to /opt/home-baseline, including its manifest and package pins.
VERIFY = r"""
import hashlib, json
from pathlib import Path

def check_package(src, manifest_sha, package_sha):
    def read(name):
        path = src / name
        if not path.is_relative_to(src) or path.resolve() != path or not path.is_file():
            raise ValueError("Invalid package member")
        return path.read_bytes().replace(b"\r\n", b"\n")

    manifest = "scripts/config/agentic-toolchain-maintenance-files.json"
    raw = read(manifest)
    if hashlib.sha256(raw).hexdigest() != manifest_sha:
        raise ValueError("Wrong maintenance manifest")
    data = json.loads(raw)
    paths = {manifest, *data["referenceFiles"], *(row["path"] for row in data["files"]),
             "scripts/lib/maintenance_execution_context.py", "scripts/lib/maintenance_git_bundle.py",
             "scripts/config/agentic-workspace-fleet.json", "scripts/lib/maintenance_container_worker.py",
             "scripts/lib/secure-development-hardening.sh", "scripts/register-level2-repository.sh",
             "scripts/propagate-agentic-toolchain-maintenance.sh",
             "scripts/propagate-agentic-toolchain-maintenance.ps1"}
    paths.discard("scripts/config/maintenance-execution-contexts.json")
    bindings = {name: hashlib.sha256(read(name)).hexdigest() for name in sorted(paths)}
    digest = hashlib.sha256(json.dumps(bindings, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if digest != package_sha:
        raise ValueError("Wrong maintenance package")
    return bindings
"""

PROBE = r"""
import json, os, sys, subprocess, tempfile
from pathlib import Path
src=Path("/opt/home-baseline")
cache=Path("/opt/home-baseline-presets")
bindings=check_package(src,expected_manifest,expected_package)
assert len(bindings)==183
# The device decision belongs to the host. A standalone image is never
# sufficient authority for the Git entry point, even in check-only mode.
cli=subprocess.run([sys.executable,"-B",str(src/"scripts/lib/maintenance_execution_context.py"),
                    "git-sync","--check-only"],capture_output=True,text=True,timeout=30)
assert cli.returncode==2 and "Missing canonical Git sync decision" in cli.stderr, cli.stderr
print("PASS independent package check and standalone Git CLI refusal",flush=True)
sys.path.insert(0,str(src/"scripts/lib"))
import maintenance_execution_context as context
import maintenance_preset_repair as repair
import maintenance_container_worker as worker
assert os.geteuid()!=0 and not os.access(src,os.W_OK)
status=dict(s.split(":",1) for s in Path("/proc/self/status").read_text().splitlines() if ":" in s)
assert int(status["CapEff"].strip(),16)==0 and int(status["NoNewPrivs"])==1
assert os.statvfs("/").f_flag & os.ST_RDONLY and os.statvfs(src).f_flag & os.ST_RDONLY
assert {p.name for p in Path("/sys/class/net").iterdir()}=={"lo"}
assert len(list(cache.iterdir()))==15 and all(not os.access(f,os.W_OK) for f in [cache,*cache.iterdir()])
assert context.source_bindings(src)==bindings
context.verify_preset_inputs(src,bindings)
embedded=Path("/usr/local/share/absdd-image-sandbox/home-baseline.lock.json")
assert json.loads(embedded.read_bytes())==expected_lock
verify=subprocess.run(["python3","-B","-c",context.SOURCE_PROGRAM],input=json.dumps(dict(source=str(src),bindings=bindings,revision=expected_lock["commit"])),text=True,capture_output=True)
assert verify.returncode==0 and verify.stdout.strip()=="ready", verify.stderr
print("read-only, isolated, uid",os.geteuid(),"bindings",len(bindings),expected_package,flush=True)

with tempfile.TemporaryDirectory() as temp:
    root=Path(temp).resolve()
    os.environ.update(HOME=str(root),XDG_CACHE_HOME=str(root/"cache"),XDG_CONFIG_HOME=str(root/"config"),DOTNET_CLI_HOME=str(root))
    repo=root/"fixture"
    repo.mkdir()
    def git(*args):
        return subprocess.check_output(["git","-C",str(repo),*args],text=True).strip()
    git("init","-q")
    with subprocess.Popen(["git","-c","safe.directory="+str(src),"-C",str(src),"archive","HEAD",".agents",".specify",".github/agents",".github/prompts",".claude",".opencode"],stdout=subprocess.PIPE) as archive:
        subprocess.run(["tar","-xf","-","-C",str(repo)],check=True,stdin=archive.stdout)
        assert not archive.wait()
    registry=repo/repair.REGISTRY
    data=json.loads(registry.read_bytes())
    data["presets"]["constitution-governance"]["version"]="0.0.0"
    registry.write_text(json.dumps(data,indent=2))
    git("add","-f",".")
    git("-c","user.name=Fixture","-c","user.email=test@example.invalid","commit","-qm","fixture")
    git("update-ref","refs/remotes/origin/HEAD","HEAD")
    entry=dict(containerPath=str(repo),containerRoot=str(root),targetId="fixture",registry={})
    def phase(mode,flag,expected):
        query=dict(source=str(src),phase="preset-profiles",mode=mode,repairDrift=flag,defaultPresetProfile="constitution-fifteen-governance-presets",entries=[entry],bindings=bindings)
        probe=subprocess.run(["python3","-B","-c",context.PHASE_PROGRAM],input=json.dumps(query),capture_output=True,text=True,check=True)
        result=json.loads(probe.stdout)
        rec=result["records"][0]
        print(mode,flag,result['status'],rec.get("reason",""),flush=True)
        assert result["status"]==expected, str(rec.get("output",""))[-1200:]
        return result
    for mode in ("check-only","dry-run","update"):
        rec=phase(mode,False,"Blocked")["records"][0]
        if mode=="dry-run": assert rec["repairPreview"]["output"].count("replace ")==15
        assert not git("status","--porcelain")
    (repo/"untracked").touch()
    assert phase("update",True,"Blocked")["records"][0]["reason"]=="DirtyWorktreeRequiresReview"
    (repo/"untracked").unlink()
    assert phase("update",True,"Passed")["repaired"]
    phase("check-only",False,"Passed")
    subprocess.run(["pwsh","-NoProfile","-File",str(src/"scripts/install-spec-kit-governance-presets.ps1"),"-Repo",str(repo),"-CheckOnly"],check=True)
    assert not (repo/".specify/.preset-repair").exists()
    assert not git("diff","--cached","--name-only")
    a=data['presets']; b=json.loads(registry.read_bytes())['presets']
    for sh in ("specify","tasks","plan"):
        for root, leaf in ((".claude/skills", f"speckit-{sh}/SKILL.md"),(".agents/skills", f"speckit-{sh}/SKILL.md"),(".github/agents","speckit."+sh+".agent.md")):
            assert "C3A-/C5-Evidence-Vertrag" in (repo/root/leaf).read_text()
    with tempfile.TemporaryDirectory() as work:
        packages=repair.prepare(json.loads(repair.MATRIX.read_bytes())["presets"],json.loads(repair.LOCK.read_bytes())["presets"],cache,Path(work))
        errors=[]
        for name,folder in packages.items():
            for leaf in folder.rglob("*"):
                if not leaf.is_file():continue
                target=repo/repair.PRESETS/name/leaf.relative_to(folder)
                if target.is_file() and bool(leaf.stat().st_mode&0o111)!=bool(target.stat().st_mode&0o111):
                    errors.append(str(target.relative_to(repo)))
        print("mode mismatches",len(errors),errors[:4])
    assert not errors
    assert all(b[k]['registered_commands']==a[k]['registered_commands'] and b[k]['registered_skills']==a[k]['registered_skills'] for k in a)
    assert not git("diff","--check")
    print("PASS offline repair, no Git staging")

"""


GIT_FIXTURE = r"""
import datetime, hashlib, io, uuid
import maintenance_git_bundle as bundle

# Use registry metadata only. The full history is made locally inside /tmp.
fleet=json.loads((src/"scripts/config/agentic-workspace-fleet.json").read_bytes())
target,=[t for t in fleet["targets"] if t["id"]=="secure-casetracker-go"]
branch=target["defaultBranch"]
ref="refs/heads/"+branch
with tempfile.TemporaryDirectory() as temp:
    sandbox=Path(temp).resolve()
    os.environ.update(HOME=str(sandbox),XDG_CONFIG_HOME=str(sandbox/"config"))
    root=sandbox/"projects"
    root.mkdir()
    repo=root/target["path"].split("/")[1]
    fixture=sandbox/"fixture"
    fixture.mkdir()
    def git_at(path,*args):
        return bundle.git_command(path,list(args)).strip()
    git_at(fixture,"init","-q","--template=","-b",branch)
    (fixture/".gitignore").write_text("cache\n")
    git_at(fixture,"add",".gitignore")
    for index in (1,2):
        if index==2:
            (fixture/"cache").mkdir()
            (fixture/"cache"/"entry").write_text("new")
            git_at(fixture,"add","-f","cache/entry")
        (fixture/"demo.txt").write_text(str(index))
        git_at(fixture,"add","demo.txt")
        git_at(fixture,"-c","user.name=Fixture","-c","user.email=test@example.invalid",
               "commit","-qm","fixture")
        head=git_at(fixture,"rev-parse","HEAD")
        package=sandbox/f"demo-{index}.bundle"
        git_at(fixture,"bundle","create",str(package),ref)
        contents=package.read_bytes()
        run_id=str(uuid.uuid4())
        snapshot=dict(schemaVersion=1,runId=run_id,targetId=target["id"],
                      url=target["remote"],defaultBranch=branch,refs={ref:head},
                      createdAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      bundleSha256=hashlib.sha256(contents).hexdigest())
        request=dict(root=str(root),repository=str(repo),target=target,source=str(src),
                     runId=run_id,snapshot=snapshot,bindings=bindings)
        def run(stage,expectedBefore=None):
            # Exercise the actual worker bootstrap, framing and source binding.
            payload=dict(request,stage=stage,dryRun=stage=="verify",expectedBefore=expectedBefore)
            result=subprocess.run([sys.executable,"-I","-B","-c",context.GIT_PROGRAM],
                                  input=json.dumps(payload).encode()+b"\n"+contents,
                                  capture_output=True,timeout=60)
            assert result.returncode==0, result.stderr[-1000:]
            return json.loads(result.stdout)
        def expect_refusal():
            try:
                payload=dict(request,stage="verify",dryRun=True,expectedBefore=None)
                bundle.receive_git_sync(payload,io.BytesIO(contents))
            except bundle.BundleError:
                return
            raise AssertionError("Unsafe update was accepted")
        preview=run("verify")
        assert preview["status"]=="Verified" and preview["head"]==head
        if index==1:
            assert preview["before"] is None and not repo.exists()
        else:
            assert preview["before"]==previous==git_at(repo,"rev-parse","HEAD")
            assert git_at(repo,"rev-parse","@{upstream}")==previous
            marker=repo/"untracked"
            marker.write_text("keep")
            expect_refusal()
            assert marker.read_text()=="keep" and git_at(repo,"rev-parse","HEAD")==previous
            marker.unlink()
            ignored=repo/"cache"
            ignored.write_text("keep")
            assert not git_at(repo,"status","--porcelain")
            expect_refusal()
            assert ignored.read_text()=="keep" and git_at(repo,"rev-parse","HEAD")==previous
            ignored.unlink()
        result=run("apply",expectedBefore=preview["before"])
        assert result["status"]=="Synced" and result["head"]==head
        assert git_at(repo,"rev-parse","HEAD")==git_at(repo,"rev-parse","@{upstream}")==head
        assert (repo/"demo.txt").read_text()==str(index)
        if index==2:
            assert (repo/"cache"/"entry").read_text()=="new"
        assert not git_at(repo,"status","--porcelain")
        previous=head
    assert run("verify")["before"]==head
    snapshot["bundleSha256"]="0"*64
    expect_refusal()
    assert git_at(repo,"rev-parse","HEAD")==head
    print("PASS offline Git clone, clean fast-forward, dirty, ignored path and digest refusal")
"""


def probe_program():
    lock = json.loads(LOCK.read_bytes())
    if (not isinstance(lock, dict) or
            set(lock) != {"schemaVersion", "source", "refType", "commit", "license"} or
            type(lock["schemaVersion"]) is not int or lock["schemaVersion"] != 2 or
            lock["refType"] != "commit" or lock["license"] != "MIT" or
            lock["source"] != "https://github.com/hindermath/home-baseline.git" or
            not isinstance(lock["commit"], str) or not re.fullmatch(r"[a-f0-9]{40}", lock["commit"])):
        raise ValueError("Invalid host commit lock")
    pins = f"expected_lock={lock!r}\nexpected_package={PACKAGE_SHA256!r}\nexpected_manifest={MANIFEST_SHA256!r}\n"
    return pins + VERIFY + PROBE + GIT_FIXTURE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image_id", help="Local 64-digit Podman image ID")
    image = parser.parse_args().image_id
    if not re.fullmatch(r"[a-f0-9]{64}", image):
        parser.error("Use a full local image ID without a tag or prefix")
    subprocess.run(["podman", "run", "--pull=never", "--rm", "-i", "--network=none",
                    "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
                    "--user", "adedev", "--entrypoint", "python3", image, "-I", "-B", "-"],
                   check=True, input=probe_program().encode("utf-8"), timeout=1800)


if __name__ == "__main__":
    main()
