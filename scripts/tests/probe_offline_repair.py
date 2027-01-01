"""Mount-free offline repair fixture. Requires one explicit local image ID."""
import argparse
import re
import subprocess

PROBE = r"""
import json, os, sys, subprocess, tempfile
from pathlib import Path
src=Path("/opt/home-baseline")
cache=Path("/opt/home-baseline-presets")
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
bindings=context.source_bindings(src)
context.verify_preset_inputs(src,bindings)
assert context.source_binding_sha256(bindings)=="a1b6e82c7be22b75d20ff92088a079450b087110e9bb3070e58fc2d1f9cc79ee"
verify=subprocess.run(["python3","-B","-c",context.SOURCE_PROGRAM],input=json.dumps(dict(source=str(src),bindings=bindings,revision="4e82a9c29ccd0075b49626303c4b95c6ce7005f8")),text=True,capture_output=True)
assert verify.returncode==0 and verify.stdout.strip()=="ready", verify.stderr
print("read-only, isolated, uid",os.geteuid(),"bindings",len(bindings),context.source_binding_sha256(bindings),flush=True)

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image_id", help="Local 64-digit Podman image ID")
    image = parser.parse_args().image_id
    if not re.fullmatch(r"[a-f0-9]{64}", image):
        parser.error("Use a full local image ID without a tag or prefix")
    subprocess.run(["podman", "run", "--pull=never", "--rm", "-i", "--network=none",
                    "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
                    "--user", "adedev", "--entrypoint", "python3", image, "-I", "-B", "-"],
                   check=True, input=PROBE.encode("utf-8"), timeout=1800)


if __name__ == "__main__":
    main()
