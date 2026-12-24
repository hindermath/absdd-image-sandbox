# Daybreak · lokale Korrekturen / Local remediation

## Deutsch

**Stand 24.12.2026 auf Mac C.** Lokale Änderungen auf Basis von
`e2454fd941e601a34ddd9536fa91716e7a7fcb10`. Keine produktive Aktivierung.
Der [Nachweis](daybreak-remediation-evidence.json) bindet Tests, Quellen,
ARM64-Prüfimage und den unveränderten geschützten Bestand.

### Policy-Korrektur und gebundene LP7-Lieferkettenprüfung

**24.12.2026, Mac C.** Alle automatischen Shell-Freigaben entfallen; harte
Verbote bleiben bestehen. Das V2-Suchwerkzeug grep ist gesperrt, weil seine
Suchfreigabe keine read-Dateiverbote übernimmt. Erlaubte direkte Dateilektüre
und freigabegesteuerte Bearbeitung, Builds und Tests bleiben verfügbar.
Das ist eine vertrauenswürdige Baseline, keine unveränderliche Betriebssystem-
Policy. Projekt-/Agenten-Overrides brauchen weiterhin Review.

Der separate gecachte ARM64-Kandidat `sha256:6f27f5b52468e9e409676a4e1733625b88048d8f0a23a06f858ca0ae8c97a238` enthält die
korrigierte Policy, den Auditexporter und den Codex-Wrapper. Kein voller
Release-Neubau mit Pull, keine Ersetzung des laufenden Dienstes. 22 Assertions
mit dem versionsgebundenen Originalscanner/-Evaluator von OpenCode 2.2.6
bestehen ohne Modell-/Provideraufruf. Geprüft wurde die im Kandidaten
enthaltene Policy als UID 1655 im read-only Container ohne Netzwerk/Ports.
Ihr SHA-256 stimmt mit der Quelle überein. 13 gezielte Hosttests bestehen.
Frühere Fixture-/Scanner-Adapterfehler sind im JSON-Nachweis offengelegt. Alle zehn Prüfhooks, Secret-Scan der gesamten geänderten/unversionierten Dateimenge, Compose-Konfiguration und Diff-Prüfung bestanden.

Syft 1.55.0 erzeugte eine exakt gebundene CycloneDX-1.7-SBOM mit 28.897
Komponenten. Grype 0.117.0, digest-gepinnt, nutzte eine gültige Datenbank
vom 24.12.2026; Archiv-SHA-256 `201570a2b35b41bea692b4e9aa0a059a1c0dc154f2cc0e4448985db0d04fe11f`. Ergebnis: 1.400 Matches,
davon 16 Critical und 341 High (vier bzw. 96 unterschiedliche Advisory-IDs).
339 High-Matches nennen Fixstände, zwei nicht. Alle Critical-/High-Matches
haben Paket, Version, Fundort, Fixstand und explizite offene Disposition im
[Register](lp7-candidate-vulnerabilities.json). Keine pauschale VEX-Freigabe.
GO-2026-6604 betrifft laut offizieller Go-Evidence Windows; die vier Linux-
Treffer sind als Plattformabweichung zur Prüfung vorgeschlagen. Andere
Critical-Treffer betreffen unter anderem Syft, direnv, shfmt, actionlint und
mitgelieferte Go-Quellen/Caches. Fehlende Go-Funktionssymbole begrenzen die
Erreichbarkeitsaussage. Das vom Scanner gemeldete EOL-Label wird nicht als
bestätigter Ubuntu-Supportstatus übernommen.

Die 16 NuGet-Komponenten der Host-Wartungsoberfläche sind separat erfasst
und gegen den offiziellen NuGet-Sicherheitsfeed mit der vorhandenen
NuGet.Versioning-Bibliothek geprüft: 0 Matches. Der zusätzliche Grype-
Lauf wurde nach langem DB-Abruf beendet und gilt nicht als bestanden.
Raw-SBOMs, Feeds und Scannerberichte liegen ignoriert
unter sboms/lp7-policy-20261224; ihre Hashes, DB-Metadaten und der exakte
Kandidat stehen im [Bindungsnachweis](lp7-candidate-security.json).
Mindestens 12.528 GiB VM-Reserve blieben erhalten; Vorgabe 8 GiB.
Geschützte Laufzeitmetadaten stimmen davor/danach. Eigene Prüfcontainer
wurden entfernt; keine persönlichen Mounts oder benannten Volumes.

**Abschluss des beauftragten Arbeitsblocks, 24.12.2026, 14:02 MEZ:** Der
Nutzer stellte klar, dass kein Daybreak-Scan läuft und der Abschluss ohne
weitere Scanfolge erfolgen soll. Es wurde kein weiterer Scan gestartet und
kein laufender Scan als abgebrochen dargestellt. Die frische Nachprüfung
dieser Policy-/Scanner-Änderungen wurde nicht durchgeführt; es gibt dafür
keinen neuen Daybreak-Erfolgsnachweis. Die vorhandenen Befunde und Rohdaten
bilden die Grundlage dieses verbindlichen Zwischenreviews. Alle 44 zuvor
eingefrorenen Dateien und die gebundenen Rohartefakte stimmten vor der
Abschlussfortschreibung überein. Keine weiteren Prüf- oder Reparaturschleifen
in diesem Arbeitsblock.

Die lokale Umsetzung ist abgeschlossen; der Kandidat bleibt wegen der
Critical-/High-Prüfungen gesperrt. Dies ist keine Risikoannahme und kein
vollständiger Feature-Abschluss. Coverage-, Plattform- und menschliche Gates
bleiben offen. Kein Commit, Push, Deployment oder Triagewechsel. Die
Secure-Trader-Sandbox wurde durch die Arbeiten nicht verändert. Beim
verbindlichen Zwischenreview angehalten.

### Ergebnis der CMake-/Brew-Nachprüfung und Zwischenreview

**24.12.2026, 12:05 MEZ:** Der lokale Standardscan
[5deec1ff](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/scans/local/733b076b-7726-4393-9d85-adf65deec1ff)
ist abgeschlossen, 11:54–12:01 MEZ, gerundet sieben Minuten.
Gespeicherte Übersicht und Detailansicht bestätigen **keine gemeldeten
Befunde**. Die beiden beauftragten CMake-/Brew-Befunde wurden nicht erneut
gemeldet. Ihre gespeicherten Triage-Status wurden nicht verändert.

Alle 32 eingefrorenen geänderten/unversionierten Dateien stimmen beim Start
und nach dem Abschluss überein. Hinzu kam ausschließlich das separat erzeugte
[Scan-Konversationsprotokoll](../../agent-session-log/2026-12-24-1202.md).
Es erklärt seine Erstellung nach Versiegelung und wurde unverändert erhalten.
Kein eingefrorener Eingang driftete; Bericht und Gate-Hashes wurden erst nach
dem bestätigten Abschluss fortgeschrieben. Serverseitige Snapshot-Dateihashes
sind nicht verfügbar; das ist ein lokaler Eingabenachweis.

Das zusätzliche Protokoll nennt zwölf Prüfflächen und zwei offene
Nachprüfungen, keine weiteren bestätigten Schwachstellen:

1. Breite OpenCode-Git-Freigaben anhand der tatsächlich eingesetzten
   Shell-/Dateipolicy von `@opencode/cli` 2.2.6 prüfen. Die passende
   Implementierung lag als Evidence nicht vor.
2. Vollständige Image-/Lockfile-Inventur und Versions-/Advisory-Abdeckung
   herstellen. Der leere Abhängigkeitsindex gibt vorhandene Dockerfile-Pins
   und NuGet-Lockdateien nicht frei.

Damit sind die beauftragten lokalen Korrekturen und die Nachprüfung erledigt.
Das verbindliche Zwischenreview ist erreicht; hier wird angehalten. Die zwei
Nachprüfungen, neue Coverage, native Plattform-/Laufzeitabnahme und menschliche
Sandbox-/Risikofreigaben bleiben offen. Kein unabhängiger Reviewer oder
vollständiger Abhängigkeitsscan wird aus diesem statischen Lauf abgeleitet.
Keine weiteren Änderungen, Commit, Push, Aktivierung oder Triagewechsel.
Die Secure-Trader-Sandbox blieb unverändert und wurde nicht angesprochen.

### CMake- und Brew-Korrekturen vor der nächsten Nachprüfung

**Stand 24.12.2026 auf Mac C.** Die beiden High-Befunde aus Lauf
`55fa3445-c9f8-41db-a055-d95fcb93b753` sind lokal bearbeitet. CMake-Cleanup
entfernt nur den erneut verifizierten generierten Baum. Es startet keine
Build-Rezepte, CMake-/Make-/Ninja-Prozesse oder Toolselektoren. Pfad-,
Identitäts-, Git-, Alters-, Dirty- und Busy-Prüfungen bleiben wirksam.
Der bestehende Wartungsmanual erklärt das geänderte Verhalten.

Alle Python-Helfer im Brew-Skript verwenden `/usr/bin/python3 -I`, auch
direkte Starts des vorhandenen Hardening-Helfers. Projektverzeichnis,
`PYTHON*` und User-Site können die Helferimporte nicht beeinflussen.
Die Registry-Beschreibung des angebotenen Python-CLI-Probes bleibt erhalten.

80 gezielte Tests bestanden, zwei Linux-only-Swift-Fälle wurden auf macOS
übersprungen. Die vorhandene 73er-Suite lieferte zunächst 70 Pass, einen
Fixture-Fehler und zwei Skips. Der alte Negativtest simulierte fehlende
Snapshots über ein PATH-Python; der neue Systeminterpreter umgeht dieses
absichtlich. Eine eigene temporäre Helper-Fixture injiziert jetzt den
fehlenden Snapshot. Der korrigierte Einzeltest besteht. Dazu bestehen fünf
neue Sicherheitsregressionen und vier Quellenbindungstests. Ein anfänglicher
fehlender Eintrag in der neuen Quellenliste wurde vor der letzten Prüfung
ergänzt. Diese anfänglichen Fehler werden nicht als bestandene Läufe gezählt.

Die Tests nutzen ausschließlich temporäre Git-/Buildbäume und einen
Brew-Double. Erreichbare harmlose Marker bestätigen die Prüfbedingungen.
Der Update-Test entfernt den geprüften Baum, erhält ein externes Symlinkziel
und führt keine Rezepte aus. Vorschau, Dirty/Busy, frische und zwischenzeitlich
geänderte Bäume bleiben erhalten. Die vollständigen Brew-Vorschaumodi liefern
gültige Ergebnisse trotz präpariertem CWD, Python-Umgebung und User-Site;
Installationsstatus, Providerprotokoll und Registry-Eingaben bleiben unverändert.

Die Quellenänderung bindet 13 geänderte Quellen und vier Testartefakte.
Historische Coverage bleibt unverändert; eine aktuelle Gesamtmessung steht
aus. Keine echte Paketwartung, Projektbereinigung oder Containeraktion.
Die Secure-Trader-Sandbox bleibt unberührt. Die lokale Standardnachprüfung
ist noch nicht gestartet. Nach ihrem Abschluss folgt das verbindliche
Zwischenreview; Commit, Push, Aktivierung und Triagewechsel sind nicht Teil
dieses Auftrags. Bis dahin werden auch Bericht, Sessionlog und Gate-Hashes
eingefroren. Alle zehn Prüfhooks, Compose-Konfiguration und Diff-Prüfung bestanden.

### Wartungskorrekturen nach dem zweiten Zwischenreview

**Stand 24.12.2026, 11:00 MEZ.** Die beiden Wartungsbefunde aus Scan
`cc525cb1-97f2-437c-807f-dd69398269dd` sind lokal bearbeitet.
`maintain-workspace-storage.sh` und `maintain-agentic-workspace.sh`
verwenden für alle Inline-/stdin-Python-Helfer den absoluten
Systeminterpreter mit `-I`. Das umfasst Erzeugung und Prüfung einer Run-ID,
Lease-Erzeugung, Ereignis-/Reportauswertung und TUI-Metadaten. Die fünf
UUID-Aufrufe und die stdin-Helfer behalten ihre Argumente. Die expliziten
Engine-Skriptstarts und der bestehende Stage-B-Resolver bleiben erhalten.

Alle drei Transporte in `maintenance_execution_context.py` setzen vor dem
Python-Start `podman exec --workdir /` und `/usr/bin/python3 -I -c`.
`/` ist im vorgesehenen Nicht-Root-Container die unveränderliche
Arbeitsbasis. Vertrag, Owner-Evidence, Runtime-Identität, Quellen-Hashes,
Timeouts und fehlender Host-Fallback bleiben erhalten. Die absichtlich
hashgebundene Worker-Einbindung in `PHASE_PROGRAM` bleibt bestehen.

76 Tests bestanden, acht wurden übersprungen: 67 aus den 75 vorhandenen
Wartungs-/Storage-/TUI-Tests sowie fünf neue Isolations- und vier
Quellenbindungstests. Sieben Integrationsfälle verlangen das hier nicht
vorhandene kanonische Level-0-Paket, ein weiterer dessen TUI-Schema.
Die übersprungenen Fälle sind kein Abnahmenachweis. Neue Tests benutzen
harmlos ausführbare Kontrollmodule, temporäre Home-/Projektverzeichnisse,
eine synthetische unveränderliche Worker-Quelle und einen Engine-Double.
Der Double übersetzt nur den synthetischen `/projects`-Mount und führt
die tatsächlichen drei Inline-Programme mit dem erzeugten Python-argv lokal
aus. Es gibt keinen Podman-Zugriff. Quellenprüfung, Probeantwort und
gebundener Worker-Aufruf bestehen; die Marker bleiben aus.

Der echte Storage-Wrapper wird zusätzlich mit einer Dummy-Engine in beiden
Vorschaumodi und mit/ohne explizite Run-ID geprüft. Ungültige IDs brechen
vor dem Engine-Start ab. Diese vier vollständigen Vorschau-Fälle prüfen
die CWD-Grenze. PYTHON-Umgebungs- und User-Site-Einflüsse werden separat
an den Inline-/stdin-Helfern geprüft, nicht als Gesamttest aller
Engine-Skriptstarts behauptet. Drei anfängliche Fehler im neuen Fixture
(macOS-Pfadalias, synthetische Mountübersetzung und Runtime-Bindung des
gemockten Phase-Preflights) wurden korrigiert; sie gelten nicht als Pass.

Alle zehn Prüfhooks, Compose-Konfiguration und `git diff --check` bestanden.
Keine Laufzeit, Images, Volumes oder persönlichen Agentendaten wurden
verändert oder gelesen. Die Secure-Trader-Sandbox blieb unberührt.
Native Linux-/Windows-Abnahme und neue Coverage bleiben offen. Die
Quellenänderung bindet zehn geänderte Dateien und drei Testartefakte;
historische Coverage-Kataloge bleiben unverändert.

Die neue lokale Standard-Nachprüfung
`55fa3445-c9f8-41db-a055-d95fcb93b753` ist abgeschlossen: 11:04–11:17 MEZ,
gerundet 13 Minuten. Während dieses Laufs wurden auch Berichte und
Gate-Hashes nicht fortgeschrieben. Alle 26 eingefrorenen geänderten oder
unversionierten Dateien waren beim Start und nach Abschluss hashgleich.
Die Dateiliste enthielt danach keine zusätzlichen Einträge. Das belegt
die lokalen Eingaben; serverseitige Snapshot-Dateihashes bleiben unverfügbar.

Die beiden beauftragten Wartungsbefunde wurden nicht erneut gemeldet.
Es erfolgte keine formale Schließung ihrer gespeicherten Befundstatus.
Der neue Lauf enthält zwei andere offene hohe Befunde:

| Befund | Bewertung und Voraussetzungen | Geplante Abhilfe |
| --- | --- | --- |
| [Storage cleanup runs untrusted CMake recipes with maintenance-user authority](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/findings/local/5e0c471e5a8b05918548c9ec2be56f221a31e94d5bf2b7ef2814942c3c067ebe?scan=55fa3445-c9f8-41db-a055-d95fcb93b753&occurrence=cea702a455f7567bdf216ff8c11f7455458ae500bbcea93177141389a11db30a) | Vollständigen Daybreak-Text gelesen und Ursache im Code bestätigt. `handle_cmake()` führt vor dem Entfernen `cmake --build --target clean` aus. Ein schreibbarer ignorierter Build-Baum kann ausführbare Generatorrezepte oder eine Buildtool-Auswahl enthalten. Relevant ist ein tatsächlich registriertes, konfiguriertes Projekt mit gültiger Quellenzuordnung, sauberem Git-Stand, erfüllter Alters-/Speicherdruckregel und ohne erkannten Build-Prozess. Erst Update führt den nativen Clean aus; Check-only und Vorschau überspringen ihn. Kein Live-Projektbestand wurde geprüft und kein Clean ausgeführt. | Native Projekt-Buildbefehle aus der Speicherbereinigung entfernen. Nur bereits verifizierte ignorierte/ungetrackte Bäume unter den bestehenden Pfad-, Identitäts-, Alters- und No-follow-Grenzen entfernen. Ein unverzichtbarer nativer Clean wäre eine separat autorisierte Codeausführung in einer passend begrenzten Sandbox. Synthetische Cache-/Rezept-/Buildtool-Marker dürfen bei Cleanup nie aufgerufen werden. |
| [Read-only maintenance checks execute Python modules from the project](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/findings/local/4546e1fd9b28a121c4475b69f3c6f1b9bbc83a443468e1a6cc8a15c9853e93c9?scan=55fa3445-c9f8-41db-a055-d95fcb93b753&occurrence=4cf84ca077346004701d6fdbc419d552233a29e720199a97d5cf4fe5c59fc133) | Daybreak-Befundliste mit Titel, High, Open und Quellstelle gelesen. Der weitere Volltextabruf scheiterte am UI-Timeout. Die eigene lesende Prüfung bestätigt die Ursache: `installed_requested_formulae()` in `maintain-agentic-brew-apps.sh` importiert `json` mit nicht isoliertem `python3 -c`. `compare_brew_registry()` ruft den Helfer auch im Vergleichsmodus auf. Erforderlich sind die üblichen Start-/Registry-/Brew-Voraussetzungen und Schreibzugriff auf das tatsächliche CWD; ein dortiges `json.py` kann vor der Auswertung mit Benutzerrechten laufen. Keine Brew-Aktion oder Reproduktion ausgeführt. | Alle Inline-/stdin-Python-Helfer dieses Brew-Skripts erfassen und mit geeignetem absolutem Interpreter sowie `-I` ausführen. Vergleich und Vorschau mit Brew-Double, synthetischen Registries und erreichbaren CWD-/PYTHONPATH-/User-Site-Markern prüfen, ohne Paketaktionen oder echte Providerdaten. |

Beide neuen Ursachen liegen in Ausführungspfaden, die diese beauftragte
Korrektur nicht verändert hat. **Verbindliches Zwischenreview erreicht:**
Die beiden Wartungskorrekturen und die lokale Regression sind abgeschlossen.
Weitere Gesamtfreigabe bleibt wegen der zwei neuen hohen Befunde blockiert.
Die neuen Abhilfen sind nur geplant. Keine weitere Umsetzung, kein Commit,
Push, Deployment oder Befundstatuswechsel. Secure-Trader bleibt unverändert.
Die folgenden Abschnitte halten die vorherigen Korrektur- und Scanstände fest.

### Audit-Korrektur nach dem Zwischenreview

**Stand 24.12.2026, 01:38 MEZ.** Die beauftragte Korrektur ist lokal
umgesetzt. Beide Bash-Helfer erzeugen ihre UUID mit
`/usr/bin/python3 -I -c`. Der absolute Systeminterpreter entspricht dem
bereits vorhandenen Audit-Retention-Helfer. Er ist auf Mac C vorhanden
und wird im Image als Betriebssystemwerkzeug installiert. Es wird kein
Interpreter aus einem Projektpfad gewählt. `-I` schließt Arbeitsverzeichnis,
User-Site und `PYTHON*`-Einflüsse aus, gemäß der
[Python-Dokumentation](https://docs.python.org/3/using/cmdline.html#cmdoption-I).
Diese Wahl ersetzt den zuvor vorgeschlagenen `/opt/cpython`-Pfad und
funktioniert auch im Bash-Hostwrapper auf macOS.

Sechs neue Regressionstests bestanden. Ohne Isolation lösten die harmlosen
Kontrollmodule ihre Marker aus. Mit Korrektur blieben die Marker bei
Default-Export, ungültigem `PYTHONHOME`, normalem Entry-Point-Ende,
TERM-Signal und Bash-Stop aus. Gültige UUIDs und der Metadatenexport
wurden geprüft. Die 19 bestehenden Audit-Tests bestanden weiterhin,
einschließlich Stoppsperre bei Exportfehler. Vier Quellenbindungstests
bestanden nach Aktualisierung der geänderten Hashes. Ein Fehler im
temporären Bindungsgenerator verursachte zunächst fehlgeschlagene
Bindungstests; diese gelten nicht als bestanden und wurden korrigiert.
Alle zehn Repository-Hooks und die statische Compose-Prüfung bestanden.

Alle Daten, Modulmarker, CLIs und Engines waren synthetische Fixtures.
Für Exporttests wurde nur der Werkzeug-Suchpfad in einer Skriptkopie
auf Dummy-CLIs umgebogen; der UUID-Aufruf blieb unverändert. Im
Entry-Point-Fixture wurde zusätzlich der absolute Exporterpfad auf diese
Kopie gelegt. Es gab keinen echten Podman-Stopp, keinen Runtime-Build,
keine persönlichen Agentendaten und keinen Zugriff auf Secure-Trader.
Dies ist eine Mac-C-Regression, keine neue Linux-/Windows-Plattformabnahme.

Die Quellenänderung bindet jetzt sieben geänderte Dateien, den bisherigen
procfs-Fixture und den neuen Audit-Test. Historische Coverage bleibt
unverändert und aktuell `PendingRemeasurement`. Die nachfolgende
Daybreak-Nachprüfung `cc525cb1-97f2-437c-807f-dd69398269dd` wurde um
01:43 MEZ lokal im Standardmodus gestartet. Quellen und beide Fixtures
stimmten beim Start mit der Quellenänderung überein. Das belegt die lokalen
Eingaben, jedoch keine serverseitigen Datei-Hashes.
Quellcode wurde während der Nachprüfung nicht weiter geändert. Kein Commit,
Push oder Befundstatuswechsel. Das Ergebnis und das neue Zwischenreview
folgen hier; die älteren Abschnitte darunter bewahren den Vorgängerstand.

### Ergebnis der Nachprüfung und verbindliches Zwischenreview

**Abgeschlossen:** Der gespeicherte lokale Standardscan
`cc525cb1-97f2-437c-807f-dd69398269dd` zeigt 01:43–01:51 MEZ und eine
gerundete Dauer von neun Minuten. Die zuvor weiterlaufende Anzeige war
veraltet. Es wurde kein Ersatzlauf gestartet. Der Bericht zitiert die
korrigierte Audit-Zeile mit absolutem Interpreter und `-I` ausdrücklich
als vorhandene Schutzmaßnahme. Der Audit-Befund wurde nicht erneut gemeldet.
Die sieben aktuellen Quellen und beide Fixtures stimmten auch nach dem
Scan mit den Start-Hashes überein. Serverseitige Datei-Hashes sind weiterhin
nicht verfügbar; das zitierte Codefragment belegt aber, dass die
Audit-Korrektur in der Analyse enthalten war.

Das zusätzliche [Protokoll der Scan-Unterhaltung](../../agent-session-log/2026-12-24-0152.md)
meldet eine Arbeitskopie-Driftwarnung, fünf offene Prüfaufgaben und einen
Abhängigkeitsindex ohne erfasste Versionen. Während des Laufs wurden hier
Berichte, Sitzungsnachweise und deren Gate-Hashes fortgeschrieben. Die
gebundenen Programm- und Testquellen blieben hashgleich. Der Scan bleibt
an seinen ursprünglichen Snapshot gebunden; daraus folgt keine Freigabe
aller aktuellen Arbeitskopiedateien oder installierten Abhängigkeiten.
Die offene Evidence betrifft laut diesem zusätzlichen Protokoll Agenten-State,
Git-Metadaten/-Konfiguration, Home-Runtime und Abhängigkeiten. Das Protokoll
wurde separat erstellt und hier unverändert erhalten.

Der Lauf enthält zwei andere offene Befunde. Ihre betroffenen Dateien
wurden im Rahmen dieser Audit-Korrektur nicht verändert. Beide Ursachen
wurden ausschließlich lesend nachvollzogen; es gab keine Reproduktion
mit echten Hostdaten oder einer laufenden Sandbox.

| Schwere | Befund und tatsächliche Grenze | Geplante Abhilfe |
| --- | --- | --- |
| Hoch | [Maintenance inventory executes Python modules from the caller's checkout](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/findings/local/e8dadade01d66238676a092bcb1c4ae289aa9d9517651d2cbb3d8479ffa3d132?scan=cc525cb1-97f2-437c-807f-dd69398269dd&occurrence=6dd342d7ecc568c46e0bcaf4762916f38f69e44901e97b6d9485ffd19dfdea3d). Der Bash-Storage-Wrapper importiert `uuid` bei Erzeugung und Prüfung ohne Isolation, auch bei `--check-only`, `--dry-run` und vorgegebener Run-ID. Ein kontrolliertes Arbeitsverzeichnis kann damit Host-Benutzercode ausführen. Erforderlich sind die üblichen Home-/Registry-/Policy-Voraussetzungen. Der Orchestrator wiederholt das Muster nach weiteren Manifest- und Lock-Prüfungen sowie bei Lease-Erzeugung. | Alle Inline- und stdin-Python-Helfer dieser beiden Bash-Wartungspfade erfassen; geeigneten vertrauenswürdigen absoluten Interpreter und `-I` einsetzen. Bestehende Versionsanforderungen beachten. Generation, Validierung, Lease und Vorschau mit harmlosen Modul-/Umgebungsmarkern und synthetischen Registries prüfen. Keine echten Wartungsläufe. |
| Mittel | [Container maintenance preflight executes modules from the writable workspace](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/findings/local/94fd87d482c25dbbce0f4ada656dff9c18b42ad1943027b6255acf5afe43fd89?scan=cc525cb1-97f2-437c-807f-dd69398269dd&occurrence=4e91bd526cb94d904d70560ddb9a155768d74de95a938b0acd82d0b7a7579904). Drei `podman exec`-Transporte starten Python ohne Isolation im tatsächlichen Container-Arbeitsverzeichnis. Ein dort platzierbares `json.py` kann vor den vorgesehenen Quellenprüfungen als Containerbenutzer laufen. Es braucht einen gültigen Vertrag, passende Owner-Evidence, einen passenden laufenden Container und ein lesbares Quellenpaket. Dessen tatsächliche Bereitstellung wurde nicht behauptet oder geprüft. Eine Datei nur in einem untergeordneten Projekt genügt nicht automatisch. | Für Preflight, Phase und Request absoluten vertrauenswürdigen Interpreter mit `-I` und unveränderliches Arbeitsverzeichnis vorgeben. Die absichtlich hashgebundene Worker-Quelleneinbindung erhalten. Argumente mit Engine-Doubles und Modulmarker ausschließlich in isolierten Fixtures prüfen. |

**Reviewentscheidung:** Die beauftragte Audit-Korrektur und ihre lokale
Regression sind abgeschlossen; Daybreak erkennt die Korrektur. Eine
weitere Gesamtfreigabe bleibt wegen der zwei offenen Wartungsbefunde
blockiert. Die beiden neuen Abhilfen sind geplant, nicht umgesetzt.
Historische Coverage bleibt `PendingRemeasurement`; es gibt keine neue
Plattform- oder Betriebsfreigabe. Beim verbindlichen Zwischenreview
angehalten. Secure-Trader blieb unverändert. Kein Commit, Push, Deployment
oder Befundstatuswechsel.

### Git-Inventarisierung

Der gemeinsame Helfer in `scripts/lib/workspace_storage_maintenance.py`
schaltet Git-Hooks, Dateisystemmonitor, automatische Wartung, Anmeldehilfen
und unbeabsichtigtes Nachladen ab. Er übernimmt nur erforderliche
Betriebsvariablen. Git-Steuerungsvariablen und persönliche Secret-Variablen
werden nicht vererbt. Die Aufrufe ändern keine optionale Indexstatistik.

Vor der Inhaltsprüfung werden die wirksamen Namen konfigurierter
clean/process/smudge-Filter einschließlich Worktree-Konfiguration gelesen.
Konfigurierte Filter oder Untermodule führen zum Abbruch und Erhalt des
Repositorys. Das betrifft auch Check-only und Vorschau. Die globale
Ignore-Datei wird für diese Inventarisierung nicht übernommen. Ein nur
darüber ausgeschlossener Ordner wird deshalb nicht zur Löschung freigegeben.
Ein Git ohne Unterstützung für die erforderlichen Optionen bricht ab.
Der Testhost verwendet Git 2.54.0. Windows wurde hier nicht nativ geprüft.

### Codex-Prozessgrenze

Der Bubblewrap-Wrapper erhält die neue procfs-Einbindung. Er bindet das
äußere procfs nicht mehr ersatzweise ein. Ein fehlgeschlagener Aufruf
reicht seinen Fehler weiter. Linux-Rechte, Container-Capabilities und
Netzwerkgrenzen wurden dafür nicht erweitert.

Der erste direkte Bubblewrap-Probeaufruf ohne eigenen User-Namensraum
scheiterte sicher. Der tatsächliche Aufruf von Codex 0.164.0 lautet hier
`codex sandbox -- <Befehl>`. Er bestand im Default- und Read-only-Prüflauf.
Der versionierte synthetische Fixture prüft zuerst, dass der eigene äußere
Testprozess seinen Testwert tatsächlich besitzt. Der innere Prozess muss
danach einen anderen PID-Namensraum haben und den Testwert nicht sehen.
Beide Bedingungen waren erfüllt. Es gab keinen Modellaufruf.

### Grenzen der Nachweise

59 gezielte Tests bestanden. Ein unabhängiger Quellenreview bestätigte
die Filterprüfung einschließlich Worktree-Konfiguration, den Prozess-Fixture
und die strenge historische Quellenbindung.

Der ARM64-Kandidat ist ein kleines Offline-Derivat des vorhandenen LP7-Images
mit korrigiertem Wrapper. Das ist kein vollständiger Release-Build und
keine erneute Compose-Abnahme. Die Container hatten keine persönlichen
Mounts, benannten Volumes oder veröffentlichten Ports. Die konfigurierte
Netzwerkverbindung war `none`. Die Speicherüberwachung lief im Abstand
von 0,25 Sekunden mit 10 GiB Schutzschwelle. Das Minimum über alle
erfassten Prüfläufe betrug 16,815 GiB. Geschützte Container-, Image- und
Volume-Metadaten stimmten vor und nach jedem Prüflauf überein.

Zwei frühe Testaufrufe mussten hinsichtlich CLI-Syntax und Testfreigabe
korrigiert werden. Diese Fehlversuche gelten nicht als bestandene Tests.
Im Read-only-Lauf blieb eine Warnung zur Erzeugung von Codex-PATH-Aliasen
sichtbar. Der eigentliche Isolationstest endete erfolgreich.

Die [Quellenänderung](daybreak-source-amendment.json) bindet genau fünf
geänderte Dateien an ihre Vorgänger in e2454fd und den neuen Runtime-Fixture.
Die bisherigen Coverage- und Schnittstellenkataloge sind bytegleich erhalten.
Ihre Quoten gelten nicht für den geänderten Code. Der aktuelle Messstatus
ist `PendingRemeasurement`. Ein bestandener Bindungstest ersetzt weder
85 Prozent Zweigabdeckung noch 80 Prozent Schnittstellenabdeckung.

### Daybreak und Zwischenreview um 01:29 MEZ

Die Nachprüfung `73f2edac-26b0-4cf1-8190-a6bbc43e8d3d` wurde lokal als
Standardscan am 24.12.2026 von 00:54 bis 01:28 MEZ abgeschlossen, Dauer
34 Minuten. Der gespeicherte Lauf enthält genau einen offenen hohen Befund:
[Shutdown audit imports project-controlled Python code](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/findings/local/38eb472ef71c28c664b0084163c45847de35ed844c5f823579eeca01bc3d75b6?scan=73f2edac-26b0-4cf1-8190-a6bbc43e8d3d&occurrence=a2965fe5e32aca3ff06d5800e3ab828defbf3ef187399073b50396488f81db15).
Die beiden ursprünglichen Befunde wurden nicht erneut gemeldet. Das ist
keine formale Schließung und kein vollständiger Nachweis für die letzten
Ergänzungen.

Der Lauf begann vor den letzten Filter- und Worktree-Ergänzungen. Die fünf
aktuellen Quelldateien und der Runtime-Fixture stimmen mit den Hashes der
Quellenänderung überein. Die gespeicherte Ansicht nennt Git-Basis `e2454fd`,
stellt jedoch keine Datei-Hashes des Scanstands bereit. Die Abdeckung der
späteren Ergänzungen durch diesen Scan bleibt deshalb unbestätigt. Gezielte
Tests und unabhängiger Quellenreview bleiben getrennte Nachweise.

### Neuer Audit-Befund und konkrete Abhilfe

Lesende Prüfung bestätigt die Ursache im aktuellen Quellstand:
`scripts/audit-export.sh:16` und `scripts/compose-down-with-audit.sh:63`
erzeugen eine UUID durch `python3 -c` ohne isolierten Python-Modus.
Python kann dabei `uuid.py` aus dem aktuellen Arbeitsverzeichnis importieren.
Compose setzt `/rider-projects` als beschreibbares Arbeitsverzeichnis.
Der Entry-Point ruft den Exporter beim regulären Stoppen ohne eigene
`AUDIT_RUN_ID` auf. Die UUID-Erzeugung läuft vor der Prüfung des Ergebnisses.
Der Bash-Hostwrapper verwendet denselben unsicheren Import. Der
PowerShell-Wrapper erzeugt seine UUID ohne diesen Python-Aufruf, der
containerseitige Shutdown-Hook bleibt davon unabhängig betroffen.

Voraussetzung ist eine präparierte Moduldatei im Arbeitsverzeichnis.
Bei Ausführung erhält sie die Rechte und Umgebung des jeweiligen Helfers,
im Container also `adedev`, im Hostwrapper die Rechte des aufrufenden
Hostbenutzers. Das hohe Risiko ist nachvollziehbar. Der Befund belegt keinen
bereits erfolgten Angriff und keinen Container-Ausbruch. Die vier genannten
Dateien sind bytegleich mit ihrer Git-Basis. Die bisherigen Git- und
procfs-Korrekturen behandeln andere Ausführungspfade.

Empfohlene eng begrenzte Folgearbeit:

1. Im Exporter den imagegebundenen, root-eigenen Interpreter
   `/opt/cpython/bin/python3` mit `-I` zur UUID-Erzeugung verwenden.
   Im Bash-Hostwrapper einen vertrauenswürdig bestimmten absoluten
   Interpreterpfad mit `-I` verwenden und ohne geeigneten Interpreter
   abbrechen. Keine Linux-Pfade auf dem macOS-Host voraussetzen.
2. Bestehende Audit-Tests um einen harmlosen `uuid.py`-Marker im Test-CWD
   und um synthetische `PYTHONPATH`-/User-Site-Einflüsse ergänzen.
   Export ohne vorgegebene UUID, Bash-Stop und automatischen Shutdown
   abdecken. Nur isolierte Fixtures und Engine-Doubles verwenden.
3. Gültige UUID, ausbleibende Markerausführung, Metadatenexport und
   weiterhin blockierten Stop bei Exportfehler prüfen. Den Audit-Export
   weder deaktivieren noch umgehen. Anschließend die Nachprüfung an den
   finalen Quellenstand binden und Coverage neu messen.

**Verbindliches Zwischenreview:** Etappe D ist mit abgeschlossenem Scan
und Ergebnisbewertung beendet. Weitere Abnahme bleibt wegen des offenen
hohen Audit-Befunds blockiert. Die neue Abhilfe ist nur geplant. Es gab
keinen weiteren Build, Attach, Sandbox-Zugriff, Commit, Push oder
Befundstatuswechsel. Die Secure-Trader-Sandbox blieb unverändert.
T059–T061, abschließende Coverage und menschliche Freigaben bleiben offen.

## English

### Policy correction and bound LP7 supply-chain assessment

**24 December 2026, Mac C.** Removed automatic shell grants and retained
hard denies. V2 grep is denied because its search permission does not enforce
read path denies. Allowed direct reads and approval-controlled edit/build/test
remain available. This is a trusted baseline, not immutable OS enforcement;
agent/project overrides still require review.

Separate cached ARM64 candidate `sha256:6f27f5b52468e9e409676a4e1733625b88048d8f0a23a06f858ca0ae8c97a238` includes the corrected
policy, audit exporter and Codex wrapper. Not a full pull/release rebuild or
replacement of the running service. 22 assertions using the pinned original
OpenCode 2.2.6 scanner/evaluator pass without model/provider calls, against
the actual candidate policy as UID 1655 in a read-only, network-free container
with no ports. Its hash matches the source. 13 targeted host tests pass.
Initial fixture/scanner adapter failures are disclosed in the JSON record. All ten hooks, secret scan of changed/untracked paths, Compose configuration and diff check passed.

Syft 1.55.0 produced an exactly bound CycloneDX 1.7 inventory of 28,897
components. Digest-pinned Grype 0.117.0 used a valid 24 December database;
archive checksum `201570a2b35b41bea692b4e9aa0a059a1c0dc154f2cc0e4448985db0d04fe11f`. 1,400 matches include 16 Critical and
341 High (four and 96 distinct advisory IDs). 339 High matches list fixes;
two do not. Every Critical/High match has a package, version, location, fix
and explicit open disposition in the linked register. No blanket VEX clearance.
Official Go evidence limits GO-2026-6604 to Windows; four Linux matches are
proposed platform exclusions for review. Other Critical matches include
Syft, direnv, shfmt, actionlint and shipped Go source/caches. Missing Go
function symbols limit reachability claims. The scanner's EOL label is not
treated as a verified Ubuntu support assessment.

The host TUI's 16 NuGet components were separately checked against official
NuGet base/update feeds using the existing NuGet.Versioning evaluator:
0 matches. The supplemental Grype run was stopped during prolonged DB
retrieval and is not counted as passed. Ignored raw files are under sboms/lp7-policy-20261224;
the binding record links hashes, database metadata and exact candidate.
Minimum VM reserve 12.528 GiB, required 8 GiB. Protected runtime metadata
matched before/after; owned containers removed, no personal mounts/named volumes.

**Authorized work-block closeout, 24 December 2026, 14:02 CET:** The user
clarified that no Daybreak scan is running and requested closeout without
a sequence of further scans. Started no further scan and claimed no scan
cancellation. The fresh policy/scanner recheck was not performed; there is
no new Daybreak success evidence for these changes. This mandatory review
uses the existing findings and bound artifacts. All 44 frozen files and
the bound raw artifacts matched before closeout documentation was updated.
No additional verification or repair loop in this work block.

Local implementation is complete; candidate acceptance remains blocked
pending Critical/High disposition. This grants no risk acceptance or full
feature completion. Coverage, platform and human gates remain open. No
commit, push, deployment or triage change; Secure-Trader unchanged by this
work. Stopped at the mandatory intermediate review.

### CMake/Brew recheck outcome and mandatory review

**24 December 2026, 12:05 CET:** Local Standard scan
[5deec1ff](https://chatgpt.com/mcp-app/connector_openai_defense_factory/open_defense_factory#/scans/local/733b076b-7726-4393-9d85-adf65deec1ff)
completed at 12:01 after starting at 11:54 CET, rounded seven minutes.
Saved overview and exact detail confirm **no findings reported**. Neither
requested CMake/Brew finding was reported again. Stored triage states were
not changed.

All 32 frozen changed/untracked files matched at launch and after completion.
The only additional path was the separately generated
[scan-conversation log](../../agent-session-log/2026-12-24-1202.md), which
reports creation after sealing and is preserved unchanged. No frozen input
drifted. Reports and gate hashes were updated only after saved completion.
Server-side per-file snapshot hashes are unavailable; this attests local inputs.

The supplementary log lists twelve review surfaces and two open follow-ups,
without further confirmed vulnerabilities:

1. Validate broad OpenCode Git allowances against the actual shell/file
   enforcement in matching `@opencode/cli` 2.2.6 implementation evidence,
   which was not provided.
2. Establish a complete image/lockfile inventory and version/advisory coverage.
   An empty dependency index does not clear Dockerfile pins or NuGet locks.

The requested local corrections and recheck are complete. Stopped at the
mandatory review. These two follow-ups, fresh coverage, native platform/runtime
acceptance and human sandbox/risk approvals remain open. This static scan does
not prove independent review or complete dependency coverage. No additional
implementation, commit, push, activation or triage change. Secure-Trader was
unchanged and not accessed.

### CMake and Brew corrections before the next recheck

**As of 24 December 2026 on Mac C.** Locally addressed both High findings
from scan `55fa3445-c9f8-41db-a055-d95fcb93b753`. CMake cleanup removes only
the reverified generated tree, without executing generated recipes or
CMake/Make/Ninja/tool selectors. Existing path, identity, Git, age, dirty
and busy guards remain. The established maintenance manual explains this.

All Brew Python helpers now use `/usr/bin/python3 -I`, including explicit
hardening-helper launches. Caller directory, Python environment and user
site cannot influence their imports. The registry-advertised Python CLI
probe description remains unchanged.

80 targeted tests passed; two Linux-only Swift cases skipped on macOS.
The existing 73-test suite initially had 70 passes, one fixture failure and
two skips. Its PATH-based missing-snapshot injection is intentionally
bypassed by the system interpreter. An owned temporary helper now injects
the missing output; the corrected individual test passes. Five new security
regressions and four source-binding tests also pass. An initially missing
entry in the amended source list was added before the final binding check.
Initial failures are not counted as successful executions.

Tests use owned temporary Git/build trees and a Brew double. Reachable
harmless markers prove the controls. Update removes the verified tree,
preserves an external symlink target and executes no build recipe. Preview,
dirty/busy, fresh and concurrently changed trees remain. Complete Brew
preview modes produce valid results despite poisoned cwd, Python environment
and user site. Install state, provider log and registries stay unchanged.

The amendment binds 13 changed sources and four test artifacts. Historical
coverage remains unchanged; fresh full coverage is pending. No actual package
maintenance, project cleanup or container action; Secure-Trader untouched.
The local Standard recheck has not started. Its completion precedes the
mandatory review. No commit, push, activation or triage change is authorized
here. Reports, session log and gate hashes will also remain frozen during
the scan. All ten hooks, Compose configuration and diff check passed.


**Mac C, 24 December 2026.** Local changes based on the full revision above.
No production activation. The linked evidence binds tests, source inputs,
ARM64 image and protected inventory.

As of 24 December 2026, 11:00 CET, the two maintenance findings from scan
cc525cb1-97f2-437c-807f-dd69398269dd have local corrections. Both Bash
wrappers use absolute system Python with -I for every inline/stdin helper,
including UUID generation/validation, leases, event/report and TUI metadata.
Arguments are preserved. Explicit engine-script launches and the Stage-B
resolver remain as before. All three container transports set workdir /
and absolute /usr/bin/python3 -I before imports. Contract/owner evidence,
runtime identity, source bindings, timeouts and no-host-fallback behavior
remain; the explicitly hash-bound PHASE_PROGRAM worker insertion is retained.

76 tests passed and eight were skipped: 67 of 75 existing maintenance,
storage and TUI tests plus five new isolation and four binding tests.
Seven skipped integrations need the absent canonical Level-0 package;
another requires its TUI schema. Skips are not acceptance evidence.
Fixtures use reachable harmless markers, temporary home/project paths,
synthetic immutable worker source and an engine double. That double maps
only the synthetic /projects mount and runs the actual three transport
programs locally with the generated Python argv. No real Podman is called.
Preflight, probe and bound worker execution pass without marker execution.

The real storage wrapper also runs against a dummy engine in both preview
modes, with generated/explicit IDs; invalid IDs stop before engine dispatch.
These complete preview cases cover cwd. Python environment/user-site
influences are tested separately on inline/stdin helpers, not claimed for
all engine-script launches. Three initial fixture issues involving macOS
path aliases, the synthetic mount and mocked runtime binding were corrected
and are not counted as passes. All ten hooks, Compose config and diff check
passed. No runtime, image, volume or personal agent data was accessed or
changed; Secure-Trader untouched. Native Linux/Windows acceptance and fresh
coverage remain open. The amendment binds ten changed files and three test
artifacts while historical coverage catalogs remain unchanged.

The local Standard recheck 55fa3445-c9f8-41db-a055-d95fcb93b753 completed
at 11:17 CET, after a rounded 13 minutes from 11:04. Reports and gate hashes
also stayed unchanged during scanning. All 26 frozen modified/untracked
files matched at launch and completion, with no added paths. This attests
local inputs, not server-side per-file snapshot hashes.

The two requested maintenance findings were not reported again; no stored
finding status was changed. Two other open High findings remain:

1. The linked CMake finding was read in full and traced in current code.
   Update cleanup interprets unauthenticated generated recipes through
   cmake build/clean before verified removal. A configured registered
   project, clean tracked state, valid source mapping, age/pressure eligibility
   and no detected build are prerequisites. Preview/check-only skips this
   execution. No live project or native clean was inspected/executed.
   Plan to remove native build execution from storage reclaiming and retain
   the existing containment, identity, freshness and no-follow deletion
   guards. Any indispensable native clean needs separately authorized,
   appropriately bounded sandbox execution. Synthetic recipes/tool markers
   must never be invoked by cleanup.
2. The linked read-only maintenance finding was read in the result list
   with severity, status and source location. Its full detail could not be
   retrieved due to another UI timeout. Independent read-only source tracing
   confirms the non-isolated json import in installed_requested_formulae()
   and its call through compare_brew_registry(), including comparison mode.
   It needs normal startup/registry/Brew prerequisites and control of the
   actual cwd. Plan to isolate all inline/stdin helpers in that Brew script
   with appropriate absolute Python and -I, tested through Brew doubles,
   synthetic registries and reachable cwd/environment/user-site markers.
   No package action or live-provider reproduction was performed.

Both new causes affect paths unchanged by these fixes. **Mandatory review
reached:** the requested maintenance corrections and local regression are
complete. Overall acceptance stays blocked by the two new High findings.
Their fixes are planned only. No further implementation, commit, push,
deployment or triage change; Secure-Trader unchanged. Following sections
retain earlier remediation and scan history.

The audit correction authorized after the 01:29 CET review is now implemented
locally, as of 01:38 CET. Both Bash helpers generate UUIDs through absolute
system Python /usr/bin/python3 with -I, matching the existing audit-retention
helper. System Python is present on Mac C and installed in the image. This
choice replaces the proposed /opt/cpython path and also supports the macOS
Bash host wrapper. Isolated mode excludes cwd, user-site and PYTHON*
configuration, as documented by Python above.

Six new regression tests passed, with reachable harmless positive controls.
Corrected default export, invalid PYTHONHOME, normal entrypoint exit, TERM
shutdown and Bash stop produced valid UUIDs and metadata without executing
the markers. All 19 existing audit tests passed, including fail-closed stop
behavior. Four binding tests passed after refreshing the source amendment.
A temporary generator error initially caused binding failures, which are
not counted as passes. All ten repository hooks and static Compose config
passed. Tests used synthetic state, dummy CLIs and engine doubles. Exporter
copies changed only helper discovery; the UUID invocation was unchanged.
Entrypoint fixtures additionally relocated the exporter path. No real
Podman stop, runtime build, personal agent-state access or Secure-Trader
access occurred. This is Mac C evidence, not renewed Linux/Windows acceptance.

The amendment now binds seven changed files, the procfs fixture and the new
audit test. Historical coverage remains unchanged and PendingRemeasurement.
The next local Standard scan cc525cb1-97f2-437c-807f-dd69398269dd started
at 01:43 CET. All sources and both fixtures matched the amendment at launch.
This attests local inputs, not per-file server snapshot hashes. Source code
remained unchanged during the scan. No commit, push or finding-status change.
The outcome and mandatory review follow; later sections retain the prior result.

The saved Standard scan completed at 01:51 CET after a rounded nine minutes.
The previous running display was stale; no replacement scan was launched.
The report explicitly quotes the corrected audit code as an existing
protection, and does not report that finding again. All seven source hashes
and both fixtures also matched after completion. Per-file server snapshot
hashes remain unavailable, but the quoted code demonstrates that the audit
correction was analyzed.

The separate linked scan-conversation log records a working-tree drift
warning, five open review tasks and a dependency index without recorded
versions. Reports, session evidence and their gate hashes were updated
during the run; bound program/test sources remained hash-identical.
The scan remains tied to its original snapshot and does not clear every
current working-tree file or installed dependency. The separate log lists
outstanding agent-state, Git metadata/configuration, Home Runtime and
dependency evidence. That independently created log was preserved unchanged.

Two other findings remain open, both in files unchanged by this audit fix:

1. High: the linked Bash maintenance inventory finding covers unisolated
   UUID generation and validation, including preview and explicit run IDs.
   A controlled caller cwd can cause host-user execution once normal
   Home/registry/policy prerequisites pass. Orchestration adds manifest and
   lock prerequisites and repeats the issue for lease creation. Plan to
   inventory inline/stdin Python across both Bash maintenance paths, select
   a trusted absolute interpreter meeting their version requirements and
   use -I. Test generation, validation, leases and previews with harmless
   module/environment markers and synthetic registries, without real maintenance.
2. Medium: the linked container preflight finding covers three Python
   transports before source validation. Writing json.py in the actual cwd
   can execute as the container user. Valid contract/owner evidence, matching
   runtime and a readable source package are prerequisites; deployed package
   existence was not asserted or inspected. A nested target checkout alone
   is insufficient. Plan absolute trusted Python, -I and immutable cwd for
   preflight, phase and request, retaining explicit hash-bound worker-source
   insertion. Verify argv and markers with engine doubles and isolated fixtures.

Both causes were checked read-only; no real-data or running-sandbox
reproduction occurred. **Mandatory review:** the requested audit correction
and its local regressions are complete and recognized by Daybreak. Further
overall acceptance is blocked by these two maintenance findings. Their
fixes are planned only. Fresh coverage, platform and operational approval
remain open. Stopped at the review. Secure-Trader unchanged; no commit,
push, deployment or triage change.

The shared Git helper disables hooks, filesystem monitoring, automatic
maintenance, credential helpers and lazy fetching. Only required operating
variables reach Git. Routing variables and personal secret variables are
excluded. Optional index updates are disabled. The helper reads effective
filter names, including worktree configuration, before worktree inspection.
Configured clean/process/smudge filters and submodules stop inventory and
preserve the checkout in all modes. Personal global ignore rules are
excluded, so directories ignored only by those rules are retained.
Unsupported Git options fail closed. Native Windows acceptance is open.

The Bubblewrap wrapper preserves fresh procfs mounting and propagates errors.
It no longer substitutes the outer procfs. No privilege or network expansion
was needed. A direct Bubblewrap probe without a user namespace failed closed.
The actual Codex 0.164.0 command passed on both default and read-only profiles.
Its versioned fixture verifies a positive outer-process control, distinct
inner PID namespace and absent outer test value. It makes no model call.

59 targeted tests passed. A separate reviewer confirmed the effective filter
check, process fixture and historical source binding. The offline ARM64
derivative is a bounded test image, not a full release build or Compose
acceptance. Test containers used no personal mounts, named volumes or
published ports and used network none. Monitoring sampled every 0.25 seconds
with a 10 GiB guard and a minimum free space of 16.815 GiB. Protected
container, image and volume metadata matched before and after each run.
Two initial harness errors were corrected and are not counted as passes.
A read-only PATH-alias warning remained visible while isolation passed.

The source amendment binds exactly five changed files and the new runtime
fixture. Historical coverage catalogs remain byte-identical. Their old
percentages do not establish coverage for the changed code. The current
measurement status is PendingRemeasurement. Passing the binding contract
does not establish the branch or interface coverage targets.

The saved local Standard scan completed on 24 December 2026, 00:54–01:28 CET,
after 34 minutes. It reports exactly one open High finding, linked above.
The original Git-hook and procfs findings were not reported again. This
does not close their records or prove coverage of the final additions.
All five current source hashes and the runtime fixture match the amendment.
The saved UI shows base revision e2454fd but no snapshot file hashes.
Because the scan started before the final filter/worktree additions, its
coverage of those additions remains unverified. Local tests and independent
source review are separate evidence.

Read-only inspection confirms the new finding in the current audit scripts.
Both UUID-generation calls use Python -c without isolated mode, allowing a
project-controlled uuid.py in the current directory to shadow the standard
library. Compose sets the writable project directory as cwd. The automatic
shutdown hook invokes the exporter without supplying AUDIT_RUN_ID. The
Bash host stop wrapper has the same import issue. PowerShell generates its
UUID separately, but this does not protect the automatic container hook.
The supplied module would run with container-user or invoking host-user
authority. High severity is justified. This is no evidence of an actual
attack or container escape. All four related files are unchanged from the
base revision; the earlier Git and procfs corrections address other paths.

The proposed bounded follow-up uses the trusted image interpreter with -I
for exporter UUID generation and a trusted absolute host interpreter with
-I for Bash, failing closed when unavailable. Add harmless shadow-module,
PYTHONPATH and user-site fixtures to existing audit tests. Exercise default
UUID generation, Bash stop and automatic shutdown with isolated fixtures
and engine doubles. Require a valid UUID, no marker execution, successful
metadata export and retained stop blocking on export failure. Preserve the
audit requirement, then bind a new scan to final inputs and remeasure coverage.

**Mandatory intermediate review:** Stage D is complete with a completed
scan and assessed result. Further acceptance is blocked by the open High
audit finding. Its fix is planned only. No further build, attach, sandbox
access, commit, push or finding-status change occurred. Secure-Trader stayed
unchanged.
T059–T061, final coverage and human approvals remain open.
