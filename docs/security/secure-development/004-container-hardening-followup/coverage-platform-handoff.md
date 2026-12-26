# Abdeckung und Plattformübergabe / Coverage and platform handoff

## Nachtrag / Supplement · 26.12.2026 · `0bfd52b`

DE: Drei zusätzliche isolierte Tests bestanden. Für zwei weitere
macOS-Varianten liegen damit Positiv- und Negativfälle vor. Zusammen
mit dem früheren Stand sind es 88 von 89. Die Testdoppel zeigen
Argumente und Fehlerweitergabe. Sie prüfen keine realen Komponenten.
`scan-agent-secrets/Default` bleibt offen. Der frühere Messdatensatz
bleibt unverändert. T044 und die plattformübergreifende Quote sind offen.

EN: Three additional isolated tests passed. They add positive and negative
cases for two macOS variants, bringing the local total to 88 of 89.
Doubles verify arguments and error propagation only. No real components
were assessed. The remaining mode above, T044 and the cross-platform
threshold stay open. The earlier measurement file remains unchanged.

| Variante / Variant | Ausgeführter Test / Executed test | Beobachtung / Observation |
| --- | --- | --- |
| `analyze-sbom/Scan` | `BashPairs.test_explicit_sbom_summary_scan_and_preview` | Lokales Podman-Testdoppel mit Erfolg und Exit 3 / Local Podman double with success and exit 3 |
| `analyze-sbom/Scan` | `ExplicitSbomSelectionTests.test_both_analyzers_preserve_sbom_argument_and_fail_on_scanner_error` | Beide Shells behalten den Pfad und melden einen Fehler / Both shells preserve the path and signal failure |
| `invoke-psscriptanalyzer/Default` | `MacInterfaces.test_analyzer_propagates_finding` | Testmodul liefert leeres Ergebnis oder synthetische Warnung / Test module returns an empty result or synthetic warning |

## 26.12.2026 · Q4 · Mac C

DE: Der [aktuelle Zusatz](mac-c-measurement-2026-12-26.json) ordnet 86 von
89 ausdrücklich für macOS benannten Varianten mindestens ein positives und
ein negatives Beispiel zu. Offen sind `analyze-sbom/Scan`,
`invoke-psscriptanalyzer/Default` und `scan-agent-secrets/Default`.
Die reine Zusammenfassung las eine synthetische Komponente und lehnte die
fehlende Dateiangabe mit Exit 2 ab. Testdoppel für externe Werkzeuge belegen
nur die Übergabe. Die 21 .NET-Fälle aus `Feature004FlowTests` bestanden mit
lokalen, gesperrten Paketversionen. Sie prüfen unter anderem Ereignisse,
Abbruch und einfache Ausgabe. Der [Gesamtnenner](secure-coding-review.md)
umfasst weitere Plattformen. Keine Hochrechnung auf diese Plattformen.

EN: The current supplement maps positive and negative examples to 86 of 89
explicitly named macOS variants. The three analysis modes above remain
unmapped. Summary-only processing read one synthetic component and rejected
an omitted filename with exit 2. External tool doubles establish argument
handoff only. All 21 .NET cases in `Feature004FlowTests` passed using locked
local packages, including events, cancellation and plain output. The overall
denominator includes other platforms. No results transfer to them.

## Mac C · 2026-12-23 · T043 / T044 / T053

DE: Die [Messung](secure-coding-review.md) gilt für lokale Ergänzungen
auf Basis von `6e25a85`. Der Basiscommit allein enthält die neuen Tests
nicht. Vor der Übertragung denselben geprüften Stand für beide Zielsysteme
festlegen. Saubere Arbeitskopien mit LF-Zeilenenden und getrennte private
Ausgabeordner verwenden. Zuerst 124 Modul-, 200 Schnittstellen- und
22 Gate-Quellbindungen prüfen. Die Angaben vom November sind historisch.
Der portable Lauf braucht Python ab 3.11 und PowerShell 7. Prüfe je Fall
Original und instrumentierte Kopie, Prozessende, Hash und Plattform.
Fehlende native Prüfungen bleiben offen. Bei Abweichungen die Messung stoppen,
den betroffenen Quellstand abgleichen und neu messen.

EN: The measurement includes local changes on top of `6e25a85`. The base
alone lacks the new tests. Identify one reviewed revision for both systems
before transfer. Use clean LF checkouts and separate private output folders.
Verify the 124 module, 200 interface and 22 gate bindings first.
November figures are historical. The portable runner
requires Python 3.11 or newer and PowerShell 7. Compare original and traced
runs, process exit, digest and platform. Keep missing native checks open.
Stop on disagreement, reconcile sources and remeasure affected paths.

### Prüfmenge / Scope

| Gruppe / Group | Beide / Both | Nur Windows / Windows only | Nur WSL2 / WSL2 only | Ohne beide / Neither | Gesamt / Total |
|---|---:|---:|---:|---:|---:|
| Öffentlich und UI / Public and UI | 82 | 8 | 4 | 8 | 102 |
| Pflicht / Mandatory | 40 | 7 | 4 | 10 | 61 |

DE: Die Gruppen überschneiden sich. Im [Katalog](interface-catalog.json)
zuerst die 44 geänderten und 17 neuen IDs aus `sourceReconciliation`
auswählen. Die 61 Pflicht-IDs umfassen 50 öffentliche Modi, sechs UI-Abläufe
und fünf interne Grenzen. Dann die übrigen IDs prüfen. Pro ID die Liste
`platformVariants` abarbeiten. Nur vollständige Positiv- und Negativpaare
aller geforderten Varianten zählen. 82 der 102 öffentlichen Modi und
UI-Abläufe sowie alle 61 Pflicht-IDs sind erforderlich. „Ohne beide“
kann weitere Host- oder Containerprüfungen verlangen.

EN: The groups overlap. Start with the 44 changed and 17 new IDs in
`sourceReconciliation`. These 61 mandatory IDs cover 50 public modes,
six UI flows and five internal boundaries. Then check the remaining IDs.
Follow `platformVariants` for each ID. Count only complete positive and
negative pairs across all required variants. At least 82 of 102 public and
UI IDs and all 61 mandatory IDs must qualify. “Neither” can still require
other host or container tests.

### Offene Dateien und Varianten / Open files and variants

DE: Auf dem Host in PowerShell 7 ohne Profil aus der Repository-Wurzel
ausführen. Der folgende lesende Auszug nennt 75 offene Dateien und 111
Schnittstellen. `MissingTo85` ist die kleinste Zahl zusätzlicher Ausgänge
beim jetzigen Nenner. `Open` bedeutet, dass ein Nenner fehlt. `Mandatory`
markiert die 61 Pflicht-IDs. Bei abweichenden Zahlen zuerst Basis und
Kataloge prüfen. Der Auszug erteilt keine Freigabe.

EN: Run in PowerShell 7 without a profile at the host repository root.
This read-only query lists 75 open files and 111 interfaces. `MissingTo85`
is the minimum number of additional outcomes with the current denominator.
`Open` means the denominator is missing. `Mandatory` identifies the 61
required IDs. Check the base revision and catalogs if counts differ.
This query grants no approval.

~~~powershell
$directory = 'docs/security/secure-development/004-container-hardening-followup'
$modules = (Get-Content -Raw "$directory/coverage-modules.json" | ConvertFrom-Json).modules
$catalog = Get-Content -Raw "$directory/interface-catalog.json" | ConvertFrom-Json
$required = @($catalog.sourceReconciliation.changedInterfaceIds) +
            @($catalog.sourceReconciliation.newInterfaceIds)
$gaps = foreach ($module in $modules) {
    $count = $module.branchDenominator
    if ($count -eq 0 -or 100 * $module.observedCount -lt 85 * $count) {
        [pscustomobject]@{
            Path = $module.path
            Observed = $module.observedCount
            Possible = $count
            MissingTo85 = if ($count) {
                [int][math]::Ceiling(85 * $count / 100) - $module.observedCount
            } else { 'Open' }
        }
    }
}
$gaps | Sort-Object Path | Format-Table -Wrap
$catalog.interfaces | Sort-Object interfaceId | Select-Object interfaceId,
    @{Name='Mandatory'; Expression={ $_.interfaceId -in $required }},
    @{Name='Variants'; Expression={ $_.platformVariants -join ', ' }} | Format-Table -Wrap
~~~

DE: Auf Mac C sind weitere isolierte Fälle für Auditfehler, die Übergabe
an den Wartungskern, Versionsregeln und den Abbruch mehrstufiger Vorgänge
möglich. Für den Bash-Statistikstarter fehlen insbesondere WSL2-Pfade.
Bei `compress-wsl-vhdx.ps1` und `start-wsl-after-compaction.ps1` belegt
der Mac jeweils nur die Ablehnung auf dem falschen Host. Die drei Wrapper
ohne Nenner benötigen einen Methodenentscheid im Review. Keinen echten
Wartungs-, Komprimierungs- oder Löschvorgang aus dieser Liste ableiten.

EN: Mac C can add isolated cases for audit failures, maintenance dispatch,
version rules and cancellation of multi-stage operations. The statistics
wrapper still lacks WSL2 paths. The two WSL management scripts above
only demonstrated refusal on the wrong host. The three wrappers without
a denominator need a separate measurement decision. This list does not
authorize actual maintenance, compression or deletion.

### Ausführung / Execution

DE: Im Wurzelverzeichnis mit lokalem Git und den genannten Werkzeugen
ausführen. Der portable Lauf allein enthält keine Rendererfälle. Der eigene
Test prüft Render, CheckOnly und DryRun mit echtem Git im temporären
Repository. Windows verwendet den PowerShell-Einstieg. WSL2 verwendet
Bash und Linux-PowerShell ohne Windows-Interop. Deren gesonderte Prüfung
bleibt offen. Zwei Katalogtests, drei Bindungstests und ein Renderertest
müssen ohne Auslassung bestehen. Bei Fehlern zuerst Pins, Werkzeuge,
Zeilenenden und Plattform prüfen. Keine Prüfsumme ungeprüft ersetzen.

EN: Run at the repository root with local Git and the tools listed above.
The portable run excludes renderer cases. The separate test covers Render,
CheckOnly and DryRun using real Git in a temporary repository. Windows uses
PowerShell. WSL2 uses Bash and Linux PowerShell. Windows interop needs a
separate check. Expect two catalog tests, three binding tests and one
renderer test with no skips. On failure check pins, tools, line endings and
platform first. Review any digest change before replacing a pin.

**Windows-Host / Windows host** · PowerShell 7

~~~powershell
python -B -m unittest -v scripts.tests.test_feature004_catalog_bindings scripts.tests.test_feature004_interface_pairs.CatalogTests scripts.tests.test_feature004_renderer_native
python scripts/tests/test_feature004_powershell_outcomes.py --portable-report
~~~

**Ubuntu unter WSL2 / Ubuntu on WSL2** · Bash

~~~bash
python3 -B -m unittest -v scripts.tests.test_feature004_catalog_bindings scripts.tests.test_feature004_interface_pairs.CatalogTests scripts.tests.test_feature004_renderer_native
python3 scripts/tests/test_feature004_powershell_outcomes.py --portable-report
~~~

DE: Beide portablen Läufe müssen JSON auf der Standardausgabe liefern. Windows prüft
zusätzlich ACLs, Reparse Points, WinGet, VHDX und WSL-Start. Ubuntu prüft
Linux-Dateirechte, Symlinks und Prozessgrenzen im Linux-Dateisystem.
T060 und T061 führen ihre Terminal-, Image- und OpenCode-Web-Prüfungen getrennt aus.
Vor T068 Zähler, Varianten und Restpunkte konsolidieren.

EN: Both portable runs must emit JSON on standard output. Add Windows ACL, reparse
point, WinGet, VHDX and WSL startup cases. On Ubuntu add Linux permissions,
symlinks and process tests on the Linux filesystem. Perform terminal, image
and OpenCode Web checks separately under T060 and T061. Reconcile counts, variants
and gaps before T068.

## Historischer Auftrag vom 2. November / Historical instructions from November 2

**2026-12-23 · DE:** Alle folgenden IDE- und Attach-Anweisungen sind aufgehoben.
Für T060/T061 gilt die gesonderte [Web-Prüfung nach Q5](../../../../specs/004-container-hardening-followup/quickstart.md).
**EN:** All IDE and attachment instructions below are withdrawn.
Use the separate Q5 web checks for T060/T061.

## Deutsch

### Status und Ausfuehrungsgrenze

Stand: 2026-11-02. Dies ist ein vorbereiteter Arbeitsauftrag fuer T041-T046
und T059-T061, **keine** abgeschlossene T069-Uebergabe oder Plattformabnahme.
Der inspizierte Ausgangscommit ist
`e115fa863e754a83eff212c72f130f6f8543a988`.
Neue lokale Artefakte sind uncommittet. Ein finaler, transportierbarer
Pruefstand nach T053 ist noch nicht benannt. Diesen Ausgangscommit nicht
als finalen Code-Freeze oder als Nachweis der neuen Tests ausgeben.

Die Anforderungen bleiben unveraendert: mindestens 85 % Zweig-Outcomes
je sicherheitskritischem Modul, mindestens 80 % logische Interfaces mit
positiven und negativen Faellen fuer **alle** beanspruchten Varianten,
100 % der neuen/geaenderten Interfaces. Keine Mittelung verschiedener
Messverfahren und keine Verkleinerung des Nenners wegen fehlender Plattformen.
Eine Mac-Messung ist kein Windows-/WSL2- oder Runtime-Nachweis.

### Reihenfolge und Verantwortliche

1. Maintainer: erneuerte Intake-/Reviewbindungen und aktuelle Quellhashes
   pruefen. Nicht allein auf ein historisches Ready oder passende Zielhashes
   vertrauen; alle gebundenen Quellen muessen passen. Bei Drift stoppen.
2. Mac-A-Maintainer: isolierte Python-Messung und zulaessige native
   Bash-/PowerShell-Fixtures ausfuehren. Messluecken bei Inline-Code,
   isolierten Interpretern und Kindprozessen separat erfassen. Kein
   persoenliches HOME, keine globalen Wartungslaeufe, kein Containerzugriff.
3. Maintainer und unabhaengiger Reviewer: T045-Lueckenbericht auswerten,
   gezielte T046-Korrekturen pruefen und erst danach T053 abschliessen.
   Bis dahin bleiben Quoten und Freeze Open.
4. Repository Owner: den gleichen finalen Stand durch eine gesondert
   autorisierte Lieferung oder ein explizit geprueftes Patchpaket zugaenglich
   machen. Head plus Patchhash bindet uncommittierte Eingaben; ein Git-SHA
   allein bezeichnet sie nicht. Kein Commit/Push durch diesen Auftrag.
5. Windows Platform Review und Ubuntu/WSL2 Platform Review: getrennte
   Laufzeiten und eigene Nachweise fuer denselben finalen Stand erstellen.
   Ein physischer Windows-Rechner fuer beide Pfade ist erlaubt.
6. Unabhaengiger Gesamt-Review: erst T068 bewertet das vollstaendige Paket.
   Rechts-, Provider-, Lizenz-, Usability- und A11Y-Entscheidungen bleiben
   getrennte menschliche Aufgaben.

### Mac-A-Messung

Host: macOS/ARM64, Repository-Wurzel. Die Messumgebung ist ein eigener
Temp-Pfad; keine globale Paketinstallation. Die Toolversion, Python-Version,
Wheel-SHA-256, Messkonfiguration, zehn Python-Quellhashes und Testdateihashes
werden im Messbericht gebunden. Coverage-Patch fuer Subprozesse ist
eingeschaltet, macht aber einen isolierten fremden Interpreter ohne
Messmodul nicht automatisch messbar.

Die Konfiguration liegt in
`scripts/tests/fixtures/hardening-followup/coverage-mac-a.ini`.
Der Ergebnisbericht unterscheidet je Datei
`covered_branches / num_branches`, fehlende Module und nicht zuordenbare
eingebettete Programme. Shell-/PowerShell-Zeilen, erfolgreiche Unittests und
ein Datei-Inventar sind keine gemessene Entscheidungsabdeckung.
Das vollstaendige Inventar mit 106 Dateien bleibt erhalten.

Reproduktion: ein eigenes temporaeres venv mit der im Messbericht
gebundenen Version vorbereiten, den dort angegebenen vollstaendigen argv
verwenden und HOME, Caches, Coverage-Daten sowie Git-Konfiguration auf eigene
synthetische Testorte begrenzen. Keine vorhandene Coverage-Datei fremder
Revisionen kombinieren. Bei fehlenden Werkzeugen oder unerwartetem Timeout
stoppen und den Fehler dokumentieren; keine stillen Installationen,
zusaetzlichen Launcher oder hoeheren Timeouts.

### Windows-Host: T060

Runner: `Windows-Host-PowerShell7-Podman`.
Voraussetzungen: eigener Checkout/Fork oder institutionelles Repo,
PowerShell 7, benoetigte native Testwerkzeuge, Windows-Podman-Machine,
VS Code Desktop und Dev Containers. Fehlende Werkzeuge nicht automatisch
installieren, keine Admin-Rechte oder Provider-Anmeldung voraussetzen.

Nach Quellenfreigabe auf dem **Windows-Host**, PowerShell 7,
aus der Repo-Wurzel, zuerst nur lesen:

```powershell
$PSVersionTable.PSVersion
git rev-parse HEAD
git status --porcelain=v1 --untracked-files=all
podman machine list --format json
podman info --format '{{.Host.Arch}} {{.Host.Security.Rootless}}'
```

Erwartung: vereinbarter finaler Head und exakt erklaerter Arbeitsbaum;
eigene Windows-Podman-Machine mit `amd64`, Rootless-Status pruefbar.
Kein laufender persoenlicher Container darf als Testfixture dienen.
Bei unerwartetem Head, fehlender Verbindung oder abweichender Architektur
stoppen; kein Machine-Reset oder automatischer Fallback.

Nur nach gesonderter Runtime-Autoritaet einen eigenen nativen
`linux/amd64`-Kandidaten bauen und Default/Read-only mit isolierten
Compose-Projekten pruefen. Die persoenliche `.env` und reale Mounts/Volumes
nicht wiederverwenden. Q5 im Feature-Quickstart beschreibt die Grenzen;
die dortigen ARM64-Beispiele sind keine unveraenderten Windows-Befehle.
Der Windows-Operator muss die native Befehlsfolge vor Ausfuehrung reviewen.
Beobachteten VS-Code-Attach und eine synthetische Dateioperation protokollieren;
installierte Erweiterungen allein genuegen nicht.

### Ubuntu unter WSL2: T061

Runner: `Ubuntu-WSL2-Bash-rootless-Podman`.
Voraussetzungen: eigener Checkout im Linux-Dateisystem, normaler Benutzer,
eigener direkt lokaler rootless Podman, Bash und PowerShell 7; VS Code ueber
Remote WSL und Dev Containers. Kein separater nativer Linux-Rechner gefordert.
Die Windows-Podman-Machine ist kein Ersatz fuer diesen eigenen Runtimepfad.

Nach Quellenfreigabe **in Ubuntu/WSL2**, Bash, aus der Repo-Wurzel lesen:

```bash
uname -a
id -u
pwd -P
git rev-parse HEAD
git status --porcelain=v1 --untracked-files=all
podman info --format '{{.Host.Arch}} {{.Host.Security.Rootless}}'
pwsh -NoProfile -Command '$PSVersionTable.PSVersion.ToString()'
```

Erwartung: gleicher finaler Git-Stand, Linux-Dateisystem statt `/mnt/c`,
UID ungleich 0, `amd64` und Rootless `true`. Zusaetzlich den tatsaechlich
verwendeten lokalen Podman-Endpunkt pruefen; ein Remote-Endpunkt zur
Windows-Machine erfuellt T061 nicht. Bei Abweichung stoppen und als
Open/Blocked dokumentieren, nicht auf rootful oder einen anderen Runner
ausweichen.

Auch hier erst nach Runtime-Autoritaet eigener Build, eigene Image-ID,
synthetische Compose-Daten und beobachteter Remote-WSL-/Dev-Containers-Attach.
Windows-Ergebnisse weder kopieren noch als WSL2-Ausfuehrung zaehlen.

### Nachweis je Fall und Fehlerhilfe

Pro Runner und Fall erfassen: finaler Head, optionaler Patchhash,
Eingabe-/Konfigurations-/Testhashes, echte UTC-Zeit, Shell/OS/Architektur,
argv und Ausfuehrungsort, Exitcode, erwartet/beobachtet, positive/negative
Fallart, Interface-ID/Variante, temporaerer Rohlog-Hash und Grenzen.
Runtimefaelle benoetigen zusaetzlich Image-ID, Build-Eingaben, Rootless-/
Non-root-/Capabilities-/Port-/Schreibgrenzen und beobachteten IDE-Zugriff.
Private Pfade redigieren; keine Tokens, Datenbank-, Prompt- oder Antwortinhalte.

Ergebnisort: `platform-windows.md` bzw. `platform-wsl2.md` in diesem
Verzeichnis. Coverage-Outcomes nur nach zuordenbarer echter Ausfuehrung
in den gemeinsamen Katalog uebernehmen. Skips und fehlende Varianten
bleiben im Nenner und werden mit Owner, Follow-up und Trigger gefuehrt.

- Open Q4: Owner Maintainer/Security Review; Follow-up Quellen und
  Messluecken schliessen; Trigger neuer Messlauf, Quell-/Test-/Katalogwechsel.
- Open Windows: Owner Windows Platform Review; Follow-up separater
  T060-Lauf; Trigger verfuegbarer Runner und finaler T053-Stand.
- Open WSL2: Owner Ubuntu/WSL2 Platform Review; Follow-up eigener rootless
  T061-Lauf; Trigger verfuegbarer Runner und finaler T053-Stand.
- Open Transfer: Owner Repository Owner; Follow-up finalen Stand gesondert
  bereitstellen; Trigger autorisierte Lieferung oder geprueftes Patchpaket.

Frist aller Plattformnachweise: vor jeweiligem Plattform-/Unterstuetzungsclaim.
Keine Sperren fremd entsperren, keine Auditfehler umgehen, keine
Volume-Loeschoption als normalen Stopp verwenden. Bei unerwartetem Fehler
Rohbeleg sichern, den betroffenen Schritt stoppen und an den Owner geben.
Aufraeumen nur eindeutig eigener Testressourcen nach Befundsicherung,
ohne globales Prune oder Neustart der Lernumgebung.

## English

### Status and limits

Dated 2026-11-02. This prepares T041-T046 and T059-T061, not completed T069
handoff or platform acceptance. The inspected base commit is recorded above.
Local additions are uncommitted; no final transportable T053 revision is
designated. Do not label that base SHA as a final freeze or proof of new tests.

Keep at least 85% branch outcomes per critical module, 80% logical interfaces
with both case types for every claimed variant, and both case types for every
changed interface. Do not average unlike metrics or remove missing platforms
from the denominator. Mac execution proves neither Windows/WSL2 nor runtime.

### Order and owners

The maintainer first verifies current receipt, source and independent review
bindings, stopping on drift. The Mac-A maintainer then runs isolated Python
measurement and permitted native Bash/PowerShell fixtures, explicitly retaining
embedded/child/isolated-interpreter gaps. Never use personal HOME, global
maintenance or the live container as fixtures. Review T045 gaps, make targeted
T046 corrections and complete T053 only after final measurement.

The repository owner must separately authorize delivery of the final revision
or an explicitly reviewed patch package. A Git SHA alone does not identify
uncommitted changes. This request performs no commit/push. Windows and WSL2
reviewers use the same final inputs but distinct runtimes and evidence; one
physical Windows computer is sufficient. T068 and all human legal, provider,
rights, accessibility and usability decisions remain separate.

### Mac measurement

Use a disposable macOS ARM64 environment and bind Python/tool versions, wheel
SHA-256, measurement configuration and all ten Python/test source hashes.
The configuration path above is authoritative for this slice. Enabling
subprocess patching does not measure an unrelated isolated interpreter without
the tool. Report per-file covered/total branches, absent modules and unattributed
embedded code. Shell/PowerShell lines, passing tests and file inventories are
not decision coverage. Preserve the full 106-file scope.

Reproduce using an owned temporary venv and the report's complete argv, with
synthetic HOME, caches, coverage data and Git configuration. Never combine
different revisions. Missing tools/timeouts block; no silent installation,
extra launchers or larger timeout budgets.

### Windows and WSL2

Use the separate runner names and read-only command blocks above, in their
stated native shells and repository roots, only after input approval.
Windows requires PowerShell 7, its Podman Machine, native AMD64 tooling,
VS Code Desktop/Dev Containers and an owned checkout. WSL2 requires its own
Linux-filesystem checkout, nonzero UID, Bash/PowerShell 7 and direct local
rootless Podman on AMD64, not the Windows remote machine. Verify the actual
endpoint as well as the reported architecture/rootless status. Missing
prerequisites or wrong inputs stop the path without automatic installs,
elevation, resets or rootful fallback. Native Linux hardware is not required.

Only separately authorized runtime work may build candidates and exercise
default/read-only Compose with owned synthetic data/volumes and observed
editor attachment. Never reuse personal env files or the learner service.
Q5 describes safety limits, not a ready-to-run unchanged ARM64 command set for
Windows. The native operator must review its command sequence first.
An installed extension is not observed attachment. Windows results cannot be
copied as WSL2 results.

### Evidence, recovery and open work

For each runner/case record final head/patch, input/config/test hashes, UTC
time, OS/shell/architecture, argv/location, actual exit and expected/observed
result, positive/negative case, interface/variant, raw-log hash and limitations.
Runtime evidence additionally binds image/build inputs, rootless/non-root,
capabilities, ports, write boundaries and observed IDE access. Redact private
paths; never export confidential contents. Keep native evidence in the two
platform documents named above, adding catalog outcomes only after actual
attributable execution. Skips remain in the denominator.

Open Q4 belongs to Maintainer/Security Review and reopens on source/test/catalog
changes. Windows and WSL2 reviewers own separate T060/T061 runs after final
T053 inputs and runner availability. The repository owner separately owns
transfer authority. Platform evidence is due before the respective support
claim. Stop unexpected failures, retain raw evidence and contact the owner;
never unlock foreign locks or bypass audit failures. Preserve volumes on
normal shutdown and clean only inventoried own test resources, not global
storage or the learner service.
