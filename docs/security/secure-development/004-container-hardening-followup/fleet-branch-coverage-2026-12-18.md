# Feature 004 · Fleet · 2026-12-18

## Deutsch

**Lokaler Zwischenstand für T041.** Auf macOS ARM64 erreicht
`scripts/lib/agentic_workspace_fleet.py` **1.204 von 1.382 Zweigausgängen
(87,12 %)**. Für 85 % sind 1.175 nötig. Gegenüber dem
lokalen Q2/Q4-Zwischenstand mit 329 Zweigausgängen
ist der Quelltext des Moduls unverändert. 178 Zweigausgänge bleiben offen.

Drei weitere Fälle ergänzen die bestehende Fleet-Testsuite.
Die vier neuen Testmodule prüfen lokale Git-Zustände, die Zuordnung von
Arbeitskopien zu Prozessen, Berichte, CI-Regeln und die Rollout-Vorprüfung.
Sie nutzen temporäre Git-Repositories und simulieren Prozessidentitäten und
Provider-Antworten. Die Testfälle basieren zum Teil auf Home Baseline
`57814c8d`. Die Tests benötigen keinen Level-0-Klon. Alle 171 Fleet-Tests
bestanden. Ein separater Lauf dieser Tests erreichte dieselben
Zweigausgänge wie die gesamte Regression. Insgesamt bestanden 454 von 464 Tests. Zehn Fälle wurden
übersprungen, zwei für die Swift-Installation auf Linux, sieben mit
Level-0-Voraussetzung und einer für die separat aktivierbare Assurance-Matrix.

Die Quote bezieht sich auf das Fleet-Modul.
Inline-Programme, temporäre Quellkopien und nicht zugeordnete Kindprozesse
gehen nicht in diese Quoten ein. Shell-Prüfungen, die vollständige
Schnittstellenabdeckung und native Nachweise für Windows und Ubuntu/WSL2
bleiben offen. Die Messung erteilt keine Freigabe für Feature 004 oder ein Image.

## English

**Local interim result for T041.** On macOS ARM64,
`scripts/lib/agentic_workspace_fleet.py` covers **1,204 of 1,382 branch
outcomes (87.12%)**. The 85% threshold requires 1,175. The module source
is unchanged since the local Q2/Q4 measurement of
329 outcomes. 178 branch outcomes remain uncovered.

Three cases extend the existing Fleet suite.
Four new test modules cover local Git states, worktree ownership, reports,
CI rules and rollout preflight. They use temporary Git repositories and
simulate process identities and provider responses. Some cases are adapted
from Home Baseline `57814c8d`. No Level 0 checkout is needed for these tests.
All 171 Fleet tests passed. A separate run of these tests covered the same
branch outcomes as the full regression. Overall, 454 of 464 tests passed. Ten were
skipped, two for Linux Swift provisioning, seven requiring Level 0 and
one for the separate opt-in assurance matrix.

The ratio applies to the Fleet module. The measurements
exclude inline programs, temporary source copies and unattributed child
processes. Shell checks, full interface coverage and native Windows and
Ubuntu/WSL2 evidence remain open. No feature or image approval is implied.

## Messung / Measurement

- [Q2 und Q4 / Q2 and Q4](../../../../specs/004-container-hardening-followup/quickstart.md)
  und / and `scripts/tests/test_feature004_*.py` (13 modules), CPython 3.11.14,
  coverage.py 7.10.7 (`branch = true`, `parallel = true`, `patch = subprocess`).
- [Python-Dateien / Python files](coverage-modules.json) ·
  `files[path].summary.covered_branches / files[path].summary.num_branches`
- NIST SSDF · CWE Top 25 · T041–T046, T053, G004-04 open
- Dokumentationsauswirkung / Documentation impact · UpdateRequired
- Basis / Base · `4270c328c1f499b874241cd72873778f0128d801` + Fleet-Tests / Fleet tests
- Fleet SHA-256 · `e03482c86ef23e27f09b544e0762c55b109d94a526febf788c8594054ad25af7`
- Tests und Quellen / Tests and sources · `sources.sha256` · `7504b7c0ac2901f39494f4ec5c49d0e30ebc22f1043c1feabe989c3db733841b`
- Testlog / Test log · `tests.log` · `27e1e564af5dedcbc80a4f4052b474aacb608490033e5bd5789eb2e62e25974f`
- coverage.py · `coverage.json` · `08afab002fb4738765e184c31180d804b45b873214e0617a924369f5c4a6edd4`
- Fleet · `fleet/coverage.json` · `07bb21e433d4111e365745890de425f9c253b4e0b43d52716b16b2bc08a13ef5`
