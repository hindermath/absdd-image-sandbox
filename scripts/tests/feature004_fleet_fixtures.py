"""Shared synthetic inventory and isolated module loader for Feature 004."""

import importlib.util
import pathlib


ROOT = pathlib.Path(__file__).resolve().parents[2]
ENGINE_PATH = ROOT / "scripts/lib/agentic_workspace_fleet.py"

# Adapted from home-baseline 57814c8d with a synthetic local inventory.
FIXTURES = pathlib.Path(__file__).resolve().with_name("feature004-fleet")


def manifest(profiles):
    targets = [
        {"id": row["repositoryId"], "active": True, "kind": "git-repository",
         "defaultBranch": "main", "remote": f"https://github.com/example/{row['repositoryId']}.git"}
        for row in profiles["assignments"] if row["repositoryId"] != "home-baseline"
    ]
    targets.append({"id": "spec-kit-preset-projects", "active": True, "kind": "collection"})
    return {"targets": targets}


def load_engine():
    spec = importlib.util.spec_from_file_location("agentic_workspace_fleet", ENGINE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module
