# Übergabe von Feature 004 / Feature 004 handoff

## Lokaler Abschluss auf Mac C / Local closeout on Mac C · 26.12.2026

**DE · Arbeitsstand abgeschlossen, Abnahme gesperrt.** Der Auftraggeber
hat die lokale Arbeit an `0bfd52bc8a8204c0c6cec00e9052752b982051d3`
mit Übergabe der 14 offenen [Aufgaben](../../../../specs/004-container-hardening-followup/tasks.md)
beendet. Diese Tabelle regelt die Weiterarbeit. Es gibt keine automatische
Fortsetzung. Die Rollen bezeichnen Zuständigkeiten. Eine Annahme durch
einzelne Personen ist nicht belegt. Die erste Wiedervorlage am 09.01.2027
ist vorgeschlagen. Frühere Änderungen an den Eingaben lösen die betroffene
Prüfung vor jeder weiteren Verwendung aus.

**EN · Local work closed, acceptance blocked.** The owner chose to close
local work at the revision above and hand over the 14 outstanding tasks.
The table governs future work. Nothing restarts automatically. The roles
indicate responsibility. No individual acknowledgement is recorded.
The proposed first review date is 9 January 2027. Earlier input changes
require the affected check before further use.

| ID | Zuständigkeit / Owner | Voraussetzung und Abschlussnachweis / Prerequisite and required evidence |
| --- | --- | --- |
| T043 | PowerShell-Maintainer | Vor T053 native Prozesse, Module und installierte Vorlagen mit echten Entscheidungsfällen belegen. / Before T053 record native process, module and installed template outcomes. |
| T044 | Testteam / Test team | Vor T053 alle Pflichtvarianten positiv und negativ belegen. Mindestens 82 von 102 Modi und alle geänderten und neuen Modi. / Before T053 cover both outcomes for required variants, at least 82 of 102 modes and all changed and new modes. |
| T053 | Maintainer und Review / Maintainer and reviewer | Nach T043/T044 den Quellstand festlegen, Nenner prüfen und Q2/Q4 je Datei wiederholen. Unter 85 % bleibt eine Lücke offen. / After T043/T044 freeze sources, verify denominators and repeat Q2/Q4 per file. Keep gaps below 85% open. |
| T059 | macOS Platform Review | Nach T053/T058 den regulären ARM64-Kandidaten in beiden Profilen prüfen. Webzugang braucht gesonderte Freigabe und Beobachtung. / After T053/T058 verify the standard ARM64 candidate in both profiles. Web access requires separate authority and observation. |
| T060 | Windows Platform Review | Vor Windows-Zusage denselben Stand nativ mit PowerShell 7 auf AMD64 bauen und Q5 einschließlich Web belegen. / Before claiming Windows support build the same revision natively on AMD64 using PowerShell 7 and document Q5 including web. |
| T061 | WSL2 Platform Review | Vor WSL2-Zusage eigenen Linux-Checkout und Rootless-Build auf AMD64 mit Q5 einschließlich Web nachweisen. / Before claiming WSL2 support use an independent Linux checkout and rootless AMD64 build with Q5 including web. |
| T063 | Maintainer und Security Review | Erst nach neuer Freigabe die Software-Stückliste und Befundprüfung an die endgültige Image-ID binden. / Only with new authority bind the software inventory and assessment to the final image ID. |
| T064 | Security Review | Nach T063 alle Critical- und High-Einträge einzeln entscheiden. SC-004 bleibt bei unbekanntem Ergebnis gesperrt. / After T063 disposition every Critical and High item. An unknown result blocks SC-004. |
| T065 | Learning/A11Y Review | Vor Lernfreigabe gerenderte Ausgaben, Tastatur und Hilfsmittel je Sprache und Gerät prüfen. / Before learner approval check rendering, keyboard and assistive technology per language and device. |
| T066 | Lernbegleitung / Instructor | Nach Teilnahme- und Laufzeitfreigabe die Erstnutzung samt Wiederanlauf nach Exportfehler beobachten. / After participation and runtime approval observe first use and recovery from an export failure. |
| T068 | Unabhängiger Reviewer / Independent reviewer | Vor T079 den festen Stand T053–T067 samt 50 Kontrollen prüfen. Befunde, Rückgaben und Nachprüfung dokumentieren. / Before T079 review the frozen T053–T067 package and 50 controls. Record findings, returns and rechecks. |
| T073 | Delivery-Maintainer | Vor Lieferung den endgültigen Dateisatz einschließlich neuer Dateien nach Q2/Q8 prüfen. Ausgelassene Fälle bleiben offen. / Before delivery check the final file set including additions under Q2/Q8. Omitted cases stay open. |
| T079 | Maintainer und Review / Maintainer and reviewer | Nach T068 die tatsächlichen Ergebnisse gegen FR, SC, H-344, AC-H-344 und G004 prüfen. Änderungen erneut vorlegen. / After T068 reconcile actual results with those requirements and resubmit changes. |
| T080 | Repository Owner | Erst nach vollständigem Merge und gesondertem Auftrag das Lastenheft mit erhaltener Historie archivieren. / Archive the requirements document with intact provenance only after full merge and separate authority. |

DE: Die lokale Übergabe erlaubt keine Aktivierung und keinen Start des
Folge-Intakes. Der [Prüfstatus](gate-status-2026-12-26.json) bleibt
gesperrt. Die folgenden Kontrollzuordnungen gelten weiter.

EN: Local handoff grants no activation or start of the next intake.
The gate status remains blocked. The control mappings below still apply.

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
