#!/usr/bin/env python3
"""Synthetic Linux-container proof for Codex process isolation; no model turn."""
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def main():
    if sys.platform != "linux" or os.getuid() != 1655 or os.environ.get(
            "LP7_ISOLATED_RUNTIME_TEST") != "1":
        raise SystemExit("Requires the explicitly isolated ARM64 test container.")
    marker_name = "LP7_OUTER_SENTINEL_TOKEN"
    marker_value = "LP7_SYNTHETIC_6726"
    marker = f"{marker_name}={marker_value}".encode("ascii")
    environment = dict(os.environ)
    environment[marker_name] = marker_value
    parent_namespace = os.readlink("/proc/self/ns/pid")
    outer = subprocess.Popen([sys.executable, "-c", "import time;time.sleep(120)"],
                             env=environment)
    try:
        positive = False
        for _ in range(40):
            try:
                positive = marker in Path(f"/proc/{outer.pid}/environ").read_bytes()
            except FileNotFoundError:
                pass
            if positive:
                break
            time.sleep(0.025)
        if not positive:
            raise RuntimeError("Synthetic outer-process positive control failed")
        print(json.dumps({"positive_control": True, "uid": os.getuid(),
                          "architecture": os.uname().machine}), flush=True)
        child = """
import json,os
from pathlib import Path
marker = OUTER_MARKER
visible = False
for p in Path("/proc").glob("[0-9]*/environ"):
    try:
        visible |= marker in p.read_bytes()
    except (PermissionError, FileNotFoundError, ProcessLookupError):
        pass
separate = os.readlink("/proc/self/ns/pid") != PARENT_NAMESPACE
print(json.dumps({"outer_sentinel_visible":visible,"separate_pid_namespace":separate}))
raise SystemExit(0 if separate and not visible else 90)
""".replace("PARENT_NAMESPACE", repr(parent_namespace)).replace("OUTER_MARKER", repr(marker))
        result = subprocess.run(["codex", "sandbox", "--", sys.executable, "-c", child],
                                capture_output=True, text=True, timeout=60)
        print(json.dumps({"codex_exit": result.returncode, "stdout": result.stdout,
                          "stderr": result.stderr}), flush=True)
        if result.returncode != 0:
            raise SystemExit(result.returncode)
        row = json.loads(result.stdout)
        if row != {"outer_sentinel_visible": False, "separate_pid_namespace": True}:
            raise RuntimeError("Unexpected isolation result")
    finally:
        outer.terminate()
        outer.wait(timeout=5)


if __name__ == "__main__":
    main()
