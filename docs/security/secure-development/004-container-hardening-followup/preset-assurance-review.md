# Preset- und Assurance-Prüfung / Preset and assurance review

## T050 · 2026-12-19

DE: Der Owner hat die Prüfung jeweils zum Quartalsbeginn (1. Januar, April,
Juli und Oktober), jährlich zusätzlich am 3. Oktober sowie bei jeder Profil-
oder Quelländerung bestätigt. Nächste reguläre Prüfung ist der 1. Januar 2027.
Der Maintainer vergleicht Plan, Register, Manifeste und Vorlagen erneut.
Bei einer Abweichung stoppt die betroffene Bewertung bis zur Klärung.
Es wurden weder Termine angelegt noch Presets geändert.

EN: The owner confirmed reviews on the first day of each quarter (January,
April, July and October), additionally on 3 October each year and whenever
the profile or its sources change. The next scheduled review is 1 January 2027.
The maintainer rechecks the plan, registry, manifests and templates. A mismatch
pauses the affected assessment until resolved. No calendar entries or preset
changes were made.

DE: Der Test `scripts.tests.test_feature004_profile` vergleicht alle 15
Planzeilen mit dem Profil, der Aktivierung, den Prioritäten, Versionen und
SHA-256-Werten der installierten Manifeste. Die Spalten S/P/T/C nennen die
Reihenfolge der Beiträge aus `specify preset resolve` für spec, plan, tasks
und constitution ab der Basis auf Position 1. Ein Strich bedeutet keinen
Beitrag zu dieser Vorlage. In allen vier Fällen schließt Security Governance
die Komposition ab. Die niedrigste Prioritätszahl allein entscheidet das
nicht. Die letzte Spalte ordnet Prüfaufgaben zu. Sie belegt keine Erfüllung.

EN: The offline test compares all 15 plan rows with the assigned profile,
enabled flags, priorities, versions and SHA-256 digests of installed manifests.
S/P/T/C show composition order for spec, plan, tasks and constitution, counting
the core as position 1. A dash means no contribution to that template. Security
Governance contributes last in each chain. Numeric priority alone does not
determine the result. The final column assigns checks and proves no compliance.

| Preset | Version | Priorität / Priority | S/P/T/C | Prüfbezug / Review scope |
|---|---|---:|---|---|
| constitution-governance | 0.1.5 | 5 | –/–/–/– | G01 · Verfassungsbindung / constitution provenance |
| security-governance | 0.7.5 | 10 | 8/9/9/9 | G01–G10 · Sicherheitsanforderungen / security requirements |
| secure-development-assurance-governance | 0.1.11 | 15 | –/–/–/– | G01, G08 · Kontroll-IDs und Nachweiskette / control IDs and evidence chain |
| architecture-governance | 0.6.6 | 20 | 7/8/8/8 | G02, G07 · Vertrauensgrenzen / trust boundaries |
| isaqb-architecture-governance | 0.2.6 | 30 | 6/7/7/7 | G02, G03 · Qualitätsszenarien / quality scenarios |
| a11y-governance | 0.4.7 | 40 | 5/6/6/6 | G10 · Textalternativen und Tastatur / text alternatives and keyboard |
| cross-platform-governance | 0.2.6 | 50 | 4/5/5/5 | G02, G03 · Plattformvarianten / platform variants |
| agent-parity-governance | 0.4.6 | 60 | 3/4/4/4 | G05, G10 · Agentenanweisungen / agent instructions |
| model-routing-governance | 0.2.9 | 61 | –/–/–/– | G09 · Modellwahl und Providergrenzen / model and provider boundaries |
| intake-authoring-governance | 0.3.14 | 64 | –/–/–/– | G01 · Herkunft der Anforderungen / requirements provenance |
| intake-review-governance | 0.2.9 | 65 | –/–/–/– | G01, G10 · Unabhängige Anforderungsprüfung / independent requirements review |
| intake-sequencing-governance | 0.2.14 | 66 | –/–/–/– | G01 · Reihenfolge und Sperren / ordering and blocks |
| autonomous-run-governance | 0.4.12 | 70 | 2/3/3/3 | G05, G06 · Prüfstopps / review stops |
| parallel-autonomous-run-governance | 0.2.13 | 80 | –/–/–/– | G03, G05 · Getrennte Arbeitsstände / isolated workspaces |
| project-statistics-governance | 0.1.5 | 90 | –/2/2/2 | G10 · Messstand und Grenzen / measurement scope and limits |

DE: Die fachliche Prüfung der aktiven Kontrollbindungen und die unabhängige
Sicherheitsprüfung bleiben für G004-11 erforderlich. Die Entscheidung zum
Rhythmus ist keine Freigabe.
EN: G004-11 still needs a context-specific check of active control bindings
and independent security review. The schedule grants no approval.

## 2026-12-18 · Profilwechsel / Profile change

DE: Nach ABS-DD PR #163 sind die 15 Einträge der
[Planmatrix](../../../../specs/004-container-hardening-followup/plan.md)
mit `.registry`, Manifesten, Versionen, Prioritäten und Aktivierung abgeglichen.
Constitution Governance 0.1.5 hat Priorität 5. Für die Vorlagen spec, plan,
tasks und constitution meldet `specify preset resolve` Security Governance
0.7.5 als obersten Beitrag. Die Auflösung einer Vorlage belegt keine
vollständige Kontrollabdeckung. Assurance 0.1.11 bestand separat 47
Negativfälle je Shell, vier gemischte Gate-Prüfungen und den Paritätsvergleich
zwischen Bash und PowerShell. G004-11 bleibt bis zur unabhängigen Prüfung
und der kontextbezogenen Evidenz offen. Die Termine mit dem Owner sind
vierteljährlich, bei Änderungen und zum 3. Oktober zu bestätigen.

EN: After ABS-DD PR #163 all fifteen plan entries matched the installed
registry, manifests, versions, priorities and enabled flags. Constitution
Governance 0.1.5 has priority 5. Template resolution for spec, plan, tasks
and constitution reported Security Governance 0.7.5 as the top contributing
layer. Resolution alone cannot prove full control coverage. Assurance
0.1.11 separately passed 47 negative cases per shell, four mixed-mode gate
reviews and Bash/PowerShell parity. G004-11 remains open for independent
review and context-specific evidence. Confirm quarterly, event-driven and
October 3 reviews with the owner.

## Historischer Stand / Historical record

## Deutsch

**Stand 2026-10-31: teilweise geprüft, G004-11 Open.** Die Repository-Dateien enthalten genau 14 Verzeichnisse unter `.specify/presets/`. Für jede Zeile stimmen `preset.id` und `preset.version` in `preset.yml` mit dem Register `scripts/config/spec-kit-project-statistics-governance-presets.json` überein (Registerversion mit führendem `v`). Die Priorität stammt aus dem Register; das Vorhandensein einer Datei beweist weder die effektive Spec-Kit-Aktivierung noch das Ergebnis des Presets. `.specify/extensions.yml` enthält `installed: []` für Extensions, was kein Beleg für Preset-Deaktivierung oder -Aktivierung ist.

| Priorität | Preset | Version im Register und Manifest |
| ---: | --- | --- |
| 10 | security-governance | 0.7.4 |
| 15 | secure-development-assurance-governance | 0.1.8 |
| 20 | architecture-governance | 0.6.5 |
| 30 | isaqb-architecture-governance | 0.2.5 |
| 40 | a11y-governance | 0.4.6 |
| 50 | cross-platform-governance | 0.2.5 |
| 60 | agent-parity-governance | 0.4.5 |
| 61 | model-routing-governance | 0.1.7 |
| 64 | intake-authoring-governance | 0.3.10 |
| 65 | intake-review-governance | 0.2.7 |
| 66 | intake-sequencing-governance | 0.2.11 |
| 70 | autonomous-run-governance | 0.4.8 |
| 80 | parallel-autonomous-run-governance | 0.2.9 |
| 90 | project-statistics-governance | 0.1.3 |

Die Plan-Tabelle nannte zunächst für `autonomous-run-governance` **0.4.7**; Register und lokales Manifest nennen **0.4.8**. Die Tabelle wurde auf den geprüften lokalen Stand korrigiert. Der Quellhash des Plans und alle davon abhängigen Gate-Bindungen müssen nach dieser Änderung erneuert werden. Es wurde kein Preset installiert oder aktualisiert.

Das Assurance-Preset 0.1.8 verlangt getrennte Baseline-, Delta-, Closure- und Image-Impact-Gates. Der reservierte Kontext `docs/security/secure-development/2026-10-26-004-container-hardening-followup/` ist noch nicht als ausgeführte Assurance-Evidenz vorhanden; sein Pfaddatum darf nicht als Ausführungsdatum gelten. Die lokalen Bash-/PowerShell-Validatoren sind vorhanden. T051 muss ihre fachlichen Mutationsfälle gegen frisch berechnete Hashes prüfen; T067 erstellt später den echten Kontext. Bis dahin sind die Kontrollabdeckung und ein `Ready`-Urteil offen. Vorhandene Security-, Architektur-, A11Y-, Plattform- und Statistik-Presets liefern getrennte Beiträge; aus der Reihenfolge allein entsteht keine Abnahme.

Der installierte Validator-Selbsttest `pwsh -NoProfile -File .specify/presets/secure-development-assurance-governance/tests/test-secure-development-assurance.ps1` bestand am 2026-10-31. Er meldete 47 neu gebundene Metadaten-Negativfälle je Shell, eindeutige Kontext-/ID-Prüfung, Dateisnapshots, vier Gate-Reviews sowie Bash-/PowerShell-Parität. Das belegt die synthetische Preset-Testmatrix, nicht den noch fehlenden Feature-004-Assurance-Kontext. Ein projektspezifischer Mutationsfall gegen Preset-Version 0.1.8/0.1.7 besteht in `scripts/tests/test_hardening_followup.py`; weitere in T051 verlangte projektspezifische Semantikvarianten bleiben offen.

**Folgearbeit:** Maintainer prüft effektive Aktivierung und die erneuerte Plan-/Gate-Bindung; Security Review prüft T051/T067. Regelmäßiger Review vierteljährlich, bei Quellen-/Profilwechsel und am 3. Oktober; vor einer Feature-Freigabe ist der aktuelle Anlassreview fällig. Keine automatische Aktualisierung, keine menschliche Freigabe durch diesen Text.

## English

**Status 2026-10-31: partial review; G004-11 Open.** All 14 local `preset.yml` files match the IDs and versions in the registry, with the registry's `v` prefix ignored for comparison. Priorities come from that registry; file presence does not prove effective Spec Kit activation or passing behavior. The plan's stale autonomous-run-governance 0.4.7 row was corrected to the reviewed registry/manifest value 0.4.8; refresh dependent hashes before fulfillment. No preset was installed or upgraded.

Assurance 0.1.8 has four separate gates. The reserved dated context has no executed evidence yet and its path date is not an execution time. T051 must run semantic positive and mutation cases against the installed validators; T067 later creates real context. Maintainer owns effective activation and plan binding, with Security Review of the cases and evidence. Review quarterly, on source/profile change and on 3 October. No `Ready` status or human approval is claimed here.

The installed validator's synthetic suite passed on 2026-10-31, including 47 rebound metadata negative cases per shell, unique context/ID checks, unchanged file snapshots, four gate reviews and Bash/PowerShell parity. A project-specific preset-version mismatch case also passes. The remaining project-specific semantic mutations requested by T051 and the real Feature 004 Assurance context are still Open.
