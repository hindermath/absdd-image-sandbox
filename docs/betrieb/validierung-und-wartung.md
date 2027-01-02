# Validierung und Wartung / Validation and Maintenance

## Prüftiefe wählen / Choose Validation Depth

Aktueller Kandidatenstand / Current candidate evidence:
[Image-Kandidat vom 15.11.2026](../security/agent-session-log/2026-11-15-image-candidate.md): Build, SBOM, Offline-Smoke und exakte Owner-Freigabe bestanden; Aktivierung steht aus. / Build, SBOM, offline smoke and exact owner approval passed; activation remains pending. Der [Kandidat vom 14.11.2026](../security/agent-session-log/2026-11-14-1751-image-candidate.md) wurde anschließend aktiviert. / The 14 November candidate was subsequently activated.
[Feature-Update #101/#102/#104](../maintenance/feature-update-2026-11-06-acceptance.md).

**DE:** Eine **statische Prüfung** liest Konfiguration und Dateien, ohne einen
Container zu starten. Eine **praktische Prüfung** baut oder startet das Image
und führt Befehle im Linux-Container aus. Plattformakzeptanz bedeutet
zusätzlich, dass die Hostbefehle auf jeder betroffenen Plattform geprüft
wurden. Diese drei Nachweisstufen dürfen nicht miteinander verwechselt werden.

**EN:** A **static check** reads configuration and files without starting a
container. A **practical check** builds or starts the image and runs commands
inside the Linux container. Platform acceptance additionally means that host
commands were tested on every affected platform. Do not confuse these three
levels of evidence.

## Betriebssystem und Werkzeuge erkennen / Detect OS and Tools

```bash
uname -s
command -v pwsh || true
command -v podman || true
command -v podman-compose || true
```

**DE:** Auf diesem macOS-Host werden vorhandene PowerShell-7-Skripte mit
`pwsh -NoProfile` ausgeführt. Für Container-Lifecycle und bestehende Bash-
Wrapper bleibt die Repository-Variante maßgeblich. Keine neue Sprache wird nur
für Bequemlichkeit eingeführt.

**EN:** On this macOS host, existing PowerShell 7 scripts run with
`pwsh -NoProfile`. For container lifecycle and existing Bash wrappers, use the
repository variant. Do not introduce a new language merely for convenience.

## Statische Mindestprüfung / Minimum Static Validation

```bash
podman-compose config
git diff --check
python3 scripts/check-toolchain-pins.py
python3 scripts/check-home-baseline-lock.py
python3 scripts/tests/test_home_baseline_documentation_contract.py
python3 scripts/tests/test_agent_prompt_dispatchers.py
python3 scripts/tests/test_spec_kit_agent_surface_parity.py
```

Dokumentationsverträge / Documentation contracts:

```bash
bash scripts/test-documentation-impact.sh
bash scripts/validate-documentation-impact.sh \
  --evidence docs/documentation-impact/feature-025-image-documentation-expansion.json
bash scripts/validate-documentation-impact.sh \
  --evidence docs/documentation-impact/home-baseline-documentation-alignment.json
bash scripts/check-homogeneity.sh --dry-run --no-patch "$PWD"
```

```powershell
pwsh -NoProfile -File scripts/test-documentation-impact.ps1
pwsh -NoProfile -File scripts/validate-documentation-impact.ps1 `
  -Evidence docs/documentation-impact/feature-025-image-documentation-expansion.json
pwsh -NoProfile -File scripts/validate-documentation-impact.ps1 `
  -Evidence docs/documentation-impact/home-baseline-documentation-alignment.json
pwsh -NoProfile -File scripts/check-homogeneity.ps1 `
  -TargetDir $PWD -DryRun -NoPatch
```

**DE:** Lokale Markdown-Links und Anker werden mit denselben Offline-
Parametern wie im Workflow `.github/workflows/documentation-and-sandbox.yml`
geprüft. Externe Links benötigen zusätzlich eine bewusste Online-Prüfung;
deren Ausfall darf nicht als erfolgreiche Erreichbarkeit dokumentiert werden.

**EN:** Local Markdown links and anchors are checked with the same offline
arguments as workflow `.github/workflows/documentation-and-sandbox.yml`.
External links need a deliberate online check as well; a failed check must not
be reported as successful reachability.

## Image bauen und starten / Build and Start the Image

macOS oder Windows / macOS or Windows:

```bash
podman machine start
podman compose build --pull
podman compose up -d
podman compose ps
```

**DE:** Wenn `podman compose` lokal nicht verfügbar ist, nutze
`podman-compose` mit denselben Lifecycle-Argumenten. `podman-compose config`
bleibt die kanonische config-only Prüfung. Ein Machine- oder Socketfehler ist
getrennt von einem Repositoryfehler zu berichten.

**EN:** If `podman compose` is unavailable locally, use `podman-compose` with
the same lifecycle arguments. `podman-compose config` remains the canonical
config-only check. Report a machine or socket failure separately from a
repository failure.

## Werkzeug- und Smoke-Tests / Tool and Smoke Tests

```bash
podman compose exec ade bash /ade-dev-sandbox/scripts/smoke-test-toolchains.sh
```

```bash
podman compose exec ade bash /ade-dev-sandbox/scripts/smoke-test-toolchains.sh \
  --json --repo /pfad/zum/gemounteten/repository
```

**DE:** Der JSON-Modus liefert Schema `1.0`, Plattform, Architektur,
Werkzeugstatus und die effektive `global.json`-SDK-Auswahl. `gh` erscheint als
`ControlPlane`, weil Provider-Schreibaktionen und Credentials ausserhalb des
Agentencontainers bleiben. `actionlint` prueft Workflows bereits vor dem Push.

**EN:** JSON mode returns schema `1.0`, platform, architecture, tool status,
and the effective `global.json` SDK selection. `gh` is reported as
`ControlPlane` because provider writes and credentials remain outside the
agent container. `actionlint` validates workflows before push.

**DE:** Der Test prüft Identität, Versionen und kleine Programme. Für eine
gezielte Agentenprüfung ohne Provideraufruf:

**EN:** The test checks identity, versions, and small programs. For a focused
agent check without a provider call:

```bash
podman compose exec ade sh -lc \
  'opencode --version; codex --version; claude --version; gemini --version; agy --version; copilot --version'
podman compose exec ade codex features list
podman compose exec ade agent-prompt --dry-run codex -- \
  'Dieser Prompt wird nicht ausgegeben.'
```

**DE:** `--version` oder `--help` bestätigt Installation, aber keine Anmeldung
und keine fachliche Providerfreigabe. Ein echter Modellaufruf ist für die
Image-Abnahme nicht erforderlich.

**EN:** `--version` or `--help` confirms installation, not sign-in or provider
approval. A real model call is not required for image acceptance.

**DE:** Codex laedt mit `--version` seine Konfiguration nicht. Deshalb fuehrt
der Smoke-Test (auch im JSON-Modus) zusaetzlich `codex features list` ohne
Policy-Override aus. Ein Konfigurationsfehler bricht den Test ab. Der
Image-Standard ist `on-request`; `untrusted` bleibt in den Requirements fuer
automatisch abgeleitete Projekt-Policies erlaubt, ist aber kein explizit
setzbarer Standard. Sandbox, Netzwerk- und Secret-Grenzen bleiben erhalten.

**EN:** Codex skips configuration loading with `--version`. Both smoke modes
therefore also run `codex features list` without policy overrides. A loading
failure fails the test. The image default is `on-request`; requirements retain
`untrusted` for automatically derived project policies, not explicit selection.
Sandbox, network and secret boundaries are preserved.

[Aenderung und Abnahme / Change and validation](../maintenance/codex-approval-default.md).

**DE:** Ein Konfigurations-Ladetest allein startet noch keine Sitzung.
Beide Smoke-Modi pruefen deshalb zusaetzlich einen ephemeren lokalen
App-Server-Sitzungsstart mit `AGENTS.md`, ohne Modell-Turn. Das Zeitlimit
betraegt 45 Sekunden, danach werden Server und Hilfsprozesse beendet.

**EN:** Loading configuration alone does not start a session. Both smoke
modes therefore also create an ephemeral local app-server session with
AGENTS.md, without a model turn. A 45-second deadline and process-group
cleanup bound server and helper lifetime.

## Home-Baseline-Grenze prüfen / Check the Home Baseline Boundary

```bash
podman compose exec ade sh -lc \
  'cd /home/adedev/home-baseline-source && git log -1 --oneline'
podman compose exec ade sync-home-baseline-runtime --dry-run
podman compose exec ade sync-home-baseline-runtime --check-only
```

**DE:** `--apply` ist ein schreibender Vorgang und gehört nicht in einen
allgemeinen Smoke-Test. Er wird nur bei einem ausdrücklich beauftragten
Runtime-Sync verwendet. Der Wrapper besitzt keinen Force-Modus und führt kein
Pull, Push, Commit oder Git-Setup aus. Auf einem frischen Volume zeigt
`--dry-run` die fehlenden Dateien und endet erfolgreich. `--check-only` bleibt
ebenfalls schreibfrei, beendet sich bei erkanntem Drift aber mit Exitcode `1`.
Das ist ein Prüfresultat und kein Ausführungsfehler; Exitcode `0` bedeutet,
dass der ausgewählte Runtime-Inhalt bereits übereinstimmt.

**EN:** `--apply` writes data and does not belong in a general smoke test. Use
it only for an explicitly requested runtime synchronization. The wrapper has
no force mode and performs no pull, push, commit, or Git setup. On a fresh
volume, `--dry-run` lists missing files and exits successfully. `--check-only`
also remains write-free, but exits with code `1` when it detects drift. This is
a check result, not an execution failure; exit code `0` means that the selected
runtime content already matches.

## Secure-Trader-Transport und Image-Freigabe / Secure Trader Transport and Image Approval

**DE:** Der Commit in `home-baseline.lock.json` bestimmt das eingebettete
Wartungspaket unter `/opt/home-baseline`. Der Bundle-Transport laedt
Remote-Objekte auf dem Host in isolierte Bare-Repositories; nur Daten und
Metadaten gelangen zur Sandbox, keine GitHub-Zugangsdaten. Lokale Git-Pruefungen
und Fast-forwards bleiben in der Sandbox. Ein erfolgreicher Image-Build oder
CI-Lauf aktiviert die Freigabe nicht. Vor dem ersten echten Wartungslauf muss
der Owner die konkrete Image-ID und den Paketfingerabdruck ausdruecklich
freigeben; `PendingOwnerApproval` bleibt bis dahin gesperrt. Ein zusaetzlicher
Owner-Schluessel ist nicht erforderlich. Es gilt das Ablaufdatum der konkreten Freigabe.
Offene organisatorische Rollenfreigaben bleiben davon getrennt.

**EN:** The commit in `home-baseline.lock.json` selects the maintenance package
embedded at `/opt/home-baseline`. Bundle transport downloads remote objects
into isolated bare repositories on the host; only data and metadata reach the
sandbox, never GitHub credentials. Local Git checks and fast-forwards remain
inside the sandbox. Successful image builds or CI do not activate approval.
Before real maintenance, the owner must explicitly approve the exact image ID
and package fingerprint; `PendingOwnerApproval` blocks until then. No extra
owner signing key is needed. The exact approval sets expiry, separate from
pending organizational role approvals.

[Pruef- und Aktivierungsgrenze vom 08.11.2026 / Validation and activation boundary](../security/agent-session-log/2026-11-08-1726.md).

### Git-Abgleich auf einem freigegebenen Gerät / Git sync on an approved device

**DE** Der Modus `GitSyncOnly` erfordert eine eigene Entscheidung für das
Gerät, den genauen Image- und Paketstand, den Benutzer, die drei
Projektverzeichnisse und das Ablaufdatum. Die Gerätekennung und der private
Geräteschlüssel bleiben auf dem Mac. `PresetPreviewOnly` erlaubt keinen
Git-Import. Bewahre frühere Container und Volumes für eine Rückkehr auf.
Eine abgelaufene Freigabe bleibt auch nach einer Wiederherstellung ungültig.

Prüfe vor jedem Lauf die Offline-Sandbox mit schreibgeschütztem
Root-Dateisystem und dem Benutzer `adedev`. Nur die drei freigegebenen
Projektverzeichnisse dürfen als beschreibbare Projekt-Mounts eingebunden
sein. Prüfe alle 21 Ziele vor der ersten Änderung. Ein Fast-Forward zieht
den sauberen Standardzweig auf den geprüften Nachfolgestand. Ein fehlendes
Repository darf nur aus einem geprüften Git-Paket in einen freien Zielpfad
übernommen werden. Bei lokalen Änderungen, einem anderen aktiven Zweig oder
abweichender Historie anhalten. Nach einem Abbruch jedes Ziel erneut prüfen.
Die 21 Änderungen bilden keine gemeinsame Transaktion. Der Modus erlaubt
weder Push noch Preset-Reparaturen.

**EN** The `GitSyncOnly` mode requires a separate decision for the device,
exact image and package, user, three project directories and expiry. The
device identifier and private device key stay on the Mac. `PresetPreviewOnly`
does not allow Git imports. Keep previous containers and volumes for recovery.
Restoring them does not renew expired approval.

Before each run verify the offline sandbox, read-only root filesystem and
`adedev` user. Mount only the three approved project directories as writable
project mounts. Verify all 21 targets before the first change. A fast-forward
moves the clean default branch to the verified descendant commit. A missing
repository may only be created from a verified Git bundle at a free target
path. Stop on local changes, another active branch or divergent history.
Recheck every target after interruption. The 21 changes do not share a
single transaction. The mode permits neither pushes nor preset repairs.

### Offline-Reparatur / Offline repair

[Offline-Prüfnachweis / Offline test record](../security/agent-session-log/2027-01-01-offline-repair.md)

**DE:** Vor der Aktivierung das neue Image ohne Projektordner und Netzwerk
mit einem Testprojekt prüfen. Der Wartungsprozess vergleicht die 15 Presets
mit der eingebetteten Matrix. Er darf sie nur im freigegebenen Update mit
`--repair-drift` nach einer Vorschau aus dem [Archivbestand](image-aufbau.md)
ersetzen. Der Arbeitsbaum muss sauber sein. Bei einem Fehler die Sicherung
unter `.specify/.preset-repair` prüfen, falls der Ordner noch vorhanden ist.
Ohne vollständige Archive keinen Download zur Laufzeit versuchen.

**EN:** Before activation, test the new image using a fixture without project
mounts or networking. The worker checks 15 presets against its embedded matrix.
Only an authorized update with `--repair-drift` may replace them after preview
from the [archive set](image-aufbau.md). A clean tree is required. After a
failure review any retained backup in `.specify/.preset-repair`. Do not
download missing archives at runtime.

#### Test ohne Projekte / Test without projects

**DE** Im Stamm dieses Image-Repositories auf dem Host mit Podman und Python 3
ausführen. Eine lokal geprüfte Image-ID mit 64 Hex-Zeichen eingeben. Die
Probe nutzt nur eine temporäre Kopie im Container, ohne Netzwerk und ohne
Projekt-Mounts. Erwartet werden gesperrte Änderungen ohne Auftrag oder bei
lokalen Änderungen, dann 15 passende Presets, gleiche Agentenzuordnungen und
Ausführungsrechte sowie `PASS`. Die Probe vergleicht den lokalen und den
eingebetteten Lock und den Git-Commit. Vor dem Laden der Module aus dem Image
prüft sie die 183 Dateien mit einem unabhängig festgelegten Manifest und
Paketprüfwert. Der echte Befehl `git-sync --check-only` muss im alleinstehenden
Image ohne Host-Freigabe anhalten. Nur der Level-0-Quellklon auf dem
freigegebenen Mac darf den Flottenlauf starten. Ein zweites
Testprojekt mit künstlicher Historie prüft das Klonen, den Fast-Forward und
die Sperre bei lokalen Änderungen oder falscher Prüfsumme. Beide Tests
müssen bestehen. Bei einem Fehler keine Aktivierung.

**EN** Run from this image repository root on the host with Podman and
Python 3. Enter a verified 64-digit hexadecimal local image ID. The test
uses a temporary copy in the container without network or project mounts.
Expect refusal without authorization and on a dirty tree, then 15 matching
presets, preserved agent registrations and executable bits, and `PASS`.
The probe compares the local and embedded locks and Git commit. Before
loading image modules it verifies all 183 files using an independently pinned
manifest and package digest. The real `git-sync --check-only` command must
stop in the standalone image without host approval. Only the Level 0 source
clone on the approved Mac may start a fleet run. A second fixture creates synthetic history to test cloning, a
fast-forward and refusal on local changes or a wrong digest. Both tests
must pass. Stop before activation on any error.

PowerShell 7
```powershell
$imageId = Read-Host "Image-ID / image ID"
Start-Process -FilePath python3 -ArgumentList @('scripts/tests/probe_offline_repair.py', $imageId) -Wait -NoNewWindow -PassThru
```

Bash
```bash
read -r -p "Image-ID / image ID " image_id
python3 scripts/tests/probe_offline_repair.py "$image_id"
```

#### Flottenbefehle / Fleet commands

**DE** Diese Beispiele betreffen die gesamte Flotte auf dem Host. Sie brauchen
einen eigenen Auftrag, den Level-0-Quellklon, die aktive Sandbox, gültige
Geräte- und Vorgangsfreigabe, Podman, Git und angemeldetes GitHub CLI.
`PresetPreviewOnly` genügt nicht für die gesamte Flotte. Die Vorschau zeigt
bei einer Abweichung im sauberen 15er-Ziel unter
`delegatedPhases[].records[].repairPreview` den Plan. Bei einer Sperre
anhalten, lokale Änderungen erhalten und die Ursache prüfen. Die letzte,
auskommentierte Zeile ist ein Update. Sie benötigt eine gesonderte
Schreibfreigabe und einen Vertrag, der Updates unterstützt.

**EN** These examples cover the whole fleet on the host. They require a
separate request, the Level 0 source clone, an active sandbox, valid device
and operation approval, Podman, Git and an authenticated GitHub CLI.
`PresetPreviewOnly` is insufficient for the full fleet. When a clean standard
target has drift, preview lists the plan under
`delegatedPhases[].records[].repairPreview`. Stop on refusal, preserve local
edits and investigate. The commented final line is an update. It needs a
separate write decision and a contract supporting updates.

PowerShell 7
```powershell
Set-Location -LiteralPath (Join-Path $HOME 'home-baseline-source') -ErrorAction Stop
./scripts/maintain-agentic-workspace.ps1 -CheckOnly
./scripts/maintain-agentic-workspace.ps1 -WhatIf
# ./scripts/maintain-agentic-workspace.ps1 -RepairDrift
```

Bash
```bash
cd "$HOME/home-baseline-source" || exit 1
bash scripts/maintain-agentic-workspace.sh --check-only
bash scripts/maintain-agentic-workspace.sh --dry-run
# bash scripts/maintain-agentic-workspace.sh --repair-drift
```

## Web-App-Prüfung / Web App Check

**DE:** Lege das Beispiel unter `/tmp` an, binde es im Container an
`0.0.0.0`, wähle einen freien App-Port aus `5100-5198`, prüfe die Antwort vom Host
und stoppe den Prozess. Dokumentiere den genauen Port und Exitcode. Lege keine
Dokumentationsbeispiele in `/workspace` oder einem echten Projekt-Mount ab.

**EN:** Create the example under `/tmp`, bind it to `0.0.0.0` inside the
container, choose a free app port from `5100-5198`, check the response from the
host, and stop the process. Record the exact port and exit status. Do not place
documentation examples in `/workspace` or a real project mount.

## Secret-Scan / Secret Scan

```bash
pre-commit install
pre-commit run --all-files
bash scripts/scan-agent-secrets.sh --fail-on-high .
```

**DE:** Ein Fund wird nicht durch eine breite Allowlist unterdrückt. Prüfe die
Quelle und eskaliere echte Credentials. Logausgaben verwenden Redaction und
enthalten keine Prompt- oder Antworttexte.

**EN:** Do not hide a finding with a broad allowlist. Inspect the source and
escalate real credentials. Log output uses redaction and contains no prompt or
response text.

## SBOM erzeugen und auswerten / Generate and Analyze an SBOM

```bash
bash scripts/build-and-sbom.sh --skip-build
SBOM_FILE='sboms/replace-with-the-exact-generated-file.cdx.json'
bash scripts/analyze-sbom.sh --file "$SBOM_FILE"
```

```powershell
pwsh -NoProfile -File scripts/build-and-sbom.ps1 -SkipBuild
$SbomPath = 'sboms/replace-with-the-exact-generated-file.cdx.json'
pwsh -NoProfile -File scripts/analyze-sbom.ps1 -SbomPath $SbomPath
```

**DE:** Auf dem Host im Repository: Ersetze den Beispielpfad durch **genau**
die vom vorigen Befehl ausgegebene Datei. Voraussetzung sind das geprüfte
Image und Syft. Erwartet wird eine Komponentenübersicht der gewählten Datei.
Bei „file required“ oder fehlender Datei prüfe zuerst den ausgegebenen
SBOM-Pfad und die Image-ID; wähle nicht stillschweigend eine andere Datei.
Die CycloneDX-JSON-Datei unter `sboms/` ist ein Build-Artefakt und
bleibt ungetrackt, sofern der Releaseprozess keine Veröffentlichung verlangt.
Eine SBOM beschreibt Komponenten; sie beweist nicht automatisch deren
Sicherheit.

**EN:** On the host in the repository, replace the sample path with the
**exact** file printed by the previous command. The verified image and Syft
are prerequisites. Expect a component summary for that chosen file. If a
file is required or missing, check the printed SBOM path and image ID; do
not silently choose a different file. The CycloneDX JSON file under
`sboms/` is a build artifact and remains
untracked unless the release process requires publication. An SBOM describes
components; it does not automatically prove their security.

## WSL2-Datenträgerwartung / WSL 2 virtual disk maintenance

**DE:** [WSL2-Datenträger kompaktieren](../wsl-vhdx-wartung.md#deutsch) erklärt
die separate Wartung auf dem Windows-Host. Sie löscht keine Container- oder
Volume-Daten und benötigt eine geplante Unterbrechung.

**EN:** [Compact WSL 2 virtual disks](../wsl-vhdx-wartung.md#english) describes
separate maintenance on the Windows host. It does not delete container or
volume data and requires planned downtime.

## Podman-Datenträgerwartung auf macOS / Podman disk maintenance on macOS

**DE:** [Podman-Datenträger auf macOS kompaktieren](../macos-podman-datentraeger.md#deutsch)
beschreibt die manuelle Wartung der gesamten `applehv`-VM mit Sicherung,
Messung des belegten Host-Speichers und Wiederanlaufprüfung.

**EN:** [Compact a Podman disk on macOS](../macos-podman-datentraeger.md#english)
describes manual maintenance for the entire `applehv` VM, including backup,
measurement of allocated host storage, and startup checks.

## Audit und sicherer Shutdown / Audit and Safe Shutdown

Ohne Volumenlöschung / Without volume deletion:

```bash
bash scripts/compose-down-with-audit.sh --podman
```

Mit bewusst bestätigter Volumenlöschung / With deliberately confirmed volume
deletion:

```bash
bash scripts/compose-down-with-audit.sh --podman -v
```

PowerShell, ohne Volumenloeschung / PowerShell, without volume deletion:

```powershell
pwsh -NoProfile -File scripts/compose-down-with-audit.ps1 -Engine podman
```

Nur nach bewusster Bestaetigung des Datenverlusts / Only after deliberate
confirmation of data loss:

```powershell
pwsh -NoProfile -File scripts/compose-down-with-audit.ps1 -Engine podman -Volumes
```

**DE:** Der Export schreibt nur Metadaten nach `/audit/YYYY-MM-DD.jsonl`:
Werkzeug, Sitzungs-ID, Zeit, Projektpfad und Actor-Hinweis. Prompt, Antwort und
rohe Sitzungsdaten bleiben ausgeschlossen. Der Entrypoint-Hook ist nur eine
Best-Effort-Ergänzung.

**EN:** The export writes metadata only to `/audit/YYYY-MM-DD.jsonl`: tool,
session ID, time, project path, and actor hint. Prompt, response, and raw
session data remain excluded. The entrypoint hook is only a best-effort
addition.

**DE:** Beide Wrapper brechen bei jedem fehlgeschlagenen Audit-Export vor
`down` ab. Es werden dann weder Container noch Volumes entfernt. Der
[negative Sicherheitsnachweis](../security/audit-shutdown-fail-closed-2026-10-25.md)
prueft dies ohne echte Podman-Ressourcen. Ein Export mit Exit 0 beweist
nicht automatisch vollstaendige OpenCode-2-Sitzungsabdeckung; deren
[Nachpruefung](../security/toolchain-followups-2026-10-25.md) bleibt offen.

**EN:** Both wrappers abort before down whenever audit export fails. No
container or volume is removed in that case. Negative safety tests use fake
engines only. Exit 0 does not automatically prove complete OpenCode 2 session
coverage; that follow-up remains open.

## Plattformnachweis / Platform Evidence

| Aussage / Claim | Erforderlicher Nachweis / Required evidence |
|---|---|
| Compose-Datei ist gültig / Compose file is valid | `podman-compose config` |
| Image ist baubar / Image builds | erfolgreicher `build --pull` auf verfügbarer Architektur / successful build on available architecture |
| Toolchain funktioniert / Toolchain works | Smoke-Test im neu gebauten Image / smoke test in rebuilt image |
| macOS-Lifecycle funktioniert / macOS lifecycle works | lokale Podman-Machine und abgeleiteter Unix-Socket / local Podman machine and derived Unix socket |
| Windows/WSL2 funktioniert / Windows or WSL2 works | tatsächlicher Lauf auf Windows/WSL2 / actual run on Windows or WSL2 |
| Linux funktioniert / Linux works | tatsächlicher Lauf auf Linux / actual run on Linux |

**DE:** Nicht verfügbare Plattformen werden mit Grund als übersprungen
dokumentiert. Eine erfolgreiche macOS-Prüfung ist keine vollständige
Cross-Platform-Akzeptanz.

**EN:** Record unavailable platforms as skipped with a reason. A successful
macOS check is not complete cross-platform acceptance.

Zurück zum [Betriebsindex](README.md). / Return to the
[operations index](README.md).

## Historischer Feature-003-Abnahmestand / Historical Feature 003 Acceptance State

**DE:** Der folgende Abschnitt beschreibt den damaligen Feature-003-Stand,
nicht das neue Pruefimage. Aktuelle Grenzen stehen im
[Versionsabgleich](../maintenance/toolchain-version-audit-2026-11-06.md) und
in den [Nachpruefungen](../security/toolchain-followups-2026-10-25.md).
Die alten Befehle sind historische Referenz, kein Auftrag zur Wiederholung
eines Gesamtmodus oder zur Aenderung abgeschlossener Run-States.

**EN:** This section describes the earlier feature state, not the new audit
image. Current boundaries are in the version audit and follow-ups. Commands
below are historical reference, not authority to rerun the all mode or change
completed run states.

**DE:** Fuer den damaligen technischen Stand wurden Build, Runtime, sechs
Sprachen, zwei Skriptgrundlagen, sechs Agenten-CLIs, Dispatcher-Dry-run,
Audit-Stopp und eine SBOM-/Scan-Kette bereits gegen das unveraenderte Image
`sha256:5bec1910211e61f60d140907a75689f9f6e31c2ec5baceaac7ff10b99d846eaf`
belegt. Diese teuren Schritte werden nicht zur Beruhigung wiederholt.

**EN:** Build, runtime, six languages, two scripting foundations, six agent
CLIs, dispatcher dry-run, audit stop, and one SBOM/scan chain are already
evidenced against the unchanged image above. These expensive steps are not
repeated merely for reassurance.

Die verbleibende lokale Reihenfolge ist textlich vollstaendig: Dokumentation
und A11Y pruefen, fehlende menschliche und Plattformnachweise offen erfassen,
Agentenparitaet pruefen, Secret-Scans ausfuehren und danach genau einmal den
Gesamtmodus starten. Ein `Blocked` wegen fehlender Learner-, Linux-/Windows-
oder Critical/High-Dispositionen ist ein ehrliches Ergebnis. / The remaining
local order is: validate docs and accessibility, record missing human and
platform evidence as open, check agent parity, run secret scans, then invoke
the all mode exactly once. A blocked result from learner, platform, or open
Critical/High dispositions is honest.

```bash
bash scripts/test-ade-sandbox-hardening.sh --mode documentation \
  --evidence docs/security/secure-development/2026-08-30-container-hardening/verification-evidence.json
bash scripts/check-homogeneity.sh --dry-run --no-patch "$PWD"
uvx pre-commit run --all-files
bash scripts/scan-agent-secrets.sh --fail-on-high .
```

Moegliche echte Secret-Funde werden ohne Trefferinhalt an einen Menschen
eskaliert. / Possible real secret findings are escalated without recording
match contents.
## Dokumentation als PDF / Documentation as PDF

**DE:** Ubuntu `pdfinfo` kann bei einem gueltigen Typst-PDF die Meldung
`Syntax Error: Suspects object is wrong type (boolean)` ausgeben. Der
[Upstream-Bericht](https://github.com/typst/typst/issues/7140) beschreibt einen
Poppler-Prueffehler fuer `Suspects=false`. Der Smoke-Test unterdrueckt die
Meldung nicht und prueft weiterhin Exitcodes, Seitenzahl und Textinhalt.

**EN:** Ubuntu `pdfinfo` can emit the diagnostic above for a valid Typst PDF.
The linked upstream report describes a Poppler check bug for `Suspects=false`.
The smoke test keeps the diagnostic visible and still checks exit codes,
page count, and text content.

**DE:** Pandoc wandelt Markdown in Typst-Quelltext um. Typst setzt daraus das
PDF. Lychee prueft Links; Tinymist stellt den Typst-Sprachserver fuer Editoren
bereit. Alle vier CLIs sind im Image enthalten. Apple Silicon verwendet
`linux/arm64`; Intel-/AMD-Windows und dessen Ubuntu/WSL2 verwenden
`linux/amd64`. Podman waehlt die native Architektur ohne Rosetta-Voraussetzung.

**EN:** Pandoc converts Markdown to Typst source, and Typst creates the PDF.
Lychee checks links; Tinymist provides the Typst language server for editors.
All four CLIs are included in the image. Apple Silicon uses `linux/arm64`;
Intel/AMD Windows and its Ubuntu/WSL2 use `linux/amd64`. Podman selects the
native architecture without requiring Rosetta.

Im Container / Inside the container:

```bash
pandoc documentation.md --standalone --to=typst -o documentation.typ
typst compile documentation.typ documentation.pdf
```

Separater Funktionstest vom Host / Standalone functional test from the host:

```bash
podman compose exec ade bash /ade-dev-sandbox/scripts/smoke-test-documentation.sh
```

**DE:** Der Test prueft Versionen, lokale Links (auch einen erwarteten Fehler),
Markdown-zu-PDF-Konvertierung, Seitenzahl und extrahierten Text. Er verwendet
temporaere Dateien und keine externen Downloads. Der vollstaendige
Toolchain-Smoke-Test fuehrt ihn ebenfalls aus. Das Ergebnis ist kein Nachweis
der PDF-Barrierefreiheit. Tinymist ist ein CLI-Sprachserver; eine Editor-
Erweiterung wird dadurch nicht automatisch installiert.

**EN:** The test checks versions, local links (including an expected failure),
Markdown-to-PDF conversion, page count, and extracted text. It uses temporary
files and no external downloads. The full toolchain smoke test also runs it.
The result does not prove PDF accessibility. Tinymist is a CLI language
server; installing it does not automatically install an editor extension.

## Abhaengigkeits-PRs / Dependency PRs

DE: Der [Dependabot-Wartungspfad](../../.github/DEPENDENCY-MAINTENANCE.md)
erklaert Wochenlauf, Sicherheitsgruppen, Review und Fehleranalyse.
Dependabot pflegt den Basisimage-Digest; der [Pin-Workflow](../security/dependency-update-policy.md) prueft ARG-Updates mit Podman.

EN: The [Dependabot maintenance guide](../../.github/DEPENDENCY-MAINTENANCE.md)
explains weekly checks, security groups, review and troubleshooting.
Dependabot maintains the base-image digest; the [pin workflow](../security/dependency-update-policy.md) validates ARG updates with Podman.
