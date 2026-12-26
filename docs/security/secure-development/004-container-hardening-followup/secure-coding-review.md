# Secure-Coding-Prüfung / Secure coding review

## 26.12.2026 · Mac C · Q2/Q4 · T043, T044, T053

DE: [Teilwerte je Datei und Modus](mac-c-measurement-2026-12-26.json) gehören
zu `9d63f04` plus lokalen Testkorrekturen. Die Referenzkataloge behalten
ihren historischen Inhalt. Die neue Messung enthält die aktuellen Dateihashes,
die Hashes beider Kataloge und die Prüfsummen der vor dem Aufräumen erfassten
Rohdaten. 14 Modul- und 27 Modusbindungen weichen vom historischen Stand ab.
Die [Änderungsliste](daybreak-source-amendment.json) hält beide Seiten fest.
Die Python-Datei `workspace_storage_maintenance.py` hat 348 statt 342 Zweige.
Der Intake-Test hat durch den expliziten Temp-Pfad 258 statt 256 Ausgänge.
Es gibt keine Übertragung früherer Quoten und keinen endgültigen Freeze.

EN: [Per-file and per-mode observations](mac-c-measurement-2026-12-26.json)
cover `9d63f04` with local fixture fixes. Both historical catalogs remain
intact. The supplement records current file hashes, catalog hashes and raw
digests before disposal. The amendment tracks changes affecting 14 modules
and 27 modes. The storage helper now has 348 Python branches, up from 342.
The explicit temporary path brings the intake test from 256 to 258 outcomes.
Earlier rates do not carry over. The final freeze is pending.

| Messung / Measurement | ≥ 85 % | < 85 % | Ohne Zweige / No branches |
| --- | ---: | ---: | ---: |
| Bash | 14 | 39 | 3 |
| PowerShell | 21 | 33 | 0 |
| Python | 14 | 0 | 0 |

DE: Pro Datei zählen ausgeführte gegenüber möglichen Ausgängen. Drei
Weiterleitungen haben eigene Erfolgs- und Fehlerbelege ohne Prozentwert.
Bash mit tree-sitter 0.25.2 und tree-sitter-bash 0.25.0 prüfte 663 von
670 Fällen. Sieben Fälle für Hook und Scanner entfielen. Test 423 erkennt
jetzt den isolierten Python-Aufruf. Test 560 vergleicht eine feste Zieldatei
und prüft weiterhin die erzeugte Laufkennung. PowerShell 7.7.1 verglich 305
Original- und instrumentierte Fälle einschließlich 30 nativer Kindprozesse
und zwei Vorlagen. Zwei Scannerfälle entfielen. 13 neue Offline-Fälle prüfen
unter anderem Version, Prüfsummen und die Lernendendokumentation.
`toolchain-pins.psm1` stieg von 223 auf 232 der 345 Ausgänge.
Python 3.11.14 mit coverage.py 7.10.7 bildet je Datei die Vereinigung der
ausgeführten Kanten aus A, B und dem korrigierten C-Lauf. Jede Kante zählt
einmal. Die Zahlen ersetzen keine unabhängige Prüfung.

EN: Each file counts observed outcomes against possible outcomes. Three
forwarders have separate success and error evidence without a percentage.
Bash with tree-sitter 0.25.2 and tree-sitter-bash 0.25.0 exercised 663 of
670 cases, excluding seven hook and scanner cases. Case 423 recognises
isolated Python. Case 560 uses a stable result path and still validates
the generated run ID. PowerShell 7.7.1 compared 305 original and instrumented
cases including 30 native children and two templates. Two scanner cases
were excluded. Thirteen new offline cases check versions, hashes and learner
documentation. The pin module rose from 223 to 232 of 345 outcomes.
Python 3.11.14 with coverage.py 7.10.7 uses the union of executed arcs per
file from A, B and corrected C. Each arc counts once. Independent review is due.

| Q2 · Auswahl / Selection | Bestanden / Passed | Fehler / Failed | Skips |
| --- | ---: | ---: | ---: |
| A · erste zwei Gruppen / first two groups | 74 | 0 | 0 |
| B · Gruppen / groups 3–6 | 141 | 0 | 10 |
| C · Feature 004 auf Host / host | 330 | 0 | 4 |

DE: Die Auswahl lässt die Module für Pre-Push und Gitleaks sowie fünf
Einzeltests mit Scannerbezug oder vollständigem Bash-Durchlauf aus.
Testdoppel bleiben lokal. C enthält fünf echte TUI-Prozesstests und zwei
Workshop-Tests. Die vier Containerfälle gehören zu Q5. C meldete LIE010
beim ersten Intake-Fehlertest. Der Einzellauf ohne Instrumentierung bestand,
unter Instrumentierung lag das Testverzeichnis außerhalb von TMPDIR.
Der Test übergibt die Vorlage nun direkt an mktemp. Die Schutzprüfung bleibt
unverändert. Nach Rücknahme einer doppelten Hashanpassung bestand der
Wiederholungslauf in 221,7 Sekunden mit vier Skips. Die Tabelle zeigt
diesen Lauf. Die fünf Bindungstests und der PowerShell-Test bestanden.

EN: The selection omits the pre-push and Gitleaks modules and five individual
tests involving scanners or the full Bash run. Doubles remain local. C
includes five real terminal UI process tests and two workshop tests. The
four container cases belong to Q5. C initially returned LIE010. The
standalone test passed without instrumentation. Under instrumentation the
fixture directory was outside TMPDIR. The fixture now passes an explicit
template to mktemp. The guard stays intact. After reverting a duplicate
hash update the rerun passed in 221.7 seconds with four skips. The table
shows that run. All five binding tests and the PowerShell replay passed.

DE: 95 öffentliche Modi und sieben kritische Bedienabläufe ergeben 102.
Neun interne Grenzen bleiben separat. Die Zuordnung belegt für mindestens
84 der 102 ein lokales Positiv-/Negativpaar. Nur bei einem öffentlichen
Modus sind in dieser Teilauswertung alle Varianten beobachtet, und dessen
historische Quellbindung hat sich geändert. Lokale Paare erreichen 37
der 44 geänderten und sieben der 17 neuen Modi. Gefordert sind 82 vollständige
Modi und alle neuen und geänderten Varianten. Fehlende Zuordnungen sind
kein Beleg für einen fehlgeschlagenen Test. Keine Freigabe.

EN: 95 public modes and seven critical UI flows make 102. Nine internal
boundaries stay separate. At least 84 of 102 have a mapped local positive
and negative pair. Only one public mode has every variant observed in this
subset and its historical source binding changed. Local pairs cover 37 of
44 changed and seven of 17 new modes. At least 82 complete modes and all new
and changed variants are required. Missing mappings do not imply failed
tests. No approval.

## LP1–LP6 · T043 / T044 / T053 · Mac C · 2026-12-23 UTC

**Basis / Base** `6e25a85e5eb1fd3b23ed22df505680612c08cb35` · macOS 27.3.1 arm64
· Git 2.54.0 · Python 3.11.14 · Bash 5.3.20 · PowerShell 7.7.1.

DE: Dieser lokale Arbeitsstand ergänzt Tests und Nachweise. Alle 124
Produktquellen stimmen mit der Basis überein. Das [Modulregister](coverage-modules.json)
bindet die Änderungen unter `localMeasurement.testInputs` und die sechs
privaten Messberichte unter `reports` über SHA-256. Frühere Revisionsfelder
und die Abschnitte ab dem 20. Dezember beschreiben historische Messungen.
T053 bleibt offen. Jede weitere Änderung an den Eingaben oder Katalogen
verlangt eine erneute betroffene Prüfung vor dem Einfrieren.

EN: This local worktree adds tests and evidence. All 124 product sources
match the base. The module register binds changed tests and six private
measurement reports by SHA-256 under `localMeasurement`. Earlier revision
fields and the sections from December 20 onward describe past measurements.
T053 remains open. Repeat affected checks on each input or catalog change
before freezing a revision.

| Sprache / Language | Ausgang / Baseline | Zwischenreview / Interim | Lokal / Local | ≥85 % je Datei / per file | Offen / Open |
|---|---:|---:|---:|---:|---:|
| Python | 2463/2782 | — | 2463/2782 | 14/14 | 0 |
| Bash | 1395/6299 | 1474/6299 | 1889/6299 | 14/56 | 42 |
| PowerShell | 1440/7091 | 1523/7091 | 2433/7091 | 21/54 | 33 |

### Messverfahren und Grenzen / Methods and limits

DE: Vor Etappe 2 prüfte ein unabhängiger Agent die Instrumentierung,
Quellbindungen, unveränderten Nenner und den Vergleich von Original und
Messkopie. Der Zwischenbericht lag vor Beginn der zweiten Etappe vor.
Keine zuvor beobachtete Entscheidung ging verloren. Die Summen beschreiben
den Messumfang. Für die Schwelle zählt jede Datei einzeln. Für 75 Dateien
fehlt der Nachweis. Das Verfahren bleibt vorläufig.

- **Python** · coverage.py 7.10.7 mit Zweigen und Unterprozessen.
  Die Gruppen A (erste zwei Q2-Zeilen), B (übrige drei plus Codex, Bundle
  und OpenCode) und C (Feature-004-Module ohne separate Läufe) hatten
  72/72, 155/165 und 308/312 Erfolge. 14 Skips betreffen zweimal Linux
  Swift, siebenmal Level 0, einmal Assurance und vier ARM64-Fälle.
  Die separat gestartete Assurance-Matrix überschritt beim ersten Versuch
  die unveränderte Grenze von 300 Sekunden. Die Wiederholung ohne parallele
  Messläufe bestand in 263,702 Sekunden. Nur die 14 Originalpfade zählen. Die Vereinigungen aus
  ausgeführten und fehlenden Kanten stimmen je Datei mit dem Register überein.
- **Bash** · tree-sitter 0.25.2 und tree-sitter-bash 0.25.0. Sechs
  Regressionstests und 670 Vergleiche (580 Shell, 90 eingebettete Proben)
  ohne Skip. Der erste eingeschränkte Lauf ließ Fälle mit Prozesssubstitution
  aus. Die vollständige Wiederholung mit isolierten Daten stimmt bytegenau
  mit dem Laborbericht überein. 38 von 53 eingebetteten Bereichen haben
  Treffer. 14 enthalten keine erkannten Entscheidungen. 123 Parserhinweise
  bleiben sichtbar. Drei Wrapper reichen Exit 0 und 3 korrekt weiter und
  haben keinen Zweig-Nenner.
- **PowerShell** · Fünf Regressionstests und 294 Vergleiche über alle
  54 Dateien. Der portable Teillauf bestätigte 59 Fälle mit 887 Ausgängen.
  Diese zählen einmal. Von 258 Pipeline-Stellen lassen sich 248 beobachten.
  Zehn bleiben ohne Messung im Nenner. Die Tabelle zeigt alle vier
  `.psm1`-Dateien. Zwei Fälle rufen die PowerShell-Vorlage im Testverzeichnis auf.
  Simulierte Dienste und Paketmanager belegen ausschließlich die lokale Logik.

EN: Before stage two an independent agent checked instrumentation, source
bindings, unchanged denominators and original versus traced behavior.
The interim report preceded the second stage. No previous observation was
lost. Totals describe scope. Each file must qualify separately. 75 files
lack threshold evidence. The method remains provisional.

- **Python** · coverage.py 7.10.7 with branches and subprocesses. Groups A
  (first two Q2 commands), B (the other three plus Codex, bundle and OpenCode)
  and C (Feature 004 excluding separate runs) passed 72/72, 155/165 and
  308/312. Skips covered two Linux Swift, seven Level 0, one Assurance and
  four ARM64 cases. The first separate Assurance matrix run exceeded its
  unchanged 300-second timeout. The repeat without concurrent measurements
  passed in 263.702 seconds. Only the 14 original paths count. Per-file
  unions of executed and missing arcs matched the catalog.
- **Bash** · tree-sitter 0.25.2 and tree-sitter-bash 0.25.0. Six regression
  tests and 670 comparisons (580 shell, 90 embedded probes) without skips.
  Initial filesystem restrictions blocked process substitution. The full
  isolated repeat matched the lab report byte for byte. Of 53 embedded
  regions, 38 had hits and 14 had no detected decisions. All 123 parser
  warnings remain visible. Three wrappers forwarded exits 0 and 3 correctly
  with no branch denominator.
- **PowerShell** · Five regression tests and 294 comparisons across all
  54 files. The portable repeat confirmed 59 cases and 887 outcomes,
  counted once. Of 258 pipeline sites, 248 have probes. The other ten
  remain in scope. Four module results appear below. Two cases test the PowerShell template
  at its temporary installation path. Service and package manager doubles test local logic only.

| Datei unter scripts / File under scripts | Beobachtet / Observed | Nächste Prüfung / Next check |
|---|---:|---|
| `lib/managed-file-hardening.psm1` | 124/144 | Verzeichnisgrenzen unter Windows / Directory boundaries on Windows |
| `lib/msl-toolchains.psm1` | 105/459 | Paketstatus und Fehler je Plattform / Package status and failures per platform |
| `lib/toolchain-pins.psm1` | 223/345 | Fehler beim Pinabgleich / Pin comparison errors |
| `lib/windows-maintenance-hardening.psm1` | 110/163 | Prozessende und Rechte unter Windows / Windows exit status and permissions |
| `maintain-agentic-workspace.ps1` | 35/890 | Mehrstufige Abbrüche / Multi-stage cancellations |
| `maintain-agentic-workspace.sh` | 185/858 | Ausfall und Wiederaufnahme / Failure and recovery |
| `maintain-agentic-brew-apps.sh` | 119/672 | Lokale Paketdaten und Fehler / Local package data and errors |
| `render-requirements-intake-governance.ps1` | 77/664 | Ungültige Eingabeketten / Invalid input chains |
| `lib/secure-development-hardening.ps1` | 124/640 | Ablehnung ungebundener Nachweise / Reject unbound evidence |
| `render-project-statistics.ps1` | 303/344 | Nativer Windows-Aufruf / Native Windows invocation |
| `render-project-statistics.sh` | 36/44 | WSL2 und Interop / WSL2 and interop |

### Schnittstellen und unabhängige Prüfung / Interfaces and independent review

DE: Der [Katalog](interface-catalog.json) enthält 95 öffentliche Modi,
sieben kritische UI-Abläufe und neun interne Grenzen. Alle 111 IDs haben
lokale Fallpaare im Bestand. Der historische ARM64-Nachweis wurde nicht
erneuert. Die 64 Zeilen in `localShellCases` sind Teilbelege. Bei
`compose-down-with-audit/Preview` und `invoke-psscriptanalyzer/Default`
ist jeweils eine Fallart im Shell-Teillauf offen. Für drei Statistik- und
vier Speichermodi sind fremde README-Schalter entfernt. 86 öffentliche
Modi enthalten weiterhin vorläufige Eingabelisten. Unter allen 95 Modi
nennen 36 weitere Optionen außerhalb der Variantenlisten. Für diese Einträge zuerst die
Hilfe und den Argumentparser vergleichen. Die [Übergabe](coverage-platform-handoff.md)
trennt die 61 Pflicht-IDs von der Schwelle 82/102. Keine native Quote.

25 PowerShell-Fälle prüfen den Statistikrenderer in getrennten lokalen
Git-Verzeichnissen. Dazu gehören gleichzeitige Commits, leere Zeitfenster,
Textvorschau, verlinkte Ziele, ungültige Phasen und Markierungen. Der
separate Test führte sechs Aufrufe über Bash mit echtem Git und PowerShell
aus. Er prüft für jeden Modus Erfolg und Ablehnung oder Drift. Nach dem
Katalogabgleich bestanden alle acht gezielten Nachprüfungen einschließlich
der drei neuen Bindungstests.

Im isolierten .NET-10-Labor bestanden 28 Auswahl- und Ablaufprüfungen,
fünf Prozesse mit wirkungslosem Wartungsprogramm und beide Workshop-Exporte.
Die Klartextoberfläche prüft Moduswahl, Abbruch und Ergebnisabgleich.
Die erweiterte Darstellung, assistive Technik und die nativen Terminals
bleiben offen. Kein Image wurde hierfür gebaut oder gestartet.

EN: The catalog contains 95 public modes, seven critical UI flows and nine
internal boundaries. Local pairs exist for all 111 IDs across the evidence
set. Historical ARM64 evidence was not renewed. The 64 local shell rows
provide partial evidence. The preview and analyzer entries named above
each lack one polarity in that subset. Three statistics modes and four
storage modes now exclude unrelated README options. Input lists remain
provisional for 86 public modes. Across all 95 modes, 36 list options outside the
variant sets. Check their help and argument parsers first.
The handoff separates the 61 mandatory IDs
from the 82/102 threshold. No native percentage is claimed.

The 25 PowerShell renderer cases use separate local Git repositories.
They cover tied commit times, inactive windows, text preview, linked targets,
invalid phases and markers. A separate test made six Bash calls with real
Git and PowerShell, checking success and refusal or drift for each mode.
All eight focused checks passed after catalog reconciliation, including
the three new binding tests.

The isolated .NET 10 lab passed 28 selection and flow tests. Five process
tests used an inert maintenance program. Both workshop exports passed.
Plain mode covers selection, cancellation and result reconciliation.
Enhanced display, assistive technology and native terminal checks remain
open. No image was built or started for these tests.

| Nachweis / Evidence | SHA-256 |
|---|---|
| Zwischenstand Bash / Interim Bash | `095e84d9fd3945a1aaf4cddd563870c9ef9d4d8baa3afd616bb793acf1fbd5b9` |
| Zwischenstand PowerShell / Interim PowerShell | `55cce2baad7b6d1386351c6e6334d3929cdbe6d76c0f1a365efd913ca3ebd39a` |
| TUI macOS arm64 · .NET SDK 10.0.102 | `2c5cdea81b4fd078429e7fe67837794fabf39ed0bbec2f23249f594382a42850` |
| TUI DLL | `7fc827a6a55c85204c8db47a96b07d1c3b90ec48a48e12bbd82ba890d4534819` |

### Kontrolle des Arbeitsstands / Worktree cross-check

DE: Der unabhängige, lesende Abgleich bestätigte die sechs Berichtshashes,
13 Testeingaben und alle 124 Mengen möglicher und beobachteter Ausgänge.
Er bestätigte außerdem 200 Quellbindungen über 84 Dateien, 30 Dokumentpfade
und 44 geänderte plus 17 neue Schnittstellen. Die Prüfung verglich die
vorhandenen Rohdaten. Ein eigenständiger erneuter Testlauf und der formale
Review T068 bleiben davon getrennt.

EN: The independent read-only check confirmed six report hashes, 13 test
inputs and all 124 sets of possible and observed outcomes. It also verified
200 source bindings across 84 files, 30 documentation paths, 44 changed
interfaces and 17 additions. It used the existing raw data. An independent
test rerun and formal T068 review remain separate.

## T044 · Nachprüfung / Fixture recheck · 2026-12-20 UTC

DE: Im ersten [Ubuntu-Lauf](https://github.com/hindermath/absdd-image-sandbox/actions/runs/50634376303)
fehlte der erwartete synthetische Analysebefund. Eine gleichnamige
Modulversion im Test-Home zeigte, dass PowerShell den Suchpfad beim Start
ergänzen kann. Der Test begrenzt den Pfad deshalb im Kindprozess nach
dem Start. Ohne diese Begrenzung wurde das konkurrierende Modul geladen.
Mit ihr bestanden der Test auf macOS und in einem separaten Linux-ARM64-
Container sowie alle zehn Mac-Tests. Der Produktivscanner ist unverändert.

EN: The first Ubuntu run missed the synthetic finding. A same-version
module in the test home reproduced competing module resolution. Setting
the module path inside the child after startup isolated the probe. It
passed on macOS and separately on Linux ARM64. All ten Mac tests passed.
Production scanner and measured module sources are unchanged.

Git `898d7fe5d026dc4656365b204b3f0f576f808001` · Mac SHA-256 `9d6920aaaeb4c4c9726bee8c6c5397ddee9c7419e18c306b089b108a5cb5a201`

## T043, T044, T053 · Mac C · 2026-12-20 UTC

DE: Der Prüfstand `a752ab1333ce9c40b5d0df532ff519cf4bb10595` umfasst LP1–LP6.
LP7 vergleicht die unveränderten 124 Modulquellen und aktualisiert die
[Messwerte](coverage-modules.json) und den [Schnittstellenkatalog](interface-catalog.json).
Die unabhängige Bestandsprüfung bestätigte 200 Quellbindungen in 84 Dateien,
30 Dokumentationspfade und alle 111 IDs. Die Klartextoberfläche verwirft
ungültige Modusnummern und ein Eingabeende vor der Auswahl. Eine leere
Eingabe startet weiter die Vorschau. Sechs betroffene Bindungen erhöhen
die Pflichtmenge auf 44 geänderte und 17 neue IDs.

EN: LP7 compares 124 unchanged module sources at the LP1–LP6 revision above.
The independent inventory check confirmed 200 source bindings across 84
files, 30 documentation paths and all 111 IDs. The plain prompt rejects
invalid mode numbers and end of input before selection. A blank line still
selects dry-run. Six affected bindings bring the mandatory set to 44 changed
and 17 new IDs.

| Sprache / Language | Beobachtete Ausgänge / Observed outcomes | ≥85 % je Datei / per file | Unter 85 % mit Treffern / Below with hits | Ohne Treffer oder Nenner / No hits or denominator |
|---|---:|---:|---:|---:|
| Python | 2463/2782 | 14/14 | 0 | 0 |
| Bash | 1395/6299 | 5/56 | 48 | 3 |
| PowerShell | 1440/7091 | 11/54 | 27 | 16 |

DE: Q2 lief mit Python 3.11.14 und coverage.py 7.10.7 mit Zweigen und
Unterprozessen. Die drei Gruppen mit 72, 155 und 308 Tests bestanden mit
525 Erfolgen und zehn Skips (zweimal Linux Swift, siebenmal Level 0,
einmal Assurance). Der separate Assurance-Lauf bestand in 287,533 s.
Für Q4 zählen nur die Originalpfade. Der erste JSON-Export der Gruppe C
traf auf eine gelöschte temporäre Arbeitskopie. Der Export mit dem Filter
`--include="$PWD/*"` aus denselben Rohdaten bestätigt alle 14 bisherigen
Zweigmengen einschließlich Fleet 1203/1380. Keine Kopie wurde angerechnet.

EN: Q2 measured branches and subprocesses using Python 3.11.14 and
coverage.py 7.10.7. Groups of 72, 155 and 308 tests yielded 525 passes
and ten skips (two Linux Swift, seven Level 0 and one Assurance). The
separate Assurance test passed in 287.533 seconds. Group C initially
encountered a removed temporary copy during JSON export. Restricting the
same data to repository paths confirmed all 14 original branch sets,
including Fleet at 1203/1380. Copies received no credit.

DE: Bash bestand vier Regressionstests und 506 Vergleiche (419 Shell,
87 direkte Python-Proben). 38 von 53 eingebetteten Bereichen haben Treffer.
14 haben keine erkannten Entscheidungen. Den absoluten Profilpfad prüfte
der ARM64-Lauf getrennt. Dieser Test fließt nicht in den Bash-Zähler ein.
Die beiden dynamischen Aufrufe sind mit Testdaten geprüft. Die Abdeckung
beliebiger dynamischer Inhalte bleibt offen. Drei Wrapper haben trotz
geprüfter Weiterleitung keinen Nenner. PowerShell 7.7.1 bestand drei
Regressionstests und 193 Vergleiche, davon 54 portabel. Fünf echte
Kindprozessfälle und zwei Vorlagenfälle sind enthalten. Der portable
Teillauf wiederholte dieselben 763 Ausgänge. Keine Doppelzählung.
Für 94 Dateien ist die Schwelle noch offen. Die größten Lücken betreffen
`maintain-agentic-workspace` (PS 33/890, Bash 126/858) und den
Intake-Renderer (PS 73/664, Bash 24/560).

EN: Four Bash regressions and 506 comparisons passed (419 shell cases,
87 direct Python probes). Of 53 embedded regions, 38 had hits and 14 had
no detected decisions. The separate ARM64 absolute profile probe receives
no Bash credit. Both dynamic calls have fixture evidence. Arbitrary dynamic
content remains open. Three wrappers have no denominator despite dispatch
tests. PowerShell 7.7.1 passed three regressions and 193 comparisons,
including 54 portable cases, five real child probes and two template cases.
The portable repeat confirmed 763 outcomes without double counting.
94 files still lack threshold proof. Workspace maintenance and intake
rendering have the largest outstanding gaps. Both shell models remain
provisional.

### Fallpaare und Grenzen / Case pairs and limits

DE: Alle 24 lokalen Lücken des vorherigen Katalogs haben nun ein Positiv-
und Negativpaar. Zehn Tests decken 15 Mac-Modi ab. Installer, Scanner-
Abhängigkeiten und Konverter verwenden isolierte Testdaten oder Ersatzprogramme.
Beide Shells erzeugten aus den vorhandenen Workshop-Quellen je zwei gültige
PPTX-Archive mit 39 Folien pro Sprache und wiesen einen fehlenden Zielpfad ab.
89 .NET-10-Tests bestanden, davon 21 neu. Drei zusätzliche Prozesstests
prüften die Aufrufzahl, die fehlende Wiederholung bei Ergebnisabweichung
und ein oder zwei SIGINT-Signale am echten Konsolenprozess. Der inerte
Wrapper lief je bestätigter Wahl einmal, sonst gar nicht. Der Abbruch
wartete auf den Kindprozess und lieferte 130. Die Tests ersetzen keine
Prüfung mit assistiver Technik oder Menschen nach WCAG 2.2 AA.

EN: All 24 previously unpaired local IDs now have positive and negative
cases. Ten tests cover 15 Mac modes. Installer, scanner dependencies
and converters use fixtures or doubles. Each shell produced two valid
39-slide workshop archives and rejected a missing output argument.
89 .NET 10 tests passed, including 21 new cases. Three process tests
verified invocation counts, no retry after a result mismatch and one
or two SIGINT signals to the real console process. The inert wrapper ran
once per confirmed choice and otherwise stayed idle. Cancellation waited
for the child and returned 130. Human WCAG 2.2 AA and assistive technology
review remain open.

DE: Zehn Linux-Prüfungen liefen im lokalen Wegwerfimage-Kontext
`sha256:432b0091feedbd8d8d47c1d169db602424361537090e64940e391aa09e49ba7c`
ohne Netzwerk, Host-Mounts oder zusätzliche Rechte. Alle zehn Fälle liefen im Container
mit UID 0, da die Installationsprobe diese Kennung benötigt. Für den
Benutzer `adedev` fehlt ein separater Nachweis. Das Git-Testziel war lokal.
Der Sync-Test verwendete umgeleitete Pfade und einen Befehlsrekorder.
Die aktive Sandbox, das Home-Verzeichnis und Volumes blieben unverändert.
Der Prüflauf belegt weder T059 noch T060/T061.

EN: Ten Linux cases ran in a disposable container using the local image
above with no network or host mounts and all capabilities dropped.
All ten cases ran as UID 0 inside the container because the installation
probe requires it. This provides no separate evidence for `adedev`. Git used
a local fixture. The sync probe used relocated paths and an argument
recorder. The active sandbox, home runtime and volumes were unchanged.
This run does not satisfy T059, T060 or T061.

DE: 111 lokale Paare umfassen 95 öffentliche Modi, sieben UI-Abläufe und
neun interne Grenzen. Die Abnahme erfordert mindestens 82/102 vollständige
öffentliche Modi und UI-Abläufe sowie alle 61 Pflicht-IDs. Windows und
Ubuntu unter WSL2 bleiben offen. G004-04 bleibt teilweise erfüllt.
Die neun Hashwerte im [T047-Inventar](crypto-tls-inventory.md) stimmen.
NIST SSDF, CWE Top 25 und CL_12 gelten für die Eingabe- und Prozessgrenzen.
Diese Änderung führt keine Dienste, Cloud-Auswahl, KI-Laufzeit oder
Auslieferung ein. Neue ASVS-, C3A/C5-, AI-SBOM-, SBOM-, VEX- und
SLSA-Freigaben entfallen für diesen Testumfang. Bestehende Bewertungen
bleiben bestehen. Keine formelle Freigabe.

EN: 111 local pairs cover 95 public modes, seven UI flows and nine internal
boundaries. Acceptance requires at least 82/102 complete public modes and
UI flows plus all 61 mandatory IDs. Windows and Ubuntu on WSL2 remain
open. G004-04 is partially fulfilled. All nine T047 source hashes match.
NIST SSDF, CWE Top 25 and CL_12 apply to input and process boundaries.
No new services, cloud choice, AI runtime or distribution are introduced.
New ASVS, C3A/C5, AI-SBOM, SBOM, VEX and SLSA approvals are outside this
test scope. Existing assessments stand. No formal approval is claimed.

### Private Rohdaten / Private raw data · SHA-256

| Lauf / Run | SHA-256 |
|---|---|
| Bash | `baa92becdbab02eed203dd69524e6fc8257824bde4af86b4ba9336049020ef65` |
| PowerShell | `98798be51e3c6d80041dc791d6302ff81ffc436be15119ceb3beb8eaeeb3f6d5` |
| Q2 A | `ae77f1099206920ff52df6406c37d7c7e5cb1f18fa8516c769472dd1f6940365` |
| Q2 B | `f9e0d74665b99637cfc126957779735173f5a44cbccf109e3a104422c7b8410c` |
| Q2 C | `5e6f318e6da3755bd07cab3100a0ddea559618b90b8b1a8d3a1c0d5255d33e53` |
| TUI | `dd4b35a0961940f523a917112c1ffdb4c361dcad28121ceb6e8ae78facc11d3e` |
| Mac interfaces | `3238ec5d9b0e7e0b755ceecfa8d353a941efb8098a7454f9ac9627b34d61796f` |
| Process + workshop | `c64bbb78d4f387c1d69ad7a1cfddff63c8a8a1ece2f4b56c649ff1f91557d782` |
| ARM64 | `069d67dcfc0626be472b273dd9cf66e5947077aac5f8ae766f712729b195c225` |
| Assurance | `e7c89389acc1e8e58b135a9b36cf2809814262bab65f54858b1a7a8f68939f1d` |

## T045, T046, T053 · 2026-12-19

DE: Der Quellstand `2e0330c574ce61ed6dbc7c6ccea300307b7c1042` enthält die letzten
zusätzlichen Testpaare. [Module](coverage-modules.json) und
[Schnittstellen](interface-catalog.json) binden Pfade, Prüfsummen,
Entscheidungen, Fälle und offene Nachweise. Alle 106 früheren Dateien
sind enthalten. Der neue Umfang zählt 124. G004-04 bleibt offen.

EN: The revision above contains the last additional test pairs. The module
and interface catalogs record paths, digests, decisions, cases and missing
evidence. The 124 files include all 106 previous files. G004-04 remains open.

### Ausgabe und UI-Prüfung / Output and UI verification · `e1511d1f2526`

DE: Beide Messwerkzeuge geben JSON ausschließlich auf der Standardausgabe
aus. Die Shell legt die Dateien in einem neuen privaten Verzeichnis ab.
PowerShell bettet die Trace-Einträge im Bericht ein. Die erneute Ausführung
bestätigte alle 275 Bash- und 135 PowerShell-Fälle. Quelldaten, Zweige
und Fallzuordnungen sind unverändert. Die sechs Unittests bestanden.
Der isolierte .NET-10-Lauf bestand alle 68 Tests der Wartungsoberfläche.
Interaktive Nutzbarkeit und native Plattformvarianten bleiben offen.

EN: Both tools emit JSON to standard output only. The shell saves files in
a new private directory. The PowerShell report embeds trace events. All
275 Bash and 135 PowerShell cases reproduced the same sources, branches
and case mappings. Six unit tests passed. The isolated .NET 10 run passed
all 68 maintenance UI tests. Interactive usability and native platform
variants remain open.

| Bericht / Report | SHA-256 |
|---|---|
| `bash.json` | `8cf454ef0850f153136eb8d726ca676e22ba6028ace4f67103238b5e0a49a2c4` |
| `ps.json` | `d8b9e3fc1c63016b9b7722c7f7176c082448988dda650dc4d39918383aa78be8` |

### Nachprüfung / Fixture recheck · `85c4a81b66cb`

DE: Der Push-Hook erkannte Zuweisungen an die OpenCode-Umgebungsvariable
in drei synthetischen Testdateien. Die gemeinsame Fixture erzeugt das
Prozessumfeld zentral. Alle 36 betroffenen Tests bestanden erneut. Die
ausgeführten und fehlenden Zweige aller vier betroffenen Python-Dateien
sind identisch. Hook und Schutzregeln blieben unverändert.

EN: The push hook flagged assignments to the OpenCode environment variable
in three synthetic test files. A shared fixture now builds the process
environment. All 36 affected tests passed again. Executed and missing arcs
match for all four affected Python files. The hook and safeguards are unchanged.

`aligned/coverage.json` SHA-256 `9f9852b91a7c8aeba22515c755b7bd2f646c6c3ff3e65d5a655fd8edb872f196`

### Python auf macOS / Python on macOS

DE: Q2 lief mit Python 3.11.14 und coverage.py 7.10.7 einschließlich
instrumentierter Unterprozesse. Drei getrennte Gruppen mit 72, 155 und
308 Tests ergaben 525 bestandene und zehn übersprungene Tests. Zwei
betreffen Swift unter Linux, sieben die kanonische Level-0-Umgebung und
einer die getrennte Assurance-Matrix. Der Einzellauf der Assurance-Matrix bestand beim dritten Versuch mit unverändertem 300-Sekunden-Limit. Zwei vorherige Zeitüberschreitungen bleiben dokumentiert.
Eine zuvor fehlgeschlagene Katalogprüfung wies auf den neu erfassten
Präsentationsexport hin. Nach Korrektur des Katalogs bestand die gesamte
Gruppe. Die Zwischenmessung nutzte die 19 Q2- und Begleitmodule und die
13 bestehenden Feature-Testmodule vor den neuen Fällen. Ein Strich steht
für fehlende Messung.

EN: Three groups ran 72, 155 and 308 tests under Python 3.11.14 and
coverage.py 7.10.7 with subprocess instrumentation. 525 passed and ten
were skipped. Two require Linux Swift, seven require canonical Level 0 and
one is the separate Assurance matrix. The separate Assurance run passed on the third attempt at the unchanged 300-second limit. Two earlier timeouts remain on record.
An earlier catalog check detected the newly counted presentation exporter.
The entire group passed after correcting the inventory. The intermediate
measurement used 19 Q2 and companion modules and 13 previous feature suites
before adding cases. A dash means no measurement.

| Datei / File | T045 | T053 |
|---|---:|---:|
| `check-home-baseline-lock.py` | 19/22 (86.36 %) | 19/22 (86.36 %) |
| `check-toolchain-pins.py` | 79/84 (94.05 %) | 79/84 (94.05 %) |
| `healthcheck-opencode-web.py` | 7/10 (70.00 %) | 9/10 (90.00 %) |
| `agentic_workspace_fleet.py` | 1203/1380 (87.17 %) | 1203/1380 (87.17 %) |
| `audit_retention.py` | 48/50 (96.00 %) | 48/50 (96.00 %) |
| `codex_session_smoke.py` | 16/22 (72.73 %) | 21/22 (95.45 %) |
| `linux-maintenance-hardening.py` | 151/168 (89.88 %) | 151/168 (89.88 %) |
| `maintenance_container_worker.py` | 56/58 (96.55 %) | 56/58 (96.55 %) |
| `maintenance_execution_context.py` | 87/90 (96.67 %) | 87/90 (96.67 %) |
| `maintenance_git_bundle.py` | 71/96 (73.96 %) | 86/96 (89.58 %) |
| `secure_development_hardening.py` | 382/432 (88.43 %) | 382/432 (88.43 %) |
| `workspace_storage_maintenance.py` | 295/342 (86.26 %) | 295/342 (86.26 %) |
| `test-opencode-local-web.py` | – | 13/14 (92.86 %) |
| `patch-specify-cli.py` | 14/14 (100.00 %) | 14/14 (100.00 %) |

DE: Alle 14 Dateiquoten erreichen 85 %. Gemessen wurden eindeutige
Zweigausgänge der Originalpfade, getrennt von generiertem oder injiziertem
Code. Neue Fälle behandeln ungültige Bundle-Metadaten, lokale Übergaben,
fehlerhafte Sitzungen, Anmeldedaten und stille Bereitschaftsprüfungen.
EN: All 14 file ratios meet 85%. Results count distinct branch arcs on
original paths. Generated and injected code needs separate proof. New cases
cover invalid bundle metadata, local handoffs, failed sessions, authentication
and silent readiness checks.

### Bash und PowerShell / Bash and PowerShell

DE: Die drei Bash- und drei PowerShell-Regressionsprüfungen bestanden
getrennt. Der erste Bash-Vergleich (253 Ausführungen, ein Skip) erfasste
697 Ausgänge. Der erneute Vergleich mit simulierter Prozessumleitung
bestand für 275 Fälle ohne Skip. 731 von 6.299 Kandidaten wurden beobachtet.
Zwei von 56 Dateien erreichen rechnerisch 85 %. Für drei Wrapper ohne
erkannte Entscheidung gibt es keine Quote. 50 von 53 eingebetteten
Python-Bereichen sind ohne Treffer. Dynamische Aufrufe in
`check-prerequisites.sh` und `setup-plan.sh` bleiben offen.
PowerShell vergleicht Original und instrumentierte Kopie in 135 Fällen
gegenüber zunächst 117. 658 von 7.091 Kandidaten wurden beobachtet.
Zehn von 54 Dateien erreichen rechnerisch 85 %, 30 ohne Laufzeitbeleg.
Ein Prozessersatz prüft nur die Übergabe. Diese vorläufigen Nenner liefern
keine native Abnahme.

EN: Three Bash and three PowerShell regression tests passed separately.
The first Bash comparison (253 executions, one skip) observed 697 outcomes.
The repeat using an isolated process double ran 275 cases without skips.
731 of 6,299 candidates were observed. Two of 56 files reach 85% numerically.
Three wrappers have no detected decisions and no percentage. 50 of 53 embedded
Python regions lack hits. Dynamic evaluation in the two named scripts is open.
PowerShell compared original and instrumented copies in 135 cases, up from
117. It observed 658 of 7,091 candidates. Ten of 54 files reach 85% numerically
and 30 lack execution evidence. Doubles only check handoffs. Candidate counts
do not establish native acceptance.

### Schnittstellen / Interfaces

DE: Von 111 IDs sind 95 öffentliche Modi, neun interne Grenzen und sieben
kritische UI-Abläufe. 79 öffentliche und acht interne IDs haben lokale
synthetische Fallpaare. Dazu gehören die 38 neu gebundenen und die 16
zunächst ergänzten IDs. Die Prüfung identifizierte zusätzlich den bisherigen
Präsentationsexport. Dafür fehlt die lokale Autorenabhängigkeit. Für WSL
bestanden 26 simulierte Szenarien. Der zusätzliche Lauf mit 22 Tests zu
Hook, bwrap und Toolchain bestand ebenfalls und überlappt mit Q2. Die
80-%-Grenze gilt über 102 öffentliche Modi und kritische UI-Abläufe mit
allen Varianten. Interne IDs erhöhen diesen Zähler nicht. Der Maintainer
muss vor der Abnahme die fehlenden Varianten einschließlich Windows und
WSL2, die UI-Abläufe und die Kindprozesse prüfen lassen. Nach jeder
Quelländerung die betroffenen Messungen erneuern.

EN: The 111 IDs comprise 95 public modes, nine internal boundaries and seven
critical UI flows. Local synthetic pairs cover 79 public and eight internal
IDs, including the 38 rebound and 16 initially added IDs. The review also
identified the existing presentation exporter, which lacks its local
authoring dependency. 26 simulated WSL scenarios passed. The extra 22 hook,
bwrap and toolchain tests passed and overlap Q2. The 80% target requires
all variants across 102 public modes and critical UI flows. Internal IDs
cannot raise this count. Before acceptance the maintainer must arrange tests
for missing variants including Windows and WSL2, UI flows and child processes.
Repeat affected measurements on source changes.

### Prüfsummen der Messungen / Measurement digests

DE: Die beiden Shell-Messungen stammen aus `26adab4`. Der Folgestand
ergänzt nur drei getrennte Python-Testdateien. Alle Shell-Quellen und
Messwerkzeuge sind bytegleich. Die [Anleitung](../../../../specs/004-container-hardening-followup/quickstart.md)
beschreibt die Wiederholung. Rohdaten liegen außerhalb von Git.
EN: Both shell measurements used `26adab4`. The successor adds only three
separate Python tests. All shell sources and measuring tools are byte-identical.
The linked guide explains reproduction. Raw data stays outside Git.

| Datei / File | SHA-256 |
|---|---|
| `freezeA/coverage.json` | `76c343105555db8f9296c349c2b04a5fee6a43932363a883729d33861a43e150` |
| `freezeB/coverage.json` | `66573f76d5abb5c2ddc65b87fa576296cde89868b79652ca23c741a1216b2aee` |
| `freezeC2/coverage.json` | `281cb7d67f40205fcb748a20d62040be5be9c71fb09af1389c6ec81838c66096` |
| `finalbash.json` | `ec00d199f08fcb7f8be9b81959b8da366540b58530a43744ea5bf9c0972a4c10` |
| `finalps/results.json` | `0b2f0a2eda58581947e2cc2f9b8a9693aa2e555955b7c9182c291add9e70298b` |
| `finalps/trace.jsonl` | `ad5a6229e4edd5ad3b7d2aab641f000a84124474579006f40beb1ac150812e18` |

## Historie / History


## Deutsch

**Zwischenstand 2026-10-31: Open.** Dieses Dokument legt die Prüfmethode vor Codeänderungen fest. Es enthält noch keine gemessene Quote. Der namentliche Quellumfang steht in `coverage-modules.json`; öffentliche Modi und Varianten stehen in `interface-catalog.json`. Nach jeder Quell- oder Katalogänderung werden Hash, Nenner, Fälle und Messung erneut gebunden. Ein fehlender Zweig oder eine fehlende Plattform bleibt sichtbar.

**T040, isolierter REV-TEST-TIMING-Lauf am 2026-10-31:** Drei gezielte Unittests bestanden (`test_probe_classifies_timeout_capability_and_redacts_paths`, `test_probe_captures_real_stderr_classifies_capability_and_redacts_paths`, `test_probe_timeout_is_bounded`). Darin laufen `/bin/sh`-stderr, Capability-Fehler, Pfadredaktion und ein echter Timeout über den vorhandenen begrenzten Probeprozess. Keine Host-Wartung wurde gestartet und kein Timeout erhöht. Das ist ein konkreter Regressionstest, keine Modul- oder Interfacequote.

**Q4-Messvoraussetzung:** Das Host-Python und das getrennte ARM64-Testimage melden für `python3 -m coverage --version` Exit 1, `No module named coverage`. Eine isolierte Offline-Auflösung von `coverage==7.10.7` unter `/private/tmp` scheiterte, weil das Paket nicht im lokalen Cache liegt. Deshalb fehlen echte Python-Branch-Arcs und Roh-JSON; `covered_branches/num_branches` wird für keines der zehn benannten Python-Module behauptet. Auch für die Shell-/PowerShell-Outcomes der 106 Dateien und die 94 Interface-IDs gibt es kein vollständiges Trace-Register. Von 81 öffentlichen Modi und sieben kritischen TUI-Flows beanspruchen 84/88 mindestens Windows oder Ubuntu/WSL2; mit nur macOS sind höchstens 4/88 überhaupt vollständig über alle Varianten ausführbar. Das ist eine theoretische Obergrenze, kein bestandener Zähler. T041–T046, T053 und G004-04 bleiben Open; der Nenner wird nicht verkleinert.

**Inventarprüfung T006/T007 am 2026-10-31:** Zwei getrennte Codex-Subagenten prüften die Kataloge unabhängig. T006 umfasst 106 aktuelle Quellpfade und 48 separat zugeordnete eingebettete Codebereiche; der Entscheidungsnenner ist vorläufig und keine gemessene Abdeckung. T007 umfasst 81 öffentliche Modi, sechs interne Grenzen und sieben kritische TUI-Flows mit eindeutigen IDs und Varianten. Beanstandungen zu eingebettetem Python, Varianten, Dokumentationsquellen und TUI-Fällen wurden vor der erneuten Freigabe für T012 korrigiert. Testfälle, Quoten und native Plattformwirkung bleiben Open; spätere Quelländerungen verlangen betroffene Neubindung.

**Erneuter unabhängiger Inventarreview nach den US1/US2-Quelländerungen:**
T006 prüfte zunächst 106/106 aktuelle Quellhashes, 5.394 vorläufige
Entscheidungsstellen und 48 eingebettete Bereiche. Nach der engen Korrektur
des Dockerfile-ARG-Validators wurde dessen Quellhash neu gebunden und die
Deltaänderung unabhängig erneut geprüft: 106/106 Hashes passen, 48 Bereiche,
5.395 vorläufige Entscheidungsstellen und 11.313 Kandidaten-Outcomes,
null beobachtete Outcomes. T007 prüfte 94 eindeutige
IDs (81/6/7), aktuelle Quellhashes und die neuen Audit-/SBOM-/Feature-004-
Eingaben sowie den TUI-Degraded-Flow. Zwei zunächst fehlende TUI-Quellen
und `-Engine` wurden im Katalog ergänzt und danach erneut bestanden.
`observedOutcomes` bleibt leer; das ist keine Q4-Messung.

| Bezug | Feature-004-Prüfpunkt | Geplanter Beleg |
| --- | --- | --- |
| NIST SSDF 1.1 PO.1 / PS.1 | Anforderungen und geschützte Quellen/Änderungen binden | Spec-/Plan-/Intake-Hashes, Branch und Review; keine behauptete Plattformregel. |
| NIST SSDF 1.1 PW.4 / PW.5 | Gesicherte Komponenten wiederverwenden und sicher codieren | Gepinnte Herkunft; Python-Kern, begrenzte Wrapper, dokumentierte Eingabe-/Fehlerverträge. |
| NIST SSDF 1.1 PW.7 / PW.8 | Quellcode untersuchen und ausführbares Verhalten testen | Unabhängiger Katalogreview, statische Analyse, isolierte positive und negative Tests; direkte Prozessgrenze. |
| CWE-22 / CWE-59 | Pfaddurchlauf / symbolische Links | Kanonische Wurzel, direkte reguläre Datei, Identitäts-/Typprüfung unmittelbar vor Wirkung; Link-/Race-Fälle. |
| CWE-78 / CWE-88 | OS-Befehle / Argumente | Keine Shell-Interpolation aus Fremdeingaben, argv-Reihenfolge und Optionszeichen testen. |
| CWE-200 / CWE-532 | Offenlegung / Protokollierung | Fehler und Vorschau redigieren; kein Prompt, Token, DB-/WAL-/SHM-Inhalt als Evidence. |
| CWE-362 / CWE-367 | Konkurrenz / Check-use-Rennen | Eigene exklusive Sperre, Identitätsprüfung und fail-closed bei nicht belegbarer nativer Sicherheit; kein Versprechen atomaren Rollbacks. |
| CWE-20 / CWE-754 | Eingabeprüfung / Ausnahmebehandlung | Strict ISO-Name, Statuskombinationen, Exitklassen und fehlende Belege explizit abweisen. |
| CWE-829 / CWE-494 | Fremde Komponenten / Downloads | Herkunft, Digest, Signatur wo vorhanden, negative Hash-Fälle und feste Version dokumentieren. |

Der CWE-Bezug ist eine zielgerichtete Schwächenliste für die aktuellen Daten- und Prozessgrenzen; sie behauptet keine Vollständigkeit der CWE Top 25. Für Python zählt `coverage.py --branch` nur tatsächlich gemessene Zweig-Outcomes je Modul. Für Bash und PowerShell zählt ein statisch reviewter Entscheidungsnenner mit ausgeführten positiven und negativen Outcomes; Zeilen-/Command-Coverage ist nur ergänzend. Q4 fordert mindestens 85 % je sicherheitskritischem Modul und 80 % logische Interfaces mit beiden Fallarten für alle beanspruchten Varianten. Fehlende Messung wird nicht als 0 oder als Pass umgedeutet. T045 ist Zwischenmessung, T053 finale Messung nach Code-Freeze.

Nichttriviale Änderungen erhalten didaktische Kommentare zu Schutzgrenze, Vorbedingung und Fehlerfall: besonders Retention-Dateiselektion, eigener Lock, Export-Identität, argv-Weitergabe und Feature-Evidence-Hashbindung. Kommentare dürfen keine Sicherheit behaupten, die der Code nicht erzwingt. Owner: Repository Maintainer; Reviewer: Security Review. Trigger: Code-/Katalogänderung oder neue Angriffsfläche.

## English

**Interim status 2026-10-31: Open.** This is the review method, not a measured pass. Bind source hashes, module decisions, logical interfaces and platform variants to executed cases. Apply SSDF 1.1 requirements/source protection, secure reuse/coding, code review and executable testing. Check path and link handling, command arguments, disclosure, races, input validation and downloaded components against the mapped CWE examples above. Python branch data and reviewed Bash/PowerShell outcome traces are different evidence types; line counts do not replace decision coverage. Keep missing modules, variants and native observations Open. Re-measure after every relevant code or catalog change before claiming the Q4 thresholds.

Three focused T040 tests passed on 2026-10-31, covering real `/bin/sh` stderr, capability classification, path redaction and a bounded timeout without host maintenance. This is regression evidence only. Host Python and the separate ARM64 image lack `coverage.py`; isolated offline resolution of `coverage==7.10.7` found no cached package. Of 88 public modes and critical TUI flows relevant to the 80% gate, 84 require at least one unavailable Windows or Ubuntu/WSL2 variant. At most four could be fully exercised on the available Mac; that is a theoretical ceiling, not observed passing coverage. No Python branch ratio, complete Shell/PowerShell outcome trace or interface ratio is claimed. T041–T046, T053 and G004-04 remain Open.

Two separate Codex subagents reviewed the T006/T007 catalogs on 2026-10-31. Their corrected inventories are ready as T012 inputs: 106 source paths, 48 nested code regions, 81 public modes, six internal boundaries and seven critical TUI flows. Decision counts are provisional; executed cases, coverage thresholds and native behavior remain Open. Rebind affected hashes and review after source changes.

After the US1/US2 source edits, two independent reviewers checked all 106
source hashes, 5,394 provisional decision sites and 48 nested regions, plus
all 94 unique interface IDs (81 public, six internal, seven TUI). The catalog
was corrected for two TUI flow sources and `-Engine`, then passed re-review.
Observed outcomes are still empty; Q4 coverage is not measured.
After the Dockerfile-ARG-validator correction, an independent delta review
passed all 106 current hashes, 48 nested regions, 5,395 provisional decision
sites and 11,313 candidate outcomes. The affected source hash was rebound;
observed outcomes remain zero.

## Mac-A-Teilmessung vom 02.11.2026 / Mac-A partial measurement on 2026-11-02

DE: Der Stand vom 31. Oktober oben bleibt historisch. Nach erneuerten
Quellenbindungen und unabhaengigem Ready wurde coverage.py 7.17.0 in einem
eigenen temporaeren CPython-3.15.2-venv mit geprueftem ARM64-Wheel bereitgestellt.
169 Tests mit zehn Skips bestanden; nur die gezielte Pin-/Patcher-Ergaenzung
mit acht Tests wurde danach ausgefuehrt. Finale Daten: 177 Testmethoden,
167 ausgefuehrt, zehn Skips, unveraenderte Produktquellen und Grenzwerte.

DE: [Bericht und Grenzen](mac-a-coverage-2026-11-02.md) sowie
[hashgebundene Messdatenuebersicht](mac-a-coverage-2026-11-02.json) zeigen
vier numerische Dateiquoten ab 85 %: Dockerfile-ARG-Validator 100 %, Home-
Baseline-Validator 86,36 %, Audit-Retention 96 %, Spec-Kit-Patcher 100 %.
Sechs weitere Python-Dateien liegen darunter. Diese Dateiquoten beweisen
weder die vollstaendige Zuordnung der 48 eingebetteten Bereiche noch
Bash-/PowerShell-Entscheidungsabdeckung oder alle Interfacevarianten.
Insbesondere ist die Patcher-Dateiquote keine Quote ihres injizierten Codes.
Der vollstaendige 106-Dateien-/Interface-Nenner bleibt erhalten; T041-T046,
T053 und G004-04 bleiben als Gesamtaufgaben Open. Keine Coverage-Senkung,
kein finaler Freeze, keine Plattform-/Human-Abnahme.

DE: Owner der weiteren Messluecken: Maintainer/Security Review. Follow-up:
fehlende Zweige der sechs Module, Inline-/Kindprozesse und Shell-/PWS-
Outcomes mit sicheren Fixtures bearbeiten. Trigger: vor T053 und bei
Quell-/Test-/Katalogaenderung. Windows/WSL2 erhalten getrennte Auftraege
nach der [vorbereiteten Uebergabe](coverage-platform-handoff.md).

EN: Preserve the historical 31 October record above. After renewed bindings
and independent Ready, an owned temporary CPython 3.15.2 environment used
the SHA-verified ARM64 coverage.py 7.17.0 wheel. Baseline 169 tests with ten
skips passed; only eight targeted pin/patcher tests followed. Final data
cover 177 test methods, 167 executed and ten skipped, with unchanged product
sources and thresholds. The linked report/JSON bind actual inputs and limits.

EN: Four named file ratios reach 85%: ARG validator 100%, baseline validator
86.36%, retention 96%, patcher 100%. Six Python files remain below threshold.
File ratios do not prove 48 nested programs, shell/PowerShell decisions or
all interface variants; the patcher ratio does not measure injected code.
Preserve all scope and leave complete T041-T046/T053/G004-04 Open. No lower
threshold, freeze or platform/human acceptance. Maintainer/Security Review
owns safe missing-branch/child/shell fixtures before T053 and after source,
test or catalog changes; separate Windows/WSL2 work follows the linked handoff.

## Gezielte Fortsetzung / Targeted Continuation

DE: Die obige erste Messung bleibt historischer Zwischenstand. Der
[Fortsetzungsbericht](mac-a-coverage-continuation-2026-11-02.md) mit
[aktueller Messbindung](mac-a-coverage-continuation-2026-11-02.json) ergaenzt
28 erfolgreiche Testmethoden ohne Skips, nur isolierte neue Faelle. Gleiche
106 Produktquellen/Konfiguration: 205 Methoden im kombinierten Bestand,
195 ausgefuehrt und zehn historische Skips, nicht 205 frische Ausfuehrungen.
Linux-Maintenance 139/150 (92,67 %), Worker 56/58 (96,55 %), Kontext 87/90
(96,67 %): jetzt sieben von zehn numerischen Dateiquoten ab 85 %.
Fleet/Hardening-Kern/Storage bleiben darunter. Der Modulkatalog verweist auf
Teilmessungen, der Interfacekatalog bleibt unveraendert. Nenner/Outcomes
werden nicht geaendert. 52 native
Shell-/PWS-Wrapperaufrufe gegen aufzeichnenden Fake-Kern sind Adapterbelege,
keine komplette Interface-/Windows-Abnahme. T041-T046/T053/G004-04 Open;
85/80/100 und alle Plattform-/Human-Grenzen unveraendert. Maintainer/Security
Review bearbeitet verbleibende Python-/Nested-/Shell-/Kernluecken vor T053;
Trigger Quell-/Test-/Katalogwechsel. Keine Builds oder Containeraktionen.

EN: The earlier measurement remains historical. The linked continuation adds
28 passing methods without skips using isolated fixtures. Identical 106
product hashes/configuration yield 205 combined methods, 195 executed and ten
historical skips, not 205 fresh executions. Linux maintenance reaches 139/150
(92.67%), worker 56/58 (96.55%), context 87/90 (96.67%): seven named files
reach 85%. Fleet/hardening/storage still do not. The module catalog links
partial measurements; interface catalog, denominators and outcomes stay unchanged.
Fifty-two native shell/PowerShell
wrapper invocations use a recording fake core: adapter proof, not complete
interface/Windows acceptance. Keep T041-T046/T053/G004-04 Open and 85/80/100
unchanged. Maintainer/Security Review owns remaining Python/nested/shell/core
gaps before T053, reevaluated on source/test/catalog change. No build/runtime.

## Zweite gezielte Runde / Second Targeted Round

DE: Nach ae2b552, ohne Produktquellaenderung, weitere 44 neue Methoden
erfolgreich, null Skips. [Neuer Bericht](mac-a-coverage-next-2026-11-02.md)
und [aktuelle Messbindung](mac-a-coverage-next-2026-11-02.json): Hardening
376/432 (87,04 %), Storage 292/336 (86,90 %), Fleet 276/1274 (21,66 %).
Jetzt neun von zehn numerischen Dateiquoten mindestens 85 %. Identische
106 Produktquellhashes/Konfiguration geprueft; kombinierter Bestand 249
Methoden, 239 ausgefuehrt, zehn historische Skips, keine frische Vollsuite.
Drei sourcegebundene Literalprogramme in isolierten Kindprozessen und vier
native Bash-/PWS-Vorschauen mit echtem Kern ausgefuehrt; keine Podmanaktion.
Literal-Ausfuehrung ist keine vollstaendige Branchquote, Mac-PWS kein Windows.
Alle 106/96/48/94-Nenner bleiben. T041-T046/T053 und G004-04 bleiben Open,
52/80 Checkboxen, keine Grenzwertsenkung. Maintainer/Security Review:
998 fehlende Fleet-Outcomes, Inline-/Import-/Kindprozesszuordnung sowie
komplette Shell-/Interfacefaelle vor T053; Trigger Quell-/Test-/Katalogwechsel.

EN: After ae2b552 with unchanged product sources, 44 new methods passed
without skips. The linked current report binds hardening 376/432 (87.04%),
storage 292/336 (86.90%) and fleet 276/1274 (21.66%): nine of ten file ratios
reach 85%. Verified identical 106 source hashes/configuration; aggregate
249 methods, 239 executed and ten historical skips, not a fresh full suite.
Three bound literal programs ran in isolated children; four native shell/
PowerShell previews used the real core without Podman. Neither literal
execution nor macOS PowerShell proves complete branch/Windows coverage.
Preserve all denominators, thresholds and 52/80 checkboxes. T041-T046/T053/
G004-04 remain Open. Maintainer/Security Review owns 998 remaining fleet
outcomes, nested/import/child attribution and complete shell/interface cases
before T053; reevaluate on source/test/catalog changes.

## Assurance-Vertrag und T053-Zwischenmessung / Assurance Contract and T053 Interim Measurement — 2026-12-07

### Deutsch

**T053 und G004-04 bleiben Open.** Geprüfte Quellbasis
`3e452f7935fd403ba351f978163bbf3845089f16` mit dokumentarischer Arbeitsfassungsänderung.
Messumgebung macOS/ARM64, CPython 3.11.14, coverage.py 7.10.7.
Q2 plus Feature-004-Fixtures erfassten 306 Tests: 296 bestanden,
zehn übersprungen (zwei Linux-Swiftly-Fälle, sieben Level-0-Integrationen
und die separat erfolgreiche Assurance-Matrix). Exit 0.
Die Assurance-Suite bestand mit 47 geänderten Metadaten-Negativfällen je
Shell, historischen und narrativen Positivfällen sowie Vertragstests.
Alle 19 Roh- und LF-Bindungen sind aktuell. Die Bash- und PowerShell-Gate-
Einstiege geben mit einem synthetischen Open-Dokument wie erwartet Exit 3
aus; das belegt ausschließlich Vertragsverhalten.

Der Abgleich fand 25 abweichende oder fehlende Pfade im
106er-Modulkatalog. Im Interface-Katalog weichen 16 verschiedene
Quellpfade in 33 der 94 Einträge ab. Der historische
Renovate-Checker fehlt. Git weist `scripts/check-toolchain-pins.py`
als überarbeiteten Nachfolger aus (`9f663ef`); vor der Neubindung
sind Aufrufvertrag, Positiv-/Negativfälle und Abdeckung neu zu prüfen.
Die Bestandskataloge behalten ihre vorläufigen Nenner. Die aktuelle
Quellzuordnung für alle Einträge liegt als `catalogue-audit.json` vor.

| Python-Modul / Python module | Gemessene Zweige / Measured branches |
| --- | ---: |
| `scripts/check-dockerfile-arg-renovate.py` | Open |
| `scripts/check-home-baseline-lock.py` | 10/22 (45.45 %) |
| `scripts/lib/agentic_workspace_fleet.py` | 250/1372 (18.22 %) |
| `scripts/lib/audit_retention.py` | 47/50 (94.00 %) |
| `scripts/lib/linux-maintenance-hardening.py` | 128/168 (76.19 %) |
| `scripts/lib/maintenance_container_worker.py` | 56/58 (96.55 %) |
| `scripts/lib/maintenance_execution_context.py` | 87/90 (96.67 %) |
| `scripts/lib/secure_development_hardening.py` | 365/432 (84.49 %) |
| `scripts/lib/workspace_storage_maintenance.py` | 293/342 (85.67 %) |
| `spec-kit/patch-specify-cli.py` | 13/14 (92.86 %) |
| `scripts/check-toolchain-pins.py` (Ersatzkandidat / proposed successor) | 51/84 (60.71 %) |

Die Zusatzmessung erfasste beide tatsächlich gestarteten Pin-Prüfskripte
auf demselben Quellstand. Für 52 Shell- und 44
PowerShell-Module fehlt ein vollständiges gemessenes Entscheidungsregister.
Prozessgrenzen, eingebettete Programme und native Windows-/WSL2-Varianten
sind nur teilweise oder nicht erfasst. Eine belastbare Quote für die
Interfaces mit beiden Fallarten liegt nicht vor. Die Grenzwerte 85/80/100
und die 52/80 Aufgabenmarkierungen bleiben erhalten.

Die neun Pflichtbelege für das bestehende ARM64-Image bleiben Open.
Die vorhandene SBOM ist erneut inhaltsgleich verifiziert. Ihr fehlen
weiterhin die vollständige Image-ID, der Digest und die Quellbindung.
Der heutige Dockerfile verwendet andere .NET-Basis-Digests. Vor T058
sind die Kataloge fachlich neu zu binden, die offenen Q4-Pflichtfälle
zu schließen und die Kandidatenwahl am bestätigten Stand festzuhalten.
Kein Image-Build, keine Sandbox-Laufzeittests und keine Baseline-Freigabe
in dieser Sitzung. Position 8 bleibt Blocked.

### English

**T053 and G004-04 remain Open.** The source base above and its local
documentation overlay were checked on macOS/ARM64 with CPython 3.11.14
and coverage.py 7.10.7. Q2 plus Feature 004 fixtures collected 306 tests.
296 passed and ten were skipped (two Linux Swiftly cases, seven Level 0
integrations and the separately passing Assurance matrix). Exit 0.
Assurance passed 47 active-metadata negative cases per shell, historical
and narrative positive cases and contract checks. All 19 raw and LF
bindings are current. Bash and PowerShell both blocked a synthetic Open
evidence document as expected.

The catalogue audit found 25 changed or missing source paths
in the 106-module inventory and 16 distinct changed paths
across 33 of 94 interface entries. The proposed replacement
for the removed Renovate checker is identified above. It needs a reviewed
call contract and case mapping before rebinding. The module table includes
two additional measured pin checker invocations on the same sources.
Full shell/PowerShell decision and native variant evidence is missing.
No interface coverage ratio or final freeze is established. Thresholds
and task dispositions remain in force.

The nine existing ARM64 evidence items remain Open. The existing SBOM
matches its recorded hash. Full image and provenance binding remain Open.
Current .NET base digests differ. Review the catalogues and close Q4 gaps
before T058, then confirm the candidate. No sandbox build, runtime tests or
baseline approval took place. Position 8 remains Blocked.

Dokumentationsauswirkung / Documentation impact: `UpdateRequired`.
NIST SSDF und CWE Top 25 bleiben die Grundlage. SBOM, VEX und Provenienz
gehören zur separaten, imagegebundenen Prüfung. / NIST SSDF and CWE Top 25
remain the baseline. SBOM, VEX and provenance belong to separate image-bound
verification.

### Ausführung und Revisionsbindung / Execution and Revision Binding

DE: `gitHead=ae2b552…` und das Reviewdatum 31. Oktober im Gate-Vertrag
gehören zur bisherigen Vertragsfreigabe. Die aktuellen Quellenhashes und
die Teilmessung beziehen sich auf `3e452f7…` mit der lokalen
Dokumentationsänderung. Die synthetische Prüfung bestätigt Struktur und
das Sperrverhalten. Der endgültige Revisionsstand bleibt offen.

EN: The gate contract retains the historical `gitHead=ae2b552…` and
31 October contract review date. Current source hashes and partial
measurement use `3e452f7…` with the local documentation overlay. The
synthetic check verifies structure and blocked behaviour. The final
revision remains open.

| Ausgeführter Befehl / Executed command | Exit |
| --- | ---: |
| `python3 -m coverage run --append --branch --source=scripts,spec-kit scripts/check-home-baseline-lock.py` | 0 |
| `python3 -m coverage run --append --branch --source=scripts,spec-kit scripts/check-toolchain-pins.py` | 0 |
| `python3 scripts/lib/secure_development_hardening.py validate-feature-004 --repo . --evidence .t053-contract-fixture.json` | 0 |
| `bash scripts/test-ade-sandbox-hardening.sh --feature-directory specs/004-container-hardening-followup --mode All --evidence .t053-contract-fixture.json` | 3 |
| `pwsh -NoLogo -NoProfile -File scripts/test-ade-sandbox-hardening.ps1 -FeatureDirectory specs/004-container-hardening-followup -Mode All -EvidencePath .t053-contract-fixture.json` | 3 |

### Temporäre Rohdaten / Temporary raw evidence

- `assurance-parity.log` · SHA-256 `4ccdf6be243918ae10b310873ce910ea8e895fc6b874512f42c6ae781e604511`
- `q2-q4.log` · SHA-256 `641ea51ce04130669b55241202f5ac7ead42821ef4883096aa4cbc571ff78e68`
- `python-coverage.json` · SHA-256 `3691ac451210352bd11faa922e8d2276fc7df23839377e915ce3ea7e0bda3545`
- `python-coverage-with-cli.json` · SHA-256 `63b16e6d4a5870ef6c822a287b767da32b9112ce61c122b6f88433470a6c405c`
- `gate-contract-core.log` · SHA-256 `33e1565f78c718aa55735fd2f12cc552d30dee78a8bc18c4dd76f4be45ee834d`
- `gate-bash.log` · SHA-256 `3db69ea54ce06b7bed2103686bb08585f3a085b0e2d2b319796f139e45eadffb`
- `gate-powershell.log` · SHA-256 `3db69ea54ce06b7bed2103686bb08585f3a085b0e2d2b319796f139e45eadffb`
- `catalogue-audit.json` · SHA-256 `382bd3100ba7b22d6e6aae35e9cda69aabfffc67aa168501f738b006bc53b4ce`

## T053-Nachmessung und Katalogabgleich / T053 Remeasurement and Catalogue Reconciliation — 2026-12-07

### Deutsch

**T053 und G004-04 bleiben Open.** Gemessen auf macOS/ARM64 an Quellbasis
`3e452f7935fd403ba351f978163bbf3845089f16` mit isolierten Tests und dem unten gebundenen Testpatch.
CPython 3.11.14 mit coverage.py 7.10.7 zeichnet Zweige im Testprozess und
in den erreichbaren Python-Kindprozessen auf. Die Q2/Q4-Suite sammelte
309 Tests, 299 bestanden und zehn wurden übersprungen (zwei nur auf Linux,
sieben Level-0-Integrationen, eine separat dokumentierte Assurance-Matrix).
Der anschließende Fleet-Fixture-Lauf bestand mit 14 Tests, darunter der neue
Test für den Zustand der Ziel-Checkouts. Beide Läufe hatten Exit 0.
Die kombinierte Messung enthält zusätzlich den erfolgreichen direkten
Aufruf des Pin-Checkers im isolierten Repository. Wiederholte Tests
zählen zur Abdeckung nur über ihre tatsächlich erfassten Zweig-Outcomes.

| Python-Modul / Python module | Gemessene Zweige / Measured branches |
| --- | ---: |
| `scripts/check-home-baseline-lock.py` | 19/22 (86.36 %) |
| `scripts/lib/linux-maintenance-hardening.py` | 151/168 (89.88 %) |
| `scripts/lib/secure_development_hardening.py` | 382/432 (88.43 %) |
| `scripts/check-toolchain-pins.py` | 80/84 (95.24 %) |
| `scripts/lib/agentic_workspace_fleet.py` | 285/1372 (20.77 %) |

Der Modul- und Interface-Katalog bindet jetzt `check-toolchain-pins.py`
als Nachfolger des historischen Renovate-Checkers. Positiv- und Negativfälle
wurden auf macOS ausgeführt. Die bisherigen Nenner von 106 Modulen und
94 Interface-Einträgen bleiben bestehen. Die verbleibenden 24 geänderten
Modulpfade und 32 betroffenen Interface-Einträge sind mit aktuellen und
vorherigen Hashes als `Open` protokolliert. Eine Hashabweichung braucht
eine fachliche Prüfung der Entscheidungsstellen und Varianten vor Neubindung.

Für das Fleet-Modul fehlen beim gemessenen Nenner 882 Zweig-Outcomes bis
85 %. Die vollständigen Entscheidungsnachweise für Bash und PowerShell
sowie die erforderlichen nativen Windows- und Ubuntu/WSL2-Varianten fehlen.
Der benutzte macOS-Host liefert dafür keine native Evidenz. Am Repository
waren keine selbstgehosteten Runner registriert. Die Interface-Quote mit
beiden Fallarten ist daher offen. T053 wurde nicht abgehakt. Der
ARM64-Build und die Sandbox-Laufzeittests bleiben bis T053 gesperrt.

### English

**T053 and G004-04 remain Open.** This macOS ARM64 run measured the source
base above and the isolated test patch bound below. CPython 3.11.14 and
coverage.py 7.10.7 instrumented the main test process and supported Python
children. The Q2/Q4 suite collected 309 tests. 299 passed and ten were
skipped as described above. The follow-up fleet fixture run passed all 14
tests, including the new target-checkout precondition test. The combined
coverage also includes the successful direct pin check on the same sources.
Coverage counts observed branch outcomes.

The catalogue now binds the pin checker as the reviewed successor of the
historical Renovate checker for the documented invocation. Positive and
negative observations are macOS-bound. The catalogues retain 106 modules
and 94 interfaces. The remaining 24 module paths and 32 interface entries
carry explicit pending source bindings. Changed decision sites and platform
variants still need review before being rebound. The fleet module needs 882
more outcomes at the measured denominator to reach 85 percent. Complete
Bash/PowerShell decision evidence and required native Windows/Ubuntu WSL2
observations are still open. No sandbox build, runtime tests or baseline
approval took place. Home Baseline position 8 remains Blocked.

Dokumentationsauswirkung / Documentation impact: `UpdateRequired`.
Prüfbasis / Review basis: NIST SSDF, CWE Top 25. Evidence for the image
remains separate from this source-level report.

### Rohdaten / Raw evidence

- `test-changes.patch` · SHA-256 `5f4b180d0ee7fac2e342fa7a9399c383bb333fe6993da942def6ebb65851722d`
- `full/unittest.log` · SHA-256 `bb94fc2d049dfad0a12eac519e8ba77f1b63343ac7551c2e2739b9ac16b812c5`
- `full/python-coverage.json` · SHA-256 `0556b1e6c3b6326dd00bb90454d4704167ec173ce6a993a00205843ecbdb69cd`
- `fleet/unittest.log` · SHA-256 `9757789de35f39aff8f61d096376fe0fd6466fd303f77d498f6b2f8150779d83`
- `pin-positive/validator.log` · SHA-256 `75e923622c18aa853f635d11c0709dca233232c09c33359f46b9d10b58826e28`
- `combined/python-coverage.json` · SHA-256 `ad3cb0a1c59e7088ea420370f53d9d3d212d2c665c913bb124532d11bf3c1ea9`

## 2026-12-18 · Q2/Q4 Zwischenstand / Interim results

**Offen.** Auf macOS ARM64 liefen die Q2-Tests und die neun
`test_feature004_*.py`-Module mit CPython 3.11.14 und coverage.py 7.10.7.
302 von 312 Tests bestanden, zehn wurden übersprungen. Die neuen
Fleet-Fixtures prüfen Profilabweichungen, ausgeschlossene Ziele, Sprachstatus
und ungültige Matrizen ohne externe Prozesse. Bei gleichbleibendem Nenner
fehlen dem Fleet-Modul 846 Zweigausgänge bis zur Schwelle von 85 %.

**Open.** On macOS ARM64 the Q2 suite and nine Feature 004 test modules ran
with CPython 3.11.14 and coverage.py 7.10.7. Of 312 tests, 302 passed and
ten were skipped. New fleet fixtures cover profile drift, excluded targets,
language status and invalid matrices without external processes. With the
same denominator the fleet module requires 846 more branch outcomes for 85%.

| Modul / Module | Erreicht / Total branches | Anteil / Share | Fehlend bis 85 % / Gap |
| --- | ---: | ---: | ---: |
| `scripts/check-home-baseline-lock.py` | 19 / 22 | 86.4 % | 0 |
| `scripts/check-toolchain-pins.py` | 79 / 84 | 94.0 % | 0 |
| `scripts/lib/agentic_workspace_fleet.py` | 329 / 1382 | 23.8 % | 846 |
| `scripts/lib/audit_retention.py` | 48 / 50 | 96.0 % | 0 |
| `scripts/lib/linux-maintenance-hardening.py` | 151 / 168 | 89.9 % | 0 |
| `scripts/lib/maintenance_container_worker.py` | 56 / 58 | 96.6 % | 0 |
| `scripts/lib/maintenance_execution_context.py` | 87 / 90 | 96.7 % | 0 |
| `scripts/lib/secure_development_hardening.py` | 382 / 432 | 88.4 % | 0 |
| `scripts/lib/workspace_storage_maintenance.py` | 295 / 342 | 86.3 % | 0 |
| `spec-kit/patch-specify-cli.py` | 14 / 14 | 100.0 % | 0 |

DE: Messung mit Branch- und Subprozessunterstützung. Die Auswertung zählt
nur die zehn physischen Python-Quellen im Arbeitsbaum. Temporäre Kopien,
Inline-Code und nicht zugeordnete Kindprozesse bleiben außerhalb der Quote.
29 Module und 38 Schnittstellen haben offene Quelländerungen gegenüber
dem früheren Katalog. Native Windows- und Ubuntu/WSL2-Nachweise, Shell-
Entscheidungen und die vollständige Schnittstellenquote bleiben offen.
Das Fleet-Wartungsimage ist kein Feature-004-Laufzeitnachweis.

EN: Branch and subprocess tracing were enabled. Only the ten physical Python
sources in the checkout count. Temporary copies, inline programs and
unattributed children remain outside these ratios. Changes to 29 modules
and 38 interfaces await review against the earlier catalog. Native Windows
and Ubuntu/WSL2 evidence, shell outcomes and the full interface ratio remain
open. The fleet maintenance image provides no Feature 004 runtime evidence.

- Quellbasis / Source base: `a388a080223311ef5f18860e979aba00e8765d45`
- Fleet-Fixture SHA-256: `8e401ae899931b5777b1d605643522e5675e190d72326cc44a9b5d05995faaf0`
- Testlog / Test log SHA-256: `9fce7412178c31784c4199ae405c763106fe0938b5c221fa1cd51afcae15d864`
- Coverage JSON SHA-256: `8211eb113c39db15ea9c022b4ab8db5787d378018ebe2b875331a44650dbf948`
- T041–T046, T053, G004-04: Open. NIST SSDF, CWE Top 25.
