# Validation Guide: Geplante Prüfung / Planned Validation

DE: **Alle Befehle unten sind spätere Prüfanweisungen, hier nicht ausgeführt.**
Zuerst Tasks erstellen, Analyze und ausdrückliche Implementierungs-/Runtime-
Autorität einholen. Ein roter Test bestätigt den Fehler nur in isolierter
Fixture. Nie globale Maintenance, persönliche Agentenzustände oder den laufenden
Lerncontainer als Testfixture verwenden. Repo-Wurzel ist das aktuelle Checkout
der Sandbox, nicht Level-0 oder ein Produktrepo. Vor jeder Gruppe Quellen/
Revision und Schreibumfang bestätigen.
EN: **Commands below are future instructions, not executed results.** First
generate tasks, analyze readiness and obtain implementation/runtime authority.
Use isolated fixtures, never global maintenance, personal state or the live
learner service. Work from this sandbox checkout and verify input/write scope.

## Voraussetzungen / Prerequisites

DE: Host mit Git, Bash, Python 3 und PowerShell 7 (`-NoProfile`), jq,
podman-compose und geprüften vorhandenen Helfern. Coverage.py, Pester und
weitere Messwerkzeuge nur in gesondert freigegebener gepinnter Testumgebung;
kein automatischer Download beim Test. Versions-/Capabilityfehler als fehlende
Voraussetzung melden, keine Upgrades oder echte Anmeldung nachholen.
Für Runtime separat funktionierender nativer Podman, freier Platz, eigene
Wegwerf-Volumes und Image-ID. Anleitungen gelten erst nach Implementierung
der im [CLI-Vertrag](contracts/cli.md) markierten Erweiterungen.
EN: Require local tools and pinned isolated measurement dependencies. Do not
install them implicitly, upgrade software or sign in to make a check pass.
Runtime additionally requires authorized native Podman and disposable state.
Planned CLI extensions must exist before their commands can be used.

## Q1: Eingabefrische / Input Freshness

DE: Host, Bash aus Repo-Wurzel; kein Container nötig. Bestehende Validatoren
lesen Ziele, Quellen und Review. Erwartung am 26.12.2026 auf Basis von
`9d63f04` sind Exit 0, 323 Quellbindungen der vier aktiven Intakes und
Ready-Reihenreview. Fehler: stoppen, Drift benennen; nicht eigenmächtig
Receipts erneuern. Auch Spec-/Plan-Hash und Clarifications beim Übergang zu
Tasks/Implementierung neu binden.
EN: Host Bash, repository root, no container. For `9d63f04` on 26 December
2026 expect 323 active bindings and a current
review, exit 0. Stop/report drift rather than regenerate receipts silently;
bind current spec/plan hashes at subsequent phase boundaries.

```bash
bash .specify/presets/intake-authoring-governance/scripts/validate-intake-authoring-receipt.sh --receipt specs/intake-authoring-receipts/secure-development-container-hardening.json --repo .
bash .specify/presets/intake-review-governance/scripts/validate-intake-review-result.sh --result specs/intake-review-results/sandbox-development-lifecycle.json --repo .
```

DE: Gleichwertiger Receipt-Einstieg auf Host-PowerShell 7:
EN: Equivalent host PowerShell receipt entry:

```powershell
pwsh -NoProfile -File .specify/presets/intake-authoring-governance/scripts/validate-intake-authoring-receipt.ps1 -Receipt specs/intake-authoring-receipts/secure-development-container-hardening.json -Repo .
pwsh -NoProfile -File .specify/presets/intake-review-governance/scripts/validate-intake-review-result.ps1 -Result specs/intake-review-results/sandbox-development-lifecycle.json -Repo .
```

## Q2: Isolierte Regressionen / Isolated Regressions

DE: Host-Bash; Tests müssen HOME, Binärpfade, Netz und Fake-Compose isolieren.
Kein `maintain-agentic-*` direkt auf dem echten Host ausführen. Die bestehenden
Tests gezielt um Retention, neuen Feature-Kontext und Read-only-Vertrag ergänzen.
Die beiden letzten Module prüfen Retention und die Feature-Verträge.
Erwartung: positive Fälle erfolgreich, negative Fälle weisen die konkret
erwartete Ablehnung nach. Unerwarteter Timeout bleibt Fehler, keine Erhöhung.
EN: Host Bash with isolated fixtures, never direct real maintenance. Extend
the current suites with retention and feature contract tests. Negative behavior
must be asserted, not ignored. An unexpected timeout remains a failure.

```bash
python3 -m unittest scripts.tests.test_audit_storage_metadata scripts.tests.test_audit_shutdown_fail_closed scripts.tests.test_agent_prompt_dispatchers scripts.tests.test_opencode_v2_policy
python3 -m unittest scripts.tests.test_toolchain_version_pins scripts.tests.test_container_architecture scripts.tests.test_home_baseline_reference_pin scripts.tests.test_specify_container_patch
python3 -m unittest scripts.tests.test_linux_maintenance_hardening scripts.tests.test_workspace_storage_maintenance scripts.tests.test_maintenance_execution_context
python3 -m unittest scripts.tests.test_secure_development_container_hardening scripts.tests.test_pre_push_secret_policy scripts.tests.test_gitleaks_swift_fingerprint
python3 -m unittest scripts.tests.test_audit_retention scripts.tests.test_hardening_followup
```

DE: Auf Windows dieselben Python-Testmodule, plattformspezifische Skips
sichtbar halten; gezielte native Reparse-/PWS-Fälle ergänzen. Testaufzeichnung
enthält echte Zahl ausgeführter/übersprungener Fälle, Interpreter und Exitcode.
REV-TEST-TIMING bleibt samt realem stderr-/Capability-/Pfadschwärzungs- und
Timeout-Test erhalten; direkte `/bin/sh`-Prozesse, keine Launcher-Kette.
EN: Windows uses the same modules plus native reparse/PowerShell cases; record
skips, actual test counts, interpreter and exits. Preserve deterministic and
real-process timing/integration checks without launcher chains or new budgets.

DE: Mindest-Retention-Fixtures: eingefrorener UTC-Tag, Datum -31/-30/-29,
heute und Zukunft, ungültiger Name, Schaltjahr/Monatswechsel, Datei mit anderem
mtime, Unterverzeichnis, Symlink/Reparse-Point, geänderter Pfad, Exportfehler,
Löschfehler und Down-Fehler. Erfolgreicher Export vor Entfernung; nie private
DB-Inhalte lesen. Zusätzlich fehlenden/leeren Export, echten Null-Sitzungs-
Metadatennachweis, konkurrierenden Wrapper, fremde/verwaiste Sperre,
Teillöschung und idempotenten Wiederanlauf spezifizieren. Bereits entfernte
alte Metadaten sind kein erhalten gebliebener Bestand; Restdaten/Volumes
bleiben geschützt, Vorschau erwirbt keine Sperre. Normales Stoppen erhält
alle sechs Volumes. Down-Argumente
mit Leerzeichen/Unicode/Optionszeichen bleiben unverändert.
EN: Cover boundary dates, calendar edges, filenames/mtime, links/path races,
phase failures and argument identity, including absent/empty export, honest
zero-session metadata, concurrent/foreign/stale locks, partial deletion and
retry. Preview never acquires locks. Export precedes deletion; preserve
remaining data/volumes without inventing rollback or reading private payloads.

## Q3: Statische Konfiguration und Vorschau / Static Configuration and Preview

DE: Host-Bash, keine laufende Machine erforderlich für config. Effektive
Konfiguration nicht in Logs drucken; lokale Pfade/Envwerte könnten privat
sein. Default, Baseline-Override und optionale Read-only-Variante getrennt
prüfen; optionalen Pfad durch eigenen öffentlichen/synthetischen Testcheckout
ersetzen. Geplante neue Datei/Flags erst nach Implementierung verwenden.
EN: Host Bash, no running machine for config. Suppress raw config values;
test default and optional overrides independently with a safe test checkout.
Only use newly planned files/options once implemented.

```bash
podman-compose config >/dev/null
HOME_BASELINE_DIR=/path/to/test-home-baseline-source podman-compose -f compose.yml -f compose.home-baseline.yml config >/dev/null
podman-compose -f compose.yml -f compose.read-only.yml config >/dev/null
bash scripts/compose-down-with-audit.sh --podman --dry-run
bash scripts/test-ade-sandbox-hardening.sh --feature-directory specs/004-container-hardening-followup --mode Static --dry-run
```

```powershell
pwsh -NoProfile -File scripts/compose-down-with-audit.ps1 -Engine podman -WhatIf
pwsh -NoProfile -File scripts/test-ade-sandbox-hardening.ps1 -FeatureDirectory specs/004-container-hardening-followup -Mode Static -WhatIf
```

DE: Erwartung: config Exit 0; Vorschauen zeigen geplante Schritte mit null
Schreib-/Runtimeaktionen und keinem als bestanden ausgegebenen Test. Fehlende
Option/Datei: erst Implementierungsstand prüfen, niemals unkontrolliert starten.
EN: Expect valid config and zero-action previews, not test success. Missing
extensions require checking implementation state, never a real fallback run.

## Q4: Coverage / Coverage

DE: Host-Bash, isolierte Testumgebung mit zuvor gebundener coverage.py-Version.
Die exakten Tests stammen aus Q2 plus den Fixture-Tests für den gesamten
[namentlichen Nenner](coverage-scope.md). `--source` allein ist kein vollständiger
Nenner: JSON nachträglich auf alle erwarteten Dateien/Quellhashes prüfen und
Subprozesse/Inline-Programme zuordnen. Messartefakte im temporären Verzeichnis,
nicht als aktuelle Freigabe ins Repo schreiben.
EN: Use a pre-bound isolated measurement environment and Q2 plus fixtures for
the complete named scope. Verify actual files/hashes and child/inline programs;
source configuration alone does not establish complete measurement.

```bash
measure_dir="$(mktemp -d "${TMPDIR:-/tmp}/ade004-coverage.XXXXXX")"
COVERAGE_FILE="$measure_dir/.coverage" python3 -m coverage run --branch --source=scripts,spec-kit -m unittest scripts.tests.test_linux_maintenance_hardening scripts.tests.test_agent_prompt_dispatchers scripts.tests.test_audit_storage_metadata scripts.tests.test_audit_shutdown_fail_closed scripts.tests.test_audit_retention scripts.tests.test_hardening_followup
COVERAGE_FILE="$measure_dir/.coverage" python3 -m coverage json -o "$measure_dir/python-coverage.json"
```

### T053 · Mac C · 2026-12-23

DE: Im Repository auf dem Host mit Bash ausführen. Für die opt-in Tests
zuerst die Herkunft prüfen. `ADE_TEST_TUI_APP` ist der absolute Pfad
zur separat mit .NET 10 gebauten TUI. `ARTIFACT_TOOL_MODULES` zeigt
auf die vertrauenswürdigen Node-Module mit artifact-tool. Der Export
braucht Pandoc, Arial und Courier New. Der letzte Test startet ein
temporäres, netzloses ARM64-Testsystem mit Podman. Er benötigt das
lokale ARM64-Image aus Q5 und die geprüfte Rootless-Verbindung.
`ADE_TEST_ARM64_IMAGE` muss die vollständige ID mit `sha256:` enthalten.
Bei fehlendem Image auslassen und
als offen dokumentieren. Keinen Ersatz automatisch aktivieren.

EN: Run in Bash at the repository root on the host. Check the provenance
of all opt-in inputs. Provide the absolute path of the separately built
.NET 10 TUI and the trusted Node module directory with artifact-tool.
The export needs Pandoc, Arial and Courier New. The final test starts a
temporary offline ARM64 Podman container on the verified rootless connection.
Set `ADE_TEST_ARM64_IMAGE` to the full `sha256:` ID of the local Q5 candidate.
If absent, record the missing evidence. Never activate a substitute.

~~~bash
python3 -B -m unittest -v scripts.tests.test_feature004_interface_mac
ADE_TEST_TUI_APP="${ADE_TEST_TUI_APP:?}" python3 -B -m unittest -v scripts.tests.test_feature004_tui_process
ARTIFACT_TOOL_MODULES="${ARTIFACT_TOOL_MODULES:?}" ADE_TEST_WORKSHOP_EXPORT=1 python3 -B -m unittest -v scripts.tests.test_feature004_workshop
CONTAINER_CONNECTION="${CONTAINER_CONNECTION:?}" ADE_TEST_ARM64_IMAGE="${ADE_TEST_ARM64_IMAGE:?}" ADE_TEST_ARM64_CONTRACTS=1 python3 -B -m unittest -v scripts.tests.test_feature004_arm64.Arm64Contracts
~~~

DE: Erwartet werden 10, 5, 2 und 1 erfolgreiche Tests ohne Skips. Der
letzte prüft zehn Fälle im Container. Bei Fehlern zuerst die fehlende
Abhängigkeit oder den abweichenden Hash ermitteln.
EN: Expect 10, 5, 2 and 1 successful tests without skips. The last checks
ten cases in the container. On failure check dependencies and hashes first.

### T045 / T053 · 2026-12-23

DE: Vor dem Lauf die [Plattformübergabe](../../docs/security/secure-development/004-container-hardening-followup/coverage-platform-handoff.md)
lesen. Die Katalogprüfung bindet auch die Messskripte. Bei Abweichungen
den Stand prüfen und erst nach erneuter Messung den Katalog aktualisieren.
Der Renderer-Test verwendet ein temporäres Git-Repository. Alle lokalen
Commits bleiben dort. Keine fremden Arbeitskopien oder Betriebsdaten nutzen.

EN: Read the platform handoff first. Catalog checks include measurement
scripts. On drift inspect the sources and remeasure before updating the
catalog. The renderer test confines its commits to a temporary Git repository.
Keep unrelated checkouts and operational data outside the test.

DE: Für die vollständige Python-Dateimessung Python 3.11.14 mit
coverage.py 7.10.7 verwenden. Aus dem Modulregister genau die 14
Python-Pfade unter `[run] include` mit Präfix `*/` aufnehmen.
`branch = true`, `parallel = true` und `patch = subprocess` setzen.
Für jede Gruppe ein neues privates Verzeichnis mit eigener
`COVERAGE_RCFILE` und `COVERAGE_FILE` verwenden. Die fünf Q2-Zeilen,
alle Feature-004-Tests sowie Codex-, Bundle- und OpenCode-Tests ausführen.
Bash und PowerShell separat wie unten messen. Pro Gruppe mit
`python -m coverage combine` zusammenführen, beim JSON-Export auf die
echten Quellpfade unter `$PWD/scripts` und `$PWD/spec-kit` einschränken.
Je Datei die eindeutigen ausgeführten Kanten durch die Vereinigung aller
ausgeführten und fehlenden Kanten teilen. Keine Prozentwerte mitteln.

EN: Use Python 3.11.14 and coverage.py 7.10.7 for all 14 registered Python
paths. Prefix each include pattern with `*/`. Enable branches, parallel data
files and the subprocess patch. Use a fresh private directory and separate
configuration and data files per group. Run Q2, the Feature 004 tests and
the extra Codex, bundle and OpenCode cases. Measure shells separately.
Combine each group and restrict JSON reporting to the original source tree.
Divide distinct executed arcs by the union of executed and missing arcs per
file. Never average percentages.

```bash
python3 -m unittest scripts.tests.test_codex_session_smoke scripts.tests.test_maintenance_git_bundle scripts.tests.test_opencode_web_entrypoints
python3 -m unittest discover -s scripts/tests -p 'test_feature004_*.py'
proof="$(mktemp -d)"
python3 scripts/tests/test_feature004_powershell_outcomes.py --report > "$proof/ps.json"
uv run --offline --no-project --python 3.11 --with tree-sitter==0.25.2 --with tree-sitter-bash==0.25.0 python scripts/tests/test_feature004_bash_outcomes.py --report > "$proof/bash.json"
```

DE: Der erste Beispielaufruf oben ist ein Einstieg. Für alle 124
Dateien müssen die Fixtures im selben gebundenen Messkontext
ergänzt werden; Rohdaten zusammenführen ohne unterschiedliche Revisionen zu
mischen. Je Python-Modul mindestens 85 % Zweig-Outcomes; alle ungemessenen
Dateien/Grenzen explizit zeigen. Shell-/PS-Branchregister mit Fixture-/Trace-
Belegen separat berechnen, Pester-/Zeilenquote nie als Branchquote einsetzen.
Öffentliche Interfaces: reviewed vollständiger Katalog, mindestens 80 % mit
beiden ausgeführten Fallarten und 100 % aller geänderten Interfaces.
Temporäre Messdaten nach Befundsicherung gezielt entfernen.
EN: This is a starting measurement, not full acceptance. Add remaining fixture
groups and merge only same-input data. Require per-module branch thresholds,
show all unmeasured scope, and separately calculate source-bound shell/PS
decision outcomes. Interface thresholds require the complete reviewed catalog.

## Q5: Native Runtime-Abnahme / Native Runtime Acceptance

### Zugangsprüfung je Plattform und Profil / Access check per platform and profile

DE: Zuerst lokal per Podman-CLI ohne veröffentlichte Hostports prüfen.
Für die getrennte Browserprüfung von OpenCode Web ist eine eigene Freigabe
erforderlich. Kein SSH-Benutzerzugang, Editor-Attach oder automatischer Tunnel.

1. Nur ein isoliertes Testprojekt verwenden. Vorher und nachher Image,
   Profil, Benutzer, Mounts und tatsächliche Bindungen an Host und VM erfassen.
2. Für den Web-Test nur den genehmigten lokalen Web-Port vorsehen.
   Bei unerwarteter Erreichbarkeit, Host-Weiterleitungen oder übernommener
   Identität abbrechen. Keine persönlichen Anmeldedaten verwenden.
3. Am Host im Browser mit synthetischen Testdaten die Anmeldepflicht und
   eine erlaubte Aktion im Testprojekt beobachten. Nur Ergebnis und
   Zeit festhalten. Keine Passwörter, Sitzungsdaten oder Inhalte exportieren.
4. Über den Audit-Wrapper stoppen, Volumes erhalten und Rückbau prüfen.
   Ein interner Gesundheitscheck oder CLI-Lauf lässt den Web-Nachweis offen.
   Bei fehlenden Voraussetzungen Open/Blocked mit Grund und Zuständigkeit melden.

EN: First use the local Podman CLI without published host ports.
Obtain separate authorization for the OpenCode Web browser check.
Exclude user SSH access, editor attachment and automatic tunnels.

1. Use an isolated test project. Record image, profile, user, mounts and
   actual host and VM bindings before and after the test.
2. Allow only the approved local web port for this test. Stop on unexpected
   exposure, host forwarding or inherited identity. Use no personal credentials.
3. In the host browser, observe required authentication and an allowed
   test project action using synthetic data. Record only the outcome and
   time. Never export passwords, session data or content.
4. Stop through the audit wrapper, retain volumes and verify cleanup.
   Internal health or CLI checks leave web evidence open. Report missing
   prerequisites as Open/Blocked with a reason and owner.

### Laufzeit und Werkzeugprüfung / Runtime and tool checks

DE: **Nur mit gesonderter Runtime-Autorität.** Host-Bash auf Apple Silicon;
Machine nicht automatisch starten. Socket dynamisch aus vorhandener
Podman-Machine ermitteln, auf Sockettyp prüfen und lokal `CONTAINER_HOST`
setzen; `DOCKER_HOST` nur für kompatible API-Clients. Windows verwendet den
gemeldeten Pipe/Socket, Ubuntu/WSL2 primär direkten lokalen rootless Podman.
Keine konkreten Hostpfade committen. Vorher laufenden Container, Image und
Volumeinventar erfassen; im Nachweis private Mountpfade redigieren.
EN: Requires separate runtime authority. Discover the native endpoint without
starting machines or committing local paths. Inventory protected runtime/state
first; redact personal mount paths. Windows/WSL2 use their own runtimes.

DE: Eigener lokaler Image-Tag, Cache und `--pull`; dieser Build ersetzt keinen
Compose-Service. Unveränderliche Image-ID anschließend explizit prüfen:
EN: Build a separately tagged cached candidate, never replace the service;
then inspect its immutable identity.

```bash
candidate="localhost/ade004-review:local"
podman build --pull --platform linux/arm64 -t "$candidate" .
image_id="$(podman image inspect --format '{{.Id}}' "$candidate")"
podman image inspect --format '{{.Id}} {{.Os}}/{{.Architecture}}' "$image_id"
# Host Bash · Für einen sauberen Git-Stand / For a clean Git revision
set -o pipefail
git archive HEAD scripts/smoke-test-{toolchains,documentation}.sh \
  scripts/lib/codex_session_smoke.py scripts/tests/fixtures/documentation-toolchain |
  podman run --rm -i --pull=never --network=none --no-healthcheck --user adedev \
    --cap-drop=ALL --security-opt=no-new-privileges -e SMOKE_TEST_ROOT=/tmp/ade004-smoke \
    --entrypoint bash "$image_id" -euc '
      id
      test "$(id -un)" = adedev
      cd "$(mktemp -d)"
      tar --no-same-owner -xf -
      bash scripts/smoke-test-toolchains.sh --json
      bash scripts/smoke-test-documentation.sh
      bash scripts/smoke-test-toolchains.sh'
```

DE: Die Tests benötigen ihre Hilfsskripte und Beispieldateien im selben
Verzeichnisbaum. Im gesonderten schreibgeschützten Prüfprofil auch
`/home/adedev/smoke-tests` flüchtig beschreibbar machen. Bei ENOSPC
die Belegung der flüchtigen Verzeichnisse getrennt von der VM prüfen.
Auf [Mac C](../../docs/security/secure-development/004-container-hardening-followup/platform-macos.md)
benötigte der Cache 413 MiB. Offline-Sprach-Smokes brauchen vorab
vorbereitete Paketquellen/Caches.
Fehlt etwas, Scope als Blocked dokumentieren; Netzwerk nicht still aktivieren.
Optional erlaubte Download-Smokes separat und synthetisch mit expliziter
Egress-Entscheidung. Smokes allein belegen keine Compose-Mounts/Cap-Drops:
dafür separat erzeugtes Wegwerf-Compose-Projekt mit synthetischen Mounts und
eigenen leeren Volumes aus der Default-/Read-only-Konfiguration, niemals die
produktiven `.env`-/persönlichen Volumenamen wiederverwenden. Dort Identität,
Rootless, /proc-Status, Schreiborte, Projekt-Smokes und Portgrenzen
prüfen. Die Web-Prüfung erfolgt wie oben beschrieben. Nachher nur Kandidatenressourcen
mit erfasstem Eigentum entfernen; kein system/volume prune.
EN: Include helper scripts and fixtures in their original directory tree.
For the separate read-only test profile add ephemeral write access to
`/home/adedev/smoke-tests`. On ENOSPC check temporary filesystem usage
separately from VM free space. The Mac C cache used 413 MiB.
EN: Offline smokes require prepared caches; missing prerequisites block rather
than silently enabling network. Direct image smokes do not prove Compose
isolation. Use a separate disposable Compose project with synthetic mounts
and unique empty volumes for that proof. Check web access separately as above. Clean
only inventoried candidate resources, never the live service or global storage.

DE: Windows-PowerShell7-Podman und Ubuntu-WSL2-Bash-rootless-Podman führen
denselben geprüften Head mit `linux/amd64` separat aus. In WSL2 Checkout im
Linux-Dateisystem, `id -u` ungleich 0 und `podman info` rootless; eigener
Build, Laufzeit und OpenCode-Web-Nachweis. Je Kontext exakte
argv, Zeit, Image-ID und Eingabehashes, kein Copy/Paste von Ergebnissen.
Mindestbeleg für begrenzten Handoff ist echter macOS/ARM64-Lauf; fehlende
Windows/WSL2-Befunde bleiben UPD-AMD64 Open/Blocked mit Nutzungsgrenze.
Swift-Signal-/Ubuntu-Poppler-Warnungen mit genauer Version reproduzieren,
Programmstart vs swift run vergleichen; keine Warnungsfilter/Runtimepatches.
EN: Windows and WSL2 repeat the reviewed head natively as separate AMD64
contexts, with Linux-filesystem checkout and verified rootless WSL2 runtime.
Observe OpenCode Web separately on each platform.
Record exact commands/inputs/images, never shared results. Real ARM64 proof
is the bounded handoff minimum; missing AMD64 stays restricted. Assess
exact-version warnings without filtering or patching away observations.

## Q6: SBOM und Schwachstellen / Supply Chain and Vulnerabilities

DE: Autorisierter Host-Bash nach Q5, nur eigenes finales Image; derselbe
Inhaltsstand wie Runtimebeleg. Skript benötigt gepinntes Syft aus Image oder
exakt passende Host-Version, keinen beweglichen Fallback. Erzeugt ignorierte
Artefakte, startet kurzlebige Scanner ohne persönliche Volumes. Der Syft-
Vollscan kann als root im Wegwerfcontainer laufen, nicht als Serviceidentität;
die Ausnahme und Grenzen dokumentieren. Scanner/DB-Netzzugriff separat
offenlegen. SBOM-Pfad explizit aus erfolgreicher Ausgabe übernehmen.
EN: Authorized host scan of the exact accepted candidate, with pinned Syft,
ignored outputs and no personal state. Explain disposable full-image root
scan separately from non-root service operation, including scanner/DB access.

```bash
bash scripts/build-and-sbom.sh --skip-build --image "$image_id" --platform linux/arm64
bash scripts/analyze-sbom.sh --file "sboms/<exact-created-file>.cdx.json" --scan --scanner grype --scan-output "sboms/ade004-grype.json"
```

DE: Erwartung: nichtleere CycloneDX-SBOM, Image-/Architektur-/Hashbindung,
Scanbericht mit Datum/DB. Platzhalter erst durch tatsächlichen Dateinamen
ersetzen. Scannerfehler/DB-Ausfall ist kein sauberer Scan. 0 Critical;
fixable High nur mit Fix oder konkreter begründeter VEX-/Open-Disposition
gemäß FR-007. Menschliche Rechte-/Provider-/A11Y-/Sandboxfreigabe separat.
EN: Require nonempty bound SBOM and dated scanner/database results. Substitute
the actual filename; scanner failure is not a clean result. Enforce the
clarified vulnerability policy without inventing human approvals.

## Q7: Assurance / Assurance

DE: Host aus Repo-Wurzel, datierter Kontext gemäß Plan erst nach echter
Evidence-Erzeugung; alle Gatewerte `development`. Prüfer schreiben keine
Quellen um. Existierende Assurance-Tests auf isolierte Metadatenmutationen
erweitern: falsche aktive Version/ID/Baseline, Duplikate, nur Fließtext oder
EN/DE-Abweichung trotz neu berechneter Hashes müssen abgelehnt werden.
EN: Validate the actual dated context without changing sources; test metadata
mutations in isolated fixtures, including refreshed hashes on wrong content.

```bash
bash .specify/presets/secure-development-assurance-governance/scripts/validate-secure-development-assurance.sh status docs/security/secure-development/2026-10-26-004-container-hardening-followup
```

```powershell
pwsh -NoProfile -File .specify/presets/secure-development-assurance-governance/scripts/validate-secure-development-assurance.ps1 -Action Status -EvidenceDirectory docs/security/secure-development/2026-10-26-004-container-hardening-followup
```

DE: Erwartung: gleiche fachliche Entscheidungen beider Varianten; positiver
Valide-JSON-Fall schließt Human-only/Open nicht. Ungültige aktive Metadaten
Exit 2 ohne Evidenceänderung. Ready ist bei offenen Pflichtpunkten unzulässig;
keine historischen Records passend machen, kein Contract-Constant neutralisieren.
EN: Require equivalent validation with invalid metadata rejected without
rewriting evidence. Valid JSON is no human approval; no Ready hiding Open.

## Q8: Dokumentation, Parität und Liefermenge / Documentation and Delivery Set

DE: Host-Bash; bestehende Text-/Paritätsregressionen, offline Links und
Whitespace. Lychee prüft lokale Links, nicht WCAG-Konformität oder Rechtslage.
Erwartung: keine inkonsistenten gemeinsamen Regeln, keine privaten Pfade in
Nachweisen. Abweichungen konkret berichten und atomar korrigieren.
EN: Host text/parity checks and offline links establish consistency only, not
accessibility/legal acceptance. Report actual deviations.

```bash
python3 scripts/tests/test_spec_kit_agent_surface_parity.py
python3 scripts/tests/test_learner_documentation_contract.py
lychee --offline --include-fragments --no-progress 'specs/004-container-hardening-followup/**/*.md'
git diff --check
```

DE: Vor späterem Commit den vollständigen ausdrücklich bestimmten Liefer-
satz stagen und `validate-autonomous-delivery-set.* --staged` mit exakt
derselben Liste prüfen, danach Pre-Commit/Gitleaks auf diesem Index. Neue
Dateien im pfaderhaltenden Snapshot mitscannen; nie `.env`, Auditdaten oder
persönliche Keynote-/Agentenzustände als vermeintlichen Testumfang scannen/
loggen oder ungefragt aufnehmen. Bei Scannerfehler stoppen, keine Ausnahmen
auf Verdacht. Dieser Guide erlaubt keinen Commit/Push und führt keinen aus.
EN: Later delivery requires exact staged inventory validation and staged
Pre-Commit/Gitleaks including new files in a path-preserving snapshot. Do not
scan/log private configuration/state as supposed test data or stage unrelated
files. Fail on scanner errors rather than invent exceptions. This guide grants
and performs no commit or push.

## Nachweisablage und Fehlerhilfe / Recording and Recovery

### Geplanter Erstnutzungs-Pilot / Planned First-Use Pilot

DE: Erst nach Implementierung und gesonderter Runtime-/Teilnahmeautorität.
Learning/A11Y Review verwendet den bestehenden Lernpfad: Umgebung öffnen,
Ausführungsort erkennen, eine passende Aufgabe wählen, synthetische Datei im
Projekt-Mount speichern, über Audit-Wrapper stoppen, wieder öffnen und Datei
prüfen. Danach isoliert einen synthetischen Exportfehler darstellen und die
Fehlerhilfe bis zur sicheren Wiederaufnahme oder Eskalation anwenden.
Je Schritt Erfolg, Fehlversuche, Hilfe und Verständnis in
`docs/security/secure-development/004-container-hardening-followup/learner-usability-review.md`
festhalten. Normalablauf ohne Admin, Datenverlust oder Schutzumgehung;
betreute Fehlerklärung darf erforderlich sein. Keine echten Zugangsdaten,
keine automatische Entsperrung und kein Ersatz für Plattform-/WCAG-Abnahme.
Ausstehend: Open; Owner Learning/A11Y Review; Follow-up Pilot organisieren;
Trigger vor Behauptung selbständiger Erstnutzung. Hier kein Pilot ausgeführt.
EN: Requires later implementation and separate runtime/participation authority.
Follow the existing guide to open, identify context, choose one task, save a
synthetic project file, audit-stop, reopen and find it. Then demonstrate an
isolated synthetic export failure and use recovery guidance or safe escalation.
Record success, mistakes, help and comprehension per step at the stated path.
No admin intervention, data loss or bypass in ordinary use; supervised recovery
may be needed. No real credentials or automatic unlocking; no substitution for
platform/WCAG acceptance. Pending Open, Learning/A11Y Review owner, organize
pilot and reevaluate before claiming independent first use. Not executed here.

DE: Für jeden Lauf EvidenceRecord gemäß [Datenmodell](data-model.md), inklusive
Schreibscope/Skips/Restpunkten. Alle technischen Gates starten Not Assessed.
Nicht ausgeführt bleibt nicht ausgeführt. Menschlichen A11Y-/First-use-Review,
Datenschutz-/Lizenz-/Cloudentscheidungen und formale Freigaben separat einholen.
Nach erfolgreichem begrenztem technischen Handoff die nächste Selbstprüfung
nur mit eigener Startautorität beginnen. Kein Vollreview allein aus grünen
Hashes oder historischen CI-Läufen ableiten.
EN: Record actual runs, scope, skips and remaining issues. Gates begin Not
Assessed; unexecuted stays unexecuted. Obtain human reviews separately and
start downstream work only under its own authority. Green hashes or old CI
are not a full substantive review.
