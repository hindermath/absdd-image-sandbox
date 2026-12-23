# Sicherheitspraktiken und Schulungsangebot / Security practices and training offer

T030 · 2026-12-23 · Git `6e25a85` · CL-01-08 · G10 · FR-012 · SC-006

## Deutsch

Das OWASP Software Assurance Maturity Model (SAMM) v2 hilft, die Arbeit
an sicherer Software zu verbessern. Diese begrenzte Bestandsaufnahme nutzt
[CL-01-08](../../../secure-development/checklisten/CL_01_Standards-Anwendbarkeit.md#cl-01-08-owasp-samm--owasp-samm).
Die Reihenfolge gibt die vorgeschlagene Priorität an. Die Ziele gelten
für die nächsten sechs bis zwölf Monate. Der jeweilige Reifegrad bleibt
offen, da eine Prüfung aller Praktiken mit den verantwortlichen Menschen fehlt.

| Bereich | Beobachtung | Nächster überprüfbarer Schritt und Verantwortung |
|---|---|---|
| Verifikation | Der [Messbericht](secure-coding-review.md) trennt lokale von fehlenden nativen Prüfungen. | Maintainer und unabhängiger Review prüfen je Modul die gezählten Entscheidungen und ordnen Lücken einer Plattform zu. |
| Implementierung | Der [Abhängigkeitsnachweis](dependency-audit.md) nennt die Build-Eingaben. | Build-Verantwortliche binden Stückliste und Scan an dieselbe geprüfte Image-ID und bewerten jeden hohen oder kritischen Befund. |
| Betrieb | Der [Auditablauf](audit-retention-review.md) beschreibt den sicheren Stopp. | Betrieb prüft in einer Testumgebung Exportfehler, erhaltene Daten und Wiederanlauf. |
| Entwurf | Das [Bedrohungsmodell](threat-model.md) benennt sechs Grenzen. | Architecture Review ordnet jeder [Zugriffsgrenze](zero-trust-applicability.md) erlaubte und verweigerte Fälle oder begründete Lücken zu. |
| Steuerung und Schulung | Das [Pilotprotokoll](learner-usability-review.md) beschreibt die Aufgabe. Teilnahme ist offen. | Learning Review erfasst nach Freigabe Hilfebedarf und Fehler und prüft die überarbeitete Anleitung erneut. |

**Angebot ab dem ersten Ausbildungsjahr.** Anwendungsentwicklung,
Systemintegration, Daten- und Prozessanalyse und Digitale Vernetzung der
Fachinformatik sowie IT-System-Elektronik, IT-System-Management und
Digitalisierungsmanagement bearbeiten dieselbe Aufgabe mit künstlichen Daten.
Sie unterscheiden Host und Container, speichern eine Datei, erklären den
Audit-Stopp und finden die Datei nach dem Neustart wieder. Bei fehlendem
Export sollen sie den Stopp abbrechen und Hilfe anfordern. Text und
Tastaturbedienung sind Teil der Übung. T065 prüft Barrierefreiheit gesondert.

**Open.** T066 braucht eigene Zustimmung und tatsächliche Beobachtungen.
Learning Review und Maintainer prüfen vor unbeaufsichtigter Nutzung und nach
jedem Pilotdurchlauf, welche Änderung in Anleitung oder Checkliste gehört.
Es gibt hier keine Bewertung von Lernenden oder einer Organisation.

## English

The OWASP Software Assurance Maturity Model (SAMM) v2 helps improve secure
software practices. This limited review uses
[CL-01-08](../../../secure-development/checklisten/CL_01_Standards-Anwendbarkeit.md#cl-01-08-owasp-samm--owasp-samm).
Rows follow proposed priority for the next six to twelve months. Maturity
levels stay open pending a review of all practices with their owners.

| Function | Observation | Next verifiable action and owner |
|---|---|---|
| Verification | The [report](secure-coding-review.md) separates local checks from missing native tests. | The maintainer and independent reviewer check counted decisions per module and map gaps to platforms. |
| Implementation | The [dependency record](dependency-audit.md) lists build inputs. | Build owners bind the bill of materials and scan to the same reviewed image ID and assess each high or critical finding. |
| Operations | The [audit procedure](audit-retention-review.md) describes safe shutdown. | Operations tests export failure, preserved data and recovery in a test environment. |
| Design | The [threat model](threat-model.md) lists six boundaries. | Architecture Review maps allowed and rejected cases or explained gaps to each [access boundary](zero-trust-applicability.md). |
| Governance and training | The [pilot protocol](learner-usability-review.md) defines the exercise. Participation is open. | After approval, Learning Review records help and errors and retests the revised instructions. |

**First-year training offer.** IT specialists in application development,
systems integration, data and process analysis and digital networking, IT
systems electronics technicians and both IT systems management and digital
management trainees use the same synthetic exercise. Identify host and
container, save a file, explain audit shutdown and find the file after
restart. If export fails, stop the procedure and ask for help. Include text
and keyboard operation. T065 checks accessibility separately.

**Open.** T066 requires separate consent and actual observations. Before
unsupervised use and after each pilot, Learning Review and the maintainer
identify changes to guidance or checklists. No learner or organisation is rated.

## Folgeaufgaben je Praktik / Follow-up by practice

Für alle 15 Praktiken sind Ist- und Zielstufe **Open**. Der Maintainer
koordiniert mit der Rolle der jeweiligen Tabellenzeile oben die Prüfung
der Belege und die Wahl einer Zielstufe innerhalb von sechs bis zwölf
Monaten. CL-01-08 bleibt bis dahin offen. Die folgenden Ziele sind Vorschläge.

Current and target levels are **Open** for each of the 15 practices.
The maintainer coordinates evidence review and target selection with the
function owner above within six to twelve months. CL-01-08 remains open.
The following objectives are proposed.

| Praktik / Practice | Ist → nächster Schritt / Present → next action |
|---|---|
| Strategie / Strategy and Metrics | Messschwellen → Lücken je Plattform verfolgen / Thresholds → track gaps per platform |
| Regeln / Policy and Compliance | Kontrollmatrix → FR-005 klären / Control matrix → resolve FR-005 |
| Schulung / Education and Guidance | Pilotplan → Hilfe beobachten / Pilot plan → observe assistance |
| Bedrohungen / Threat Assessment | Sechs Grenzen → nach Änderungen prüfen / Six boundaries → review changes |
| Anforderungen / Security Requirements | FR-003 → jede Entscheidung belegen / FR-003 → evidence each decision |
| Architektur / Security Architecture | Compose-Profile → Zugriffe vergleichen / Compose profiles → compare access |
| Build / Secure Build | Versionsregister → Herkunft am Image prüfen / Pin registry → verify image origin |
| Bereitstellung / Secure Deployment | Kandidatenplan → separates Image prüfen / Candidate plan → test a separate image |
| Fehler / Defect Management | Prüfpunkte → Korrekturen nachtesten / Checkpoints → retest fixes |
| Architekturprüfung / Architecture Assessment | Bedrohungsmodell → unabhängiger Review / Threat model → independent review |
| Anforderungstests / Requirements-driven Testing | Fallpaare → native Varianten prüfen / Paired cases → test native variants |
| Sicherheitstests / Security Testing | Synthetische Fälle → Ablehnungen am Kandidaten prüfen / Synthetic cases → check refusals on the candidate |
| Vorfälle / Incident Management | Exportfehler im Pilotplan → Eskalation üben / Planned export failure → practise escalation |
| Umgebung / Environment Management | Laufzeitprofile → Rechte je Host prüfen / Runtime profiles → check rights per host |
| Betrieb / Operational Management | Aufbewahrungsregeln → Wiederanlauf belegen / Retention rules → demonstrate recovery |
