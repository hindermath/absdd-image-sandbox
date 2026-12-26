# Dokumentationsprüfung / Documentation review · 26.12.2026

## Lokaler Stand / Local status · 26.12.2026 · `0bfd52b`

DE: T073 bleibt teilweise offen. Die Prüfung des vorgemerkten Lieferumfangs
bestand für 41 Dateien ohne Ausnahme. Der Baum
`d1a48acb79d3766c74500b71ca0ac6f8780f5f16` entspricht dem Commit.
Der reguläre Hook prüfte die Lernendendokumentation und führte Gitleaks aus.
Beide Prüfungen bestanden. Nicht betroffene Hook-Einträge wurden übersprungen.
Die ausgeschlossenen Testfälle und der endgültige Lieferumfang bleiben offen.
Die statische Compose-Prüfung bestand. T074 wurde für diesen Commit
aktualisiert. Bash und PowerShell bestätigten 792045 Textzeilen und
119 Aktivtage. Der folgende Übergabenachtrag liegt außerhalb dieses Stands.

EN: T073 remains partial. The staged set of 41 files passed validation
without exceptions. The tree above matches the commit. The regular hook
passed learner documentation and Gitleaks checks. Unrelated hooks were
skipped. Excluded tests and the final delivery set remain open. Static
Compose validation passed. T074 was refreshed for this commit. Bash and
PowerShell confirmed 792045 text lines and 119 active days. The subsequent
handoff supplement is outside that snapshot.

## Deutsch

T072 · CHG001 · [UpdateRequired](../../../documentation-impact/004-container-hardening-followup.json).
Die Betreuung und die Repository-Pflege verantworten den Stand. Der
[Lernendenindex](../../../fuer-lernende/README.md) führt über
[Sandbox-Zugang](../../../fuer-lernende/vscode-dev-containers.md) hierher.
Der [Betriebsindex](../../../betrieb/README.md) verlinkt diese Seite direkt.
Maßgeblich sind [Prüfschritte](../../../../specs/004-container-hardening-followup/quickstart.md),
[Plattformbelege](platform-parity.md) und die [Übergabe](handoff.md).
Frühere Ergebnisse gelten für das dort genannte Image.

Lernende ab dem ersten Jahr fragen bei fehlender Anmeldung die Betreuung.
Ein Host ist der Rechner, auf dem Podman läuft. Ein Port ist ein nummerierter
Netzwerkzugang. Beim Offline-Test bleibt er für den Host geschlossen.
Für die Betreuung prüft Compose den Aufbau aus den Konfigurationsdateien.
Im Repository auf dem Host mit PowerShell 7 und installiertem
`podman-compose` ausführen. Die virtuelle Maschine darf dabei ausgeschaltet sein.

~~~powershell
podman-compose config > $null
$LASTEXITCODE
~~~

Bei 0 lässt sich die Konfiguration lesen. Bei Fehlern zuerst das Arbeitsverzeichnis
und die installierte Compose-Version prüfen. Keine Konfigurationswerte teilen,
keinen Port öffnen und keinen laufenden Dienst ersetzen. Dieser Test prüft
weder Anmeldung noch Betrieb. [Zugänglichkeit](../../../accessibility/004-container-hardening-followup.md)
und [betreute Erstnutzung](learner-usability-review.md) bleiben offen.

Die Texte stehen zweisprachig im Repository. Ziel ist B2. Die Änderung
verteilt keine Laufzeitdatei ins persönliche Verzeichnis. Bei einer künftigen
Verteilung über Home ist die Entscheidung vorab neu zu prüfen.

## English

The single CHG001 decision above covers the existing learner access path and
the direct operations index link. Instructors and maintainers own the text.
The quickstart, platform evidence and handoff are authoritative. Historical
results apply only to the stated image.

First-year learners should ask their instructor if login is unavailable.
The host is the computer running Podman. A port is a numbered network
endpoint. Offline testing publishes none. For instructors, Compose reads
the configuration files. Run the PowerShell 7 example above from the host
repository root with `podman-compose` installed. The VM may remain off.
Exit 0 means the configuration can be read. On failure check the current
directory and Compose version. Do not share settings, publish ports or
replace a running service. Login and runtime require separate checks.
Accessibility and supervised first use remain open.

German precedes English in this repository documentation. B2 is the target.
No runtime file goes to a personal home directory. Reassess before any
future Home distribution.

## T073 · Technische Prüfungen / Technical checks

[Messung und Auslassungen / Measurement and exclusions](secure-coding-review.md) ·
[Regelabgleich / Shared rules](agent-parity-review.md).

DE: Auf Mac C bestanden neun Paritäts- und zwölf Lernenden-Tests, beide
Validatoren für CHG001 und zehn Bash-Vertragsfälle. Compose las die
Konfiguration ohne Ausgabe von Umgebungswerten. Lychee prüfte offline
die Feature-Spezifikation und die hier verlinkten aktiven Nachweispfade.
Keine lokalen Linkfehler. Externe Ziele blieben ungeprüft. Pre-Commit,
Secret-Prüfung und weitere Scans entfielen auf Wunsch. T073 bleibt offen.

EN: On Mac C nine parity tests, twelve learner tests, both CHG001 validators
and ten Bash contract cases passed. Compose read the configuration without
printing environment values. Offline Lychee found no local link errors in
the feature specification and selected active evidence paths. External
targets remain unchecked. Pre-commit, secret checks and further scans were
excluded by request. T073 remains open.

## T074 · Profil 2 / Profile 2

DE: Beide Statistikskripte melden im sauberen Stand `9d63f04` CURRENT
für die Quelle `b98740fb36b0` mit 789719 Textzeilen und 118 Aktivtagen.
Mit den neuen lokalen Änderungen melden beide DRIFT. Beim nächsten
autorisierten Lieferstand die aktive Statistik aus einem sauberen Stand
aktualisieren. Keine Änderung der Basis 80, der Methodik oder der
Pilot-Historie. Die Zahlen messen keine Arbeitszeit.

EN: Both statistics checks report CURRENT for source `b98740fb36b0`
in the clean `9d63f04` checkout with 789719 text lines and 118 active
days. Both report DRIFT with the local edits. Refresh the active statistics
from a clean revision at the next authorised delivery. The baseline of 80,
method and frozen pilot remain unchanged. The counts do not measure time.
