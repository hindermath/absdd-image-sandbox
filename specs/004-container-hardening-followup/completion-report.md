# Feature 004 – Lieferstand und offene Abnahme / Delivery and pending acceptance

## Lokaler Abschluss / Local closeout · 26.12.2026

**DE · Der Arbeitsauftrag auf Mac C ist beendet. Die Abnahme von Feature 004
bleibt gesperrt.** 66 von 80 Aufgaben sind abgehakt. Die
[verbindliche Übergabe](../../docs/security/secure-development/004-container-hardening-followup/handoff.md)
nennt für alle 14 übrigen Aufgaben die verantwortliche Rolle, Voraussetzung
und den benötigten Nachweis. Die Entscheidung ändert weder Anforderungen
noch Reihenfolge. Es gibt keinen automatischen Start der Selbstprüfung.

Der lokale Commit `0bfd52bc8a8204c0c6cec00e9052752b982051d3` enthält
41 Dateien mit 2372 hinzugefügten und 46 gelöschten Zeilen einschließlich
Nachweisen. Der geprüfte Index entspricht dem Commit-Baum. Der reguläre
Hook bestand. [Drei weitere isolierte Tests](../../docs/security/secure-development/004-container-hardening-followup/coverage-platform-handoff.md)
ergänzen die unten stehende Auswahl. Die flüchtige ARM64-Variante ist
entfernt. Eine belastbare Aussage zu Critical- und High-Befunden des
regulären Zielimages fehlt. Keine erneute Imageprüfung, kein Push,
kein Merge und keine Betriebsfreigabe.

**EN · Work on Mac C is closed. Feature 004 acceptance remains blocked.**
66 of 80 tasks are checked. The binding handoff identifies the responsible
role, prerequisite and evidence for each of the 14 remaining tasks.
Requirements and sequence stay unchanged. No self-assessment starts
automatically.

The local commit above covers 41 files with 2372 additions and 46 deletions
including evidence. Its tree matches the validated index. The regular hook
passed. Three additional isolated tests supplement the selection below.
The temporary ARM64 derivative was removed. Critical and High findings for
the intended standard image are unknown. No new image assessment, push,
merge or operational approval.

## Zwischenbericht / Interim report · 26.12.2026 · Mac C

DE: **66 von 80 Aufgaben bearbeitet und abgehakt. 14 bleiben offen.**
Von 24 offenen Aufgaben wurden zehn für den lokalen Umfang erledigt.
T067 betrifft die Erstellung der Nachweise. T069/T070 dokumentieren die
vorbereitete Übergabe und die Sperre. T071/T072 betreffen Regelabgleich
und Dokumentation. T074/T075 betreffen Statistikprüfung und Eingabefrische.
T076 bezeichnet nur diesen Zwischenbericht. T077/T078 dokumentieren
Sitzung und Bereinigung. Die Gesamtprüfung `All` meldet in Bash und
PowerShell `Blocked` mit Exit 3. Keine technische oder menschliche Freigabe.

1. Abgleich der [Aufgaben](tasks.md) und 323 Quellbindungen. Die Serie
   blieb unverändert. Kein neuer Intake, Commit, Push, PR oder Rollout.
2. [Messung](../../docs/security/secure-development/004-container-hardening-followup/secure-coding-review.md) und
   Korrekturen an sieben Testdateien mit 73 hinzugefügten und fünf
   gelöschten Zeilen. Die übrigen Änderungen betreffen Anleitung, Status
   und Nachweise. Keine Änderung des produktiven Dockerfiles.
3. In der Q2-Auswahl bestanden 545 Tests, 14 wurden übersprungen.
   Der anfängliche Intake-Fehler ist im Wiederholungslauf behoben.
   Weitere 21 .NET-Fälle bestanden. Getrennte [ARM64-Prüfung](../../docs/security/secure-development/004-container-hardening-followup/platform-macos.md)
   mit zehn Containerfällen und zwei Offline-Profilen auf dem Derivat
   `32e4e039fde4`. Der reguläre Build scheiterte am Swift-Download.
   Der erste abgeleitete Build stoppte an der Speicherschwelle.
   Das Ausweichen auf eine vorhandene Schicht und einen temporären
   Paketcache ist ein eigener Teststand. Dieser wurde entfernt.
4. [Dokumentationsprüfung](../../docs/security/secure-development/004-container-hardening-followup/documentation-review.md),
   [Sitzungslog](../../docs/security/agent-session-log/2026-12-26-2053.md)
   und [Übergabe](../../docs/security/secure-development/004-container-hardening-followup/handoff.md). Die VM ist wieder gestoppt.
   Keine zusätzlichen Scans. Der Bestand der geschützten Sandbox blieb gleich.

EN: **66 of 80 tasks checked, 14 open.** Ten of the 24 outstanding tasks
were addressed within local scope. T067 records evidence creation. T069/T070
prepare the handoff and document the block. T071/T072 cover rule parity and
documentation. T074/T075 cover statistics checks and input freshness.
T076 covers this interim report only. T077/T078 cover the log and cleanup.
Both Bash and PowerShell report `All` blocked with exit 3. No technical or
human approval.

1. Reconciled tasks and 323 source references. Series unchanged. No new
   intake, commit, push, pull request or rollout.
2. Seven test files changed by 73 additions and five deletions. Other
   changes concern instructions, status and evidence. Production Dockerfile unchanged.
3. Selected Q2 tests had 545 passes and 14 skips after fixing the intake test.
   A separate 21 .NET tests passed. Ten container cases and both offline
   profiles passed on derivative `32e4e039fde4`. Swift download failures
   prevented the ordinary build. The first derivative hit the storage guard.
   Resuming from a local layer with a temporary package cache produced a
   separate test image. It was removed.
4. The documentation checks, session log and handoff are linked above.
   VM restored to stopped. No additional scans. Protected inventory unchanged.

| Aufgaben / Tasks | Restarbeit / Remaining work |
| --- | --- |
| T043, T044, T053 | Zweigquoten, vollständige Varianten und Freeze / Branch thresholds, all variants and freeze |
| T059, T060, T061 | Regulärer Kandidat, Web, Windows und WSL2 / Standard candidate, web, Windows and WSL2 |
| T063, T064 | Aktuelle SBOM und Befunddispositionen / Current inventory and dispositions |
| T065, T066 | Menschliche Zugänglichkeitsprüfung und Pilot / Human accessibility review and pilot |
| T068, T079 | Unabhängiger Review und endgültige Übergabe / Independent review and final handoff |
| T073 | Ausgenommene Lieferprüfungen / Excluded delivery checks |
| T080 | Gesondert autorisierte Archivierung / Separately authorised archival |

DE: Git-Vergleich `6e25a85..9d63f04` vor dieser lokalen Arbeit.
199 Dateien, +81657/−4652 Zeilen und zehn Nicht-Merge-Commits einschließlich
generierter Nachweise. Keine Aussage über aktive Arbeitszeit oder Menge
der Programmlogik. Der folgende Stand ist historisch.
EN: The prior Git range above covers 199 files, +81657/−4652 lines and ten
non-merge commits including generated evidence. These figures measure
neither active time nor program logic. Earlier sections below are historical.

> Zwischenbericht / Interim report · Mac C · 24.12.2026
> **Q1 Ready · Gesamtfreigabe offen / Overall acceptance open**

## Ergebnis der Übergabe / Handoff outcome

DE: Der [unabhängige Review](../intake-review-reports/sandbox-development-lifecycle.md)
bestätigt die fünf Lastenhefte ohne offene Befunde oder Risikoannahmen.
Vier erneuerte Belege enthalten nach der CI-Korrektur 323 Quellverweise. Die
[Quellnachweise](../../docs/security/secure-development/004-container-hardening-followup/input-bindings.md)
enthalten die Prüfsummen und den Vorgänger. Die [Aufgaben](tasks.md)
bleiben mit 24 offenen Einträgen einschließlich T080 maßgeblich.
Die Lieferung per MergeAndSync mit Admin-Bypass ist ausdrücklich beauftragt.
Sie setzt technische Prüfungen voraus. Eine Aktivierung, eine menschliche
Abnahme oder ein Start der Folgeaufträge ist damit nicht verbunden.

EN: The independent review found no open issues in the five requirements
documents and accepted no risks. Four renewed receipts now bind 323 references.
The input record includes hashes and predecessor evidence. The task list
retains 24 open items including T080. The owner requested MergeAndSync
with admin bypass for this delivery, subject to technical checks. Runtime
activation, human acceptance and future tasks remain separate.

| Prüfung / Check | Ergebnis / Result |
|---|---|
| Intake-Validatoren / validators, Bash und PowerShell | Konfiguration, fünf Belege, Vorgang, Manifest, Serienbeleg und Review bestanden / configuration, five receipts, operation, manifest, series receipt and review passed |
| Serienstatus / Series status | 1 Wurzel, 5 Kanten, nur Position 2 Eligible. 1.563 unveränderte Dateihashes / 1 root, 5 edges, only position 2 Eligible. 1,563 unchanged file hashes |
| Vier Katalogtests / Four catalog tests | Bestanden, historische Abdeckung bleibt getrennt / Passed, previous coverage remains historical |
| Podman Compose | `podman-compose config` bestanden, kein Start / passed, no startup |
| Daybreak und Grype | Keine neuen Läufe / no new runs |

## Nachtrag zu PR 171 / PR 171 follow-up

DE: Die CI meldete einen frei wählbaren Pfad im OpenCode-Test. Dieser
akzeptiert jetzt nur die installierte Policy. CodeQL bestätigte die
Korrektur auf `1eebe62`. Der Linux/AMD64-Build bestand auf diesem Stand.
Die Wartungstests brauchen die Git-Historie und die neuen Hashes der
geprüften Skripte. Die historischen Kataloge bleiben unverändert.
47 Schnittstellentests und vier Katalogtests bestanden lokal. In der
Bash-Suite bestanden fünf Tests, einer benötigte optionale Parser.
Die drei historischen LP7-Testimages wurden nach Sicherung der Nachweise
entfernt. Für T059 ist ein neuer ARM64-Build erforderlich.

EN: CI flagged a configurable path in the OpenCode test. It now checks
only the installed policy. CodeQL confirmed the fix at `1eebe62` and
the Linux/AMD64 build passed there. Maintenance tests need Git history
and updated hashes for reviewed scripts. Historical catalogs remain
unchanged. All 47 interface tests and four catalog tests passed locally.
Five Bash tests passed and one needed optional parsers. The three
historical LP7 test images were removed after preserving their evidence.
T059 requires a new ARM64 build.

## Git-Lieferung / Git delivery

DE: [PR #171](https://github.com/hindermath/absdd-image-sandbox/pull/171)
lieferte `2b1a672` mit 25 erfolgreichen Prüfungen, zwei ausgelassenen
Update-Jobs und keinem offenen Thread per Admin-Bypass. Der Merge
`99c0ecd` und das lokale main stimmten überein (0/0). Gegenüber
`6e25a85` änderten sich 199 Dateien (+81.625/−4.652), davon 70
Intake-Dateien (+50.643/−687). Der anschließende
[GitHub-Job](https://github.com/hindermath/absdd-image-sandbox/actions/runs/51619802123)
deutete drei archivierte Markdown-Texte als pip-Paketlisten.
Die Korrektur ändert ihre Endung von `.txt` zu `.md` ohne Inhaltsänderung.

EN: PR #171 delivered `2b1a672` with 25 passing checks, two skipped update
jobs and no unresolved threads using the authorized admin bypass. Local
main matched merge `99c0ecd` (0/0). Compared with `6e25a85`, 199 files
changed (+81,625/−4,652), including 70 intake files (+50,643/−687).
The subsequent GitHub job interpreted three archived Markdown documents
as pip package lists. The correction changes their extension from `.txt`
to `.md` with identical file contents.

## Umfang beim ersten Berichtsstand / Scope at first report

DE: Vergleich von `6e25a85` mit dem ersten Commit, der diesen Bericht
enthält, nach `1aec100` und `e2454fd`. Nettovergleich mit `git diff --numstat`.
Dieser Bericht, das aktuelle Sitzungslog und nachfolgende Statistikwerte
sind ausgeschlossen. Jede Datei gehört zu genau einer Gruppe.
Die großen Nachweisdateien zählen nicht als Programmlogik.

EN: Net file comparison from `6e25a85` to the commit that first added
this report after the two named commits. This report, the current session log and later
statistics changes are excluded. Each file belongs to one group.
Generated records do not represent program logic.

| Gruppe / Group | Dateien / Files | + | − |
|---|---:|---:|---:|
| Skripte und Konfiguration / Scripts and configuration | 20 | 231 | 166 |
| Tests und Testdaten / Tests and fixtures | 26 | 2310 | 48 |
| Intake-Belege und Archive / Intake evidence and archives | 51 | 34577 | 681 |
| Sicherheitsdokumentation und Nachweise / Security documentation and evidence | 55 | 27633 | 3282 |
| Übrige Texte und Spezifikationen / Other documents and specifications | 22 | 417 | 410 |
| Gesamt / Total | 174 | 65168 | 4587 |

DE: LP1–LP6 wurden am 23. Dezember eingecheckt, LP7 mit OpenCode Web am
24. Dezember. Danach folgten die Paketkorrekturen und die erneute Serienprüfung.
Die Git-Zeitstempel belegen die Reihenfolge. Aktive Arbeitszeit wurde nicht
erfasst. [Spezifikation](spec.md), [Schnellstart](quickstart.md) und
[Lieferkettennachweis](../../docs/security/secure-development/004-container-hardening-followup/supply-chain-evidence.md)
beschreiben den technischen Umfang und die Prüfgrenzen.

EN: LP1–LP6 preceded LP7 with OpenCode Web. Dependency updates and series
review followed on 24 December. Git timestamps show sequence only. Active
work time was not recorded. The specification, quickstart and supply-chain
evidence document the technical scope and limits.

## Nachtrag zur Paketkorrektur / Dependency follow-up · 24.12.2026

DE: [15 Gruppen](../../docs/security/secure-development/004-container-hardening-followup/supply-chain-evidence.md)
decken alle 357 bisherigen Critical-/High-Treffer ab. Der Build aktualisiert
Go, drei daraus erstellte Werkzeuge, Syft, die .NET-Basis und PowerShell.
Er setzt eine Ubuntu-Mindestversion und entfernt den Go-Buildcache.
30 lokale Tests und 80 PowerShell-Prüfaussagen bestanden. Die gezielten
ARM64-Prüfungen liefen in temporären Containern auf dem bisherigen Image.
Der freie VM-Speicher betrug vor dem Test rund 16,7 GiB. Oberhalb der
8-GiB-Reserve blieben 8,7 GiB für ein bisher 11,1 GiB großes Image.
Kein Vollbuild und kein weiterer Scan. Die neue Paketwahl ist kein
Freigabenachweis. Q1 wurde anschließend erneuert.

EN: All 357 previous Critical and High matches belong to 15 groups.
Updated the Go compiler, three tools built with it, Syft, the .NET base
and PowerShell. Enforced an Ubuntu version floor and removed Go build
caches from future builds. 30 local tests and 80 PowerShell assertions
passed. Disposable ARM64 checks used the previous image. With 16.7 GiB
free, only 8.7 GiB remained above the reserve for a previously 11.1 GiB
image. No full rebuild or additional scan. These changes do not grant
approval. The later review renewed Q1.

## Ergebnis des vorigen Arbeitsblocks / Previous work block

DE: Die lokale Sicherheitskorrektur umfasst gehärtete Git-Inventarisierung,
Codex-Prozessgrenzen, isolierte Audit-/Wartungs-Python-Helfer, rezeptfreie
CMake-Bereinigung und die korrigierte OpenCode-Policy. Agentische KI bleibt
mit erlaubter Dateilektüre und freigabegesteuerter Bearbeitung/Shell nutzbar.
Das V2-Suchwerkzeug grep bleibt wegen fehlender read-Pfadprüfung gesperrt.

EN: Local security fixes cover safe Git inventory, Codex process isolation,
isolated audit/maintenance Python helpers, recipe-free CMake cleanup and
the corrected OpenCode policy. Agentic work remains available through allowed
reads and approved edits/shell commands. V2 grep is blocked because it does
not enforce read path denies.

| Bereich / Area | Ergebnis und Grenze / Outcome and limit |
|---|---|
| ARM64-Kandidat / candidate | `sha256:6f27f5b52468e9e409676a4e1733625b88048d8f0a23a06f858ca0ae8c97a238`, gecachtes LP7-Derivat / cached LP7 derivative; kein voller Pull-/Release-Build / not a full release build |
| Policy | 8 Hosttests und 22 Originalscanner-/Evaluator-Assertions bestehen / host tests and pinned upstream assertions pass; tatsächliche Kandidaten-Policy hashgleich / actual candidate policy hash matches |
| Bindung und SBOM-Normalisierung / binding and normalization | 4 Bindungs- plus 1 SBOM-Test bestehen / 4 binding and 1 SBOM test pass |
| Image-SBOM | Syft 1.55.0, CycloneDX 1.7, 28.897 Komponenten / components; exakte Image-/Artefaktbindung im Nachweis / exact binding in evidence |
| Image-Schwachstellen / vulnerabilities | Grype 0.117.0: 16 Critical, 341 High-Rohmatches / raw matches. Individuelle Dispositionen offen / individual dispositions open; Freigabe gesperrt / approval blocked |
| Ergänzende NuGet-Abdeckung / additional NuGet coverage | 16 externe Pakete aus Source-/Test-Locks, 0 Treffer im offiziellen NuGet-Sicherheitsfeed / external source/test-lock packages, 0 official NuGet feed matches; NuGet.Versioning wertet Bereiche aus / evaluates version ranges |
| Daybreak | In diesem Arbeitsblock nicht durchgeführt; Nutzer verlangt Abschluss ohne weitere Scanfolge / not performed in this work block; user requested closeout without further scans. Kein neuer Erfolgsnachweis / no new success evidence |
| Laufende Sandbox / running sandbox | Secure-Trader unverändert / unchanged; nur eigene Wegwerf-Prüfcontainer / only owned disposable test containers |

## Evidenz und Dokumentation / Evidence and documentation

DE: Der [Prüfbericht](../../docs/security/secure-development/004-container-hardening-followup/daybreak-remediation.md)
und seine JSON-Nachweise sind die gemeinsame Quelle für Ergebnisse,
Fehlerkorrekturen und Grenzen. Roh-SBOMs/Scannerberichte bleiben ignorierte
Buildartefakte unter `sboms/lp7-policy-20261224/`. Generierte Evidence ist
keine Programmlogik. Automatische Checks ersetzen weder Accessibility-
Review noch menschliche Sandbox-, Risiko-, Rechte- oder Providerfreigabe.

EN: The linked report and JSON evidence are authoritative for results,
corrected failures and limits. Raw inventories/reports remain ignored build
artifacts. Generated evidence is not program logic. Automated checks do not
replace accessibility review or human sandbox/risk/rights/provider approval.

## Gebündelter Restumfang / Consolidated remaining work

1. DE: Verbleibende Herstellerabhängigkeiten klären und den endgültigen Build belegen.
   EN: Resolve remaining vendor dependencies and establish final build evidence.
2. DE: US2 – T043/T044/T053: aktuelle PowerShell-/Interface-/Coverage-Nachweise
   einschließlich Nenner und offener Gates. EN: Refresh actual coverage and
   interface evidence with honest denominators and remaining gates.
3. DE: Plattformen – T059/T060/T061: aktualisierte native Abnahmen; fehlende
   Windows-/WSL2-Belege bleiben offen. Die Web-only-Architektur bleibt maßgeblich;
   kein erneuter SSH-/Editor-Attach. EN: Native platform acceptance remains
   separate; retain the approved web-only architecture.
4. DE: Menschliche Abnahme und Abschluss – Pilot/A11Y/Review und T069–T079
   anhand gültiger Ergebnisse, getrennt von diesem Lieferstand. T080 bleibt ein
   späteres Post-Merge-Gate. EN: Human acceptance and closeout require valid
   evidence; this delivery does not trigger the post-merge archive.

## Früheres Zwischenreview / Previous intermediate review · 14:02 MEZ

DE: Am 24.12.2026 um 14:02 MEZ wurde der beauftragte lokale Arbeitsblock mit
den vorhandenen Ergebnissen beendet. Kein Daybreak-Lauf wurde gestartet oder
als abgeschlossen angenommen. 44 eingefrorene Dateien und die gebundenen
SBOM-/Scannerartefakte wurden vor dieser Abschlussfortschreibung hashgleich
bestätigt. Keine neuen Scans, Tests, Containeraktionen oder Änderungen an der
Programmlogik bei diesem Abschluss. Die lokale Umsetzung ist abgeschlossen;
die volle Feature-/Betriebsfreigabe bleibt wegen der dokumentierten Befunde
und übrigen Gates gesperrt. Das ist keine menschliche Risikoannahme.

EN: Closed the authorized local work block on 24 December 2026 at 14:02 CET
using existing results. Started no Daybreak run and assumed no completion.
Confirmed all 44 frozen files and bound raw artifacts matched before this
documentation update. No new scan, test, container action or program change
during closeout. Local implementation is complete; full feature/runtime
acceptance remains blocked by documented findings and existing gates.
No human risk acceptance is granted.
