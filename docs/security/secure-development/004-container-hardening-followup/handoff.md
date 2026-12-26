# Übergabe von Feature 004 / Feature 004 handoff

## Deutsch · 26.12.2026 · Blocked

T069/T070. Dies ist die Vorbereitung für die [gesonderte Selbstprüfung](../../../../Lastenheft_Sandbox-Secure-Development-Selbstpruefung.md).
Die Selbstprüfung darf Fragen mit Kontroll-ID, Beleg und Rückgabegrund an das
[Hardening](../../../../Lastenheft_Secure-Development-Container-Hardening.md)
zurückgeben. Sie startet nicht automatisch. Es gibt keine Freigabe für
Selbstbau, Betrieb, Veröffentlichung oder Archivierung.

Die [Matrix](control-matrix.md) enthält alle 50 Kontroll-IDs. G01 bis G10
stehen jeweils für das gleich nummerierte H-344-/AC-H-344-Paar.
Die [Aufgaben](../../../../specs/004-container-hardening-followup/tasks.md) verbinden FR-001 bis FR-015
und SC-001 bis SC-008 mit den Arbeiten. Der [Prüfstand](checkpoints.md)
nennt je Gate Zuständigkeit, Frist und Anlass für eine erneute Prüfung.
Der 9. Januar 2027 ist ein Vorschlag für die Wiedervorlage. Bei Änderungen
an Quellen, Plattform, Image oder Nutzung früher prüfen.

## English · 26 December 2026 · Blocked

This prepares the separate self-assessment linked above. It may return a
control ID, evidence and reason to the hardening work. No automatic start,
learner build, operation, publication or archival is authorised. The matrix
contains all 50 control IDs. G01 through G10 map to the matching H-344 and
AC-H-344 numbers. The tasks map FR-001 through FR-015 and SC-001 through
SC-008. The checkpoints identify owners, timing and triggers for each gate.
9 January 2027 is a proposed review date. Reassess earlier when sources,
platform, image or intended use change.

| Gruppe / Group | Beleg / Evidence | Rückgabe vor Freigabe / Return before approval |
| --- | --- | --- |
| G01 · 3 | [Quellen / Inputs](input-bindings.md) | Endstand unabhängig prüfen / Independently review final revision |
| G02 · 6 | [Grenzen / Boundaries](platform-parity.md), [Tests](secure-coding-review.md) | Plattformen und Quoten vervollständigen / Complete platform and coverage proof |
| G03 · 3 | [Agenten / Agents](agent-security-review.md) | Nur Webzugang nach eigener Prüfung / Web access only after separate validation |
| G04 · 5 | [Lieferkette / Supply chain](supply-chain-evidence.md) | SBOM, Critical/High und Rechte am selben Image / Same-image inventory, findings and rights |
| G05 · 7 | [Audit](audit-retention-review.md) | Exportgrenze und Aufbewahrung bestätigen / Confirm export limits and retention |
| G06 · 16 | [Anwendbarkeit / Applicability](regulatory-applicability.md) | Rollen und Fachentscheidungen offen / Roles and expert decisions open |
| G07 · 5 | [Abhängigkeiten / Dependencies](dependency-audit.md) | Pakete und Ausnahmen erneut binden / Recheck package and exception bindings |
| G08 · 1 | [Assurance](../2026-10-26-004-container-hardening-followup/evidence-matrix.md) | Pflichtnachweise offen / Required proof open |
| G09 · 2 | [Cloud](cloud-compliance-assurance.md) | Nutzungsgrenzen fachlich entscheiden / Decide limits for intended use |
| G10 · 2 | [Leserweg / Reader path](documentation-review.md) | Zugänglichkeit und Pilot beobachten / Observe accessibility and pilot |

## SHA-256 · Rohbytes / Raw bytes

| Quelle / Source | SHA-256 |
| --- | --- |
| Hardening | `54e2b19230e464e61055d114b5bca07a72e9fd240745448af6fd5e6eef35ed27` |
| Selbstprüfung / Self-assessment | `59077e362cf3db9e3f6284fd1e1acd98c2260649f0e2d7ddaf17476d46980ca7` |

DE: T079 bleibt bis zum [unabhängigen Review](independent-review.md)
des endgültigen Pakets offen. Bei fehlendem Nachweis bleibt auch der
begrenzte Abschluss gesperrt. Keine Übernahme historischer Trefferzahlen.
EN: T079 awaits independent review of the final package. Missing required
evidence also blocks bounded closure. No historical counts carry over.
