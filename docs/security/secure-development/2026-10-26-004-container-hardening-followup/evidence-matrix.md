# Feature 004 · Nachweise / Evidence · 2026-12-26

DE: Der Ordnername wurde am 26. Oktober für diesen Kontext reserviert.
Die Prüfung erfolgte am 26. Dezember. Die Softwarebasis ist der
Git-Stand `9d63f04` plus lokale Test- und Nachweiskorrekturen.
Der 9. Januar 2027 ist ein vorgeschlagener Prüftermin. Eine frühere
Nutzung erfordert vorher eine Entscheidung der zuständigen Personen.

EN: The directory date is the reserved context identifier. The check took
place on 26 December. The input is Git revision `9d63f04` with local test and
evidence corrections. 9 January 2027 is a proposed review date. Any earlier
use requires a decision before that use.

| Nachweis / Record | Ergebnis / Outcome | Begründung / Reason |
|---|---|---|
| [Basis / Baseline](baseline.json) | Ready | Nur Identität von GSDB 3.4.4 und 30 Dokumenten / GSDB 3.4.4 and 30 document identities only |
| [Änderungen / Delta](deltas/001-hardening-followup.json) | NeedsRemediation | 18 Prüfpunkte, Abdeckung und Plattformbelege unvollständig / 18 checkpoints with coverage and platform gaps |
| [Bildauswirkung / Image impact](image-impact.json) | Blocked | Keine vollständige Prüfung des finalen Images / Final image proof incomplete |
| [Abschluss / Closure](closure.json) | Blocked | Technische Bestätigung, Pilot, Projektabnahme und allgemeine Freigabe offen / Technical confirmation, pilot, acceptance and general release open |

DE: Die [Prüfpunkte](../004-container-hardening-followup/checkpoints.md)
und die [Kontrollmatrix](../004-container-hardening-followup/control-matrix.md)
benennen Zuständigkeiten und Grenzen. Frühere Lieferungen, externe Vergleiche
und die Prüfung von Dateihashes erteilen keine Freigabe. Kein Risiko angenommen.

EN: The checkpoints and control matrix identify owners and limits.
Earlier deliveries, external comparisons and file integrity checks confer
no approval. No risk has been accepted.
