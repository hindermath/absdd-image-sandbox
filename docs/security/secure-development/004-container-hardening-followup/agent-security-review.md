# Agent Security Review — Feature 004

## Agenten im Profil all / Agents in the all profile · 2026-12-23 · T036–T039

### Deutsch

**Quelle** `6e25a85e5eb1fd3b23ed22df505680612c08cb35`. Die Tabelle bindet
die Sollversionen im [Dockerfile](../../../../Dockerfile#L39) an die
Konfiguration im Repository. T059 muss die tatsächlichen Versionen und
wirksamen Einstellungen am separaten Kandidaten prüfen. Die historischen
Testergebnisse unten gelten nur für ihre damaligen Eingaben.

[Compose](../../../../compose.yml#L54) trennt fünf Agenten-Volumes. Alle
Clients laufen im selben Dienst als `adedev`. Dateien, Projektkontext und
Umgebungswerte können deshalb mehreren Prozessen zugänglich sein.
`opencode.env` wird auf Dienstebene geladen. Für Tests nur künstliche
Werte verwenden. Das [Read-only-Profil](../../../../compose.read-only.yml)
ergänzt unter anderem ein beschreibbares Volume für `.local/state`.
Die Freigabe von Port 5199 am Host ist auf Loopback begrenzt. Der
[Webstarter](../../../../scripts/opencode-web.sh) prüft das lokale Passwort
und lauscht im Container auf allen IPv4-Schnittstellen.

### English

**Source** `6e25a85e5eb1fd3b23ed22df505680612c08cb35`. The table links
Dockerfile target versions to repository settings. T059 must check actual
versions and effective settings on a separate candidate. Historical tests
below apply only to their original inputs.

Compose separates five agent volumes. All clients run as `adedev` in the
same service. Several processes may therefore access files, project context
and environment values. Compose loads `opencode.env` for the service.
Use synthetic values in tests. The read-only profile adds writable state,
including a volume for `.local/state`. The host publishes port 5199 on
loopback only. The web launcher checks a local password and listens on all
IPv4 interfaces inside the container.

### Einstellungen und Speicher / Settings and storage

| Client | Konfiguration und Zustand / Configuration and state | Updates und offene Prüfung / Updates and pending checks |
|---|---|---|
| OpenCode 2.2.6 | [Globale Regeln / Global rules](../../../../opencode.jsonc), `opencode_data`, `share=disabled`. | `update=disable`. Projekt-, Agenten-, Inline- und Subagentenregeln in dieser Version prüfen. / Verify project, agent, inline and subagent rules in this version. |
| Codex 0.164.0 | [Vorgaben / Defaults](../../../../codex/config.toml), [Grenzen / Limits](../../../../codex/requirements.toml), `CODEX_HOME` → `codex_data`. Erlaubte Modi / Allowed modes: `read-only`, `workspace-write`. | npm-Pin. Kein belegter Selbstupdate-Schalter. Nutzer- und Projekteinflüsse sowie [Bubblewrap](../../../../scripts/codex-bwrap-wrapper.sh) prüfen. / No proven self-update switch. Verify user and project settings and Bubblewrap. |
| Claude Code 2.1.319 | `CLAUDE_CONFIG_DIR` → `claude_data`, Nutzer- und Projektdateien / user and project files. | `DISABLE_AUTOUPDATER=1` im Image und in Compose. Wirksamkeit offen. / Set in image and Compose. Effect open. |
| Gemini CLI 0.65.0 | `GEMINI_CLI_HOME` → `gemini_data`, [Systemkonfiguration / System settings](../../../../gemini/system-settings.json). | `general.enableAutoUpdate=false`. Systempfad und Vorrang gegenüber Nutzer und Workspace prüfen. / Verify system path and precedence over user and workspace. |
| GitHub Copilot CLI 1.0.106 | `COPILOT_HOME` → `copilot_data`, lokale Einstellungen und Projektkontext / local settings and project context. | `COPILOT_AUTO_UPDATE=false` im Image. Wirkung für CLI und Plugins offen. / Set in image. CLI and plugin effects open. |
| Antigravity CLI 1.4.7 | `agy`, Auditpfad unter `gemini_data`. Kein eigenes Volume. Tatsächlichen Schreibort verifizieren. / Audit path under `gemini_data`. No dedicated volume. Verify actual writes. | `AGY_CLI_DISABLE_AUTO_UPDATE=true` im Image. Konfigurationsvorrang und Wirkung offen. Printmodus experimentell. / Set in image. Precedence and effect open. Print mode experimental. |

### Prüfgrenzen / Review limits

DE: Am 23.12.2026 bestanden auf macOS ARM64 mit Python 3.11.14 alle 44 Tests
zu OpenCode-Regeln und Webstart, Audit-Metadaten, Werkzeugversionen,
Home-Baseline und Spec-Kit-Patch. Basis `6e25a85` mit den lokalen LP2-Tests.
Der Pakettest prüft den eindeutigen 2.x-Pin (hier 2.2.6) und die Zuordnung
zum npm-Paket. Zwei zusätzliche synthetische Fälle kehren die Reihenfolge
von Freigabe und Verbot um. Beide bestätigen die Grenze des Modells.

EN: On 23 December 2026 all 44 tests for OpenCode rules and web launch,
audit metadata, version pins, Home Baseline and the Spec Kit patch passed
on macOS ARM64 with Python 3.11.14 at `6e25a85` plus local LP2 tests.
The package test checks a unique 2.x pin (here 2.2.6) and its npm mapping.
Two added synthetic cases reverse the order of allow and deny rules.
Both demonstrate the limits of the model.

DE: Der [synthetische Test](../../../../scripts/tests/test_opencode_v2_policy.py)
und seine [Fälle](../../../../scripts/tests/fixtures/hardening-followup/opencode-v2-layer-cases.json)
modellieren die letzte passende Regel. Eine spätere Freigabe kann den
modellierten Leseschutz für `.env` aufheben. Das Modell belegt weder die
interne Regelzusammenführung noch eine wirksame Schleifenbegrenzung.
Bei Versions- oder Regelwechsel und vor realer Nutzung bewerten Maintainer
und Security Review `UPD-V2-LOOP` und `UPD-V2-AUDIT` erneut. Beide bleiben
`Open`. Der [Export](../../../../scripts/audit-export.sh#L129) markiert
Datenbankmetadaten mit `session_coverage=not-exported`. Datenbankinhalte,
WAL/SHM, Dialoge und Zugangsdaten bleiben ausgeschlossen.

EN: The linked synthetic test cases model the last matching rule. A later
allow rule can remove the modelled read protection for `.env`. Actual rule
merging and loop prevention remain unverified. The maintainer and Security
Review reassess `UPD-V2-LOOP` and `UPD-V2-AUDIT` on version or rule changes
and before real use. Both remain `Open`. The exporter tags database metadata
with `session_coverage=not-exported`. Exclude database contents, WAL/SHM,
conversations and credentials.

DE: Bei allen sechs Clients können nach Einrichtung eines Dienstes
Aufgaben, Quelltext und Dialog an diesen Dienst gelangen. Vor geschützten
Daten müssen die zuständigen Personen Anbieter, Modell, Region, Zugriff
und Aufbewahrung klären. Die Schalter begrenzen geplante Selbstupdates.
Manuelle Aufrufe, lokale Einstellungen und Umgebungsänderungen sind separat
zu prüfen. Der [Updateweg](../../dependency-update-policy.md) führt über
geprüfte Pins und einen neuen Build. Die [Bestandsaufnahme](dependency-audit.md)
beschreibt die Paketquellen.

EN: Once a service is configured, each of the six clients may send tasks,
source code and conversations to that service. Responsible people must
review provider, model, region, access and retention before using protected
data. The settings target automatic updates. Review manual commands, local
settings and environment changes separately. The update path uses reviewed
pins and a new build. The inventory identifies package sources.

| Weitere Quelle / Additional source | SHA-256 |
|---|---|
| `compose.read-only.yml` | `62481c34f5c36cdc75399a24024e7d35349bdc0355df1005114c6847c263c070` |
| `gemini/system-settings.json` | `6a813a4a219dc135b96f50290e3b4e785577f9d9cd6174039eeb3d4618cfd180` |
| `scripts/audit-export.sh` | `a69d9af94d328ddab4c68226a14ab50968a8313b9504518631effc9c6e5feacf` |

Weitere Hashes für Image-Quellen, Compose, OpenCode und Codex stehen im
[T047-Inventar](crypto-tls-inventory.md). / See T047 for remaining image
input, Compose, OpenCode and Codex hashes.

## Historischer Stand / Historical record · 2026-10-31

Stand: 2026-10-31. Sollversionen und Basiskonfiguration aus `Dockerfile`,
`opencode.jsonc`, `codex/{config,requirements}.toml`, `compose.yml`; kein
Providerlogin, Modellaufruf oder Zugriff auf persistente Agentendaten.

## Deutsch

| Client / Sollversion | Konfigurationsschichten und Zustand | Datenfluss bei bewusster Nutzung | Updateweg und aktueller Schalter |
|---|---|---|---|
| OpenCode 2.1.4 | Image kopiert globale `opencode.jsonc` nach `/home/adedev/.config/opencode/`; User-/Projekt-/Agenten-/Inline-Overrides können je nach V2-Präzedenz wirksam werden. Persistente Daten unter `opencode_data`. | Projektinhalt, Prompts und Antworten können nach Providerwahl an den gewählten Dienst gehen; im Repo kein Schlüssel/Modell vorausgewählt. | `update: disable` in globaler Konfiguration; Image/Renovate ist vorgesehener Updateweg. Die [V2-Konfiguration](https://dev.opencode.ai/v2/docs/config/) dokumentiert, dass Projektwerte dieses Updatefeld nicht überschreiben. |
| Codex 0.164.0 | `/etc/codex/config.toml` als Default, `/etc/codex/requirements.toml` als restriktive Vorgaben; User- und Projektkonfiguration weiter möglich innerhalb der Vorgaben. `codex_data` separat. | Nach Anmeldung können Aufgaben-/Kontextdaten an den gewählten Dienst gehen; kein Provider/Modell im Image erzwungen. | npm-Paket ist gepinnt; kein belegter, im Container laufender Selbstupdater. User-initiiertes CLI-/npm-Update wird nicht als ausgeschlossen behauptet. |
| Claude Code 2.1.310 | `CLAUDE_CONFIG_DIR=/home/adedev/.claude` mit `claude_data`; lokale Settings/Projektdateien bleiben mögliche Overrides. | Nach Anmeldung können Projektkontext und Dialog an den Dienst gehen. | `DISABLE_AUTOUPDATER=1` im Image; [Anthropic-Dokumentation](https://docs.anthropic.com/en/docs/claude-code/getting-started) nennt diesen Schalter. |
| Gemini CLI 0.65.0 | `GEMINI_CLI_HOME=/home/adedev/.gemini-home`, persistentes `gemini_data`; User-/Workspace-Settings sind möglich. Neues root-eigenes `/etc/gemini-cli/settings.json` enthält `general.enableAutoUpdate=false`. Der [Quellstand v0.65.0](https://raw.githubusercontent.com/google-gemini/gemini-cli/v0.65.0/packages/cli/src/config/settings.ts) mischt System-Overrides nach User/Workspace; die [v0.65.0-Settings](https://raw.githubusercontent.com/google-gemini/gemini-cli/v0.65.0/docs/cli/settings.md) nennen `true` als Default. | Anmeldung/Projektfreigabe kann Code und Dialog an Google-Dienste senden; keine Anmeldung im Image. | System-Override deaktiviert automatische Updates; npm/Renovate bleibt Updateweg. `GEMINI_CLI_SYSTEM_SETTINGS_PATH` oder CLI-/Umgebungs-Overrides können die Wirksamkeit verändern und brauchen nativen Test. |
| GitHub Copilot CLI 1.0.103 | `COPILOT_HOME=/home/adedev/.copilot` mit `copilot_data`; benutzereigene Einstellungen/Projektkontext möglich. | Nach Anmeldung können Projektkontext und Dialog an GitHub-Dienste gehen. | `COPILOT_AUTO_UPDATE=false` laut [GitHub-Referenz](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) für CLI und First-Party-Plugins. |
| Antigravity CLI 1.4.7 | `agy` ist native Release-Binärdatei; Zustand unter `gemini_data` geteilt, keine separate Antigravity-Volume-Isolation behauptet. Konfigurations- und Berechtigungsebenen der Binärdatei bleiben versionsgebunden zu prüfen. | Nach expliziter Anmeldung können Kontext/Dialog an Google-Dienste gehen; Printmodus ist im Dispatcher experimentell. | `AGY_CLI_DISABLE_AUTO_UPDATE=true` gesetzt. [Upstream-Issue #1046](https://github.com/google-antigravity/antigravity-cli/issues/1046) zeigt `true` mit Logbeleg für 1.2.6 und dass `1` dort nicht reicht; für 1.4.7 ist native Wirkung Open. |

### Synthetische Wirkungsprüfung und Grenzen

`scripts/tests/test_opencode_v2_policy.py` prüft den aktuellen globalen
OpenCode-Regelsatz, Exclusions und eine explizit **synthetische** Folge
globaler, Agenten-, Projekt- und Subagentenregeln. Die Fälle zeigen auch,
dass spätere passende Allow-Regeln den modellierten Schutz schwächen können.
Sie prüfen keine interne Merge-Implementierung des installierten CLI.
Ein isolierter Fake-Updater prüft die fünf gesetzten Werte und einen
Negativfall; er startet keinen Agenten und keinen Download. Sieben Tests
bestanden auf dem macOS-Host am 2026-10-31. Vollzug bei Image-Start,
Projekt-Overrides, echte Subagentenberechtigungen und Modellschleifen sind
damit **nicht** belegt.

`UPD-V2-LOOP` bleibt Open: Owner Security Review mit Repository Maintainer;
Trigger vor freigabepflichtiger realer Nutzung, bei OpenCode-V2-Update oder
Änderung von Agenten-/Projektkonfiguration. Bis zur Entscheidung keine
unbeaufsichtigten realen Modell-/Providerläufe als Nachweis verwenden.
Das Repo ist kein Zugriffsschutz gegen bewusst gewählte eigene CLI-Flags,
User-Dateien oder Host-/Containerrechte. Die getrennten Volumes verhindern
keinen Datenfluss an einen explizit angemeldeten Provider.

### Disposition T038/T039

Der aktuelle Quellstand zeigt automatische Updates als behebbaren Defekt bei
Gemini, Copilot und Antigravity; die engen Schalter stehen jetzt im Image.
Claude und OpenCode waren bereits deaktiviert. Für Codex ist kein belegter
Selbstupdatepfad in diesem Paketstand identifiziert; er bleibt als
Nutzungs-/Updategrenze dokumentiert. Die vorhandenen OpenCode- und
Codex-Regeln wurden nicht gelockert. Es ist keine zusätzliche
Override-/Ausschlusslücke belegt, die eine breite Rechteänderung rechtfertigt.
Native Wirksamkeit und Versionschecks folgen im separaten T059-Build.

## English

The table records each of the six image clients separately, with intended
version, configuration layers, persistent state, possible provider data flow
and update control. No image provider or model is preselected. The isolated
seven-case policy suite and fake updater check committed controls only; they
do not prove CLI behavior, provider isolation or real loop limits. Gemini,
Copilot and Antigravity update switches have been added narrowly. OpenCode and
Claude controls were already present. `UPD-V2-LOOP`, version-specific native
effects and any owner approval remain Open before approval-bound real use.
