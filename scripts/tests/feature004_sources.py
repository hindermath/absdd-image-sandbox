"""Use reviewed amendments for live tests without rewriting measured coverage."""
import json
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[2] / "docs/security/secure-development/004-container-hardening-followup"
AMENDMENT = json.loads((EVIDENCE / "daybreak-source-amendment.json").read_bytes())


def current_pin(path, historical):
    record = AMENDMENT["changedSources"].get(path)
    if record is None:
        return historical
    if (historical != record["historicalSha256"] or
            record["status"] != "PendingRemeasurement" or
            AMENDMENT["currentCoverageClaim"] is not None):
        raise ValueError(f"Unverified measurement transition for {path}")
    return record["currentSha256"]
