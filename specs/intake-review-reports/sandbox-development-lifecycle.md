# Unabhängige Prüfung der fünf Lastenhefte / Independent review of five intakes

## Deutsch

**Ready** am 19. Dezember 2026. Der [Auftrag](../intake-review-requests/sandbox-development-lifecycle.json)
und das [Ergebnis](../intake-review-results/sandbox-development-lifecycle.json)
tragen die ID `5b82cdb3-237f-5d68-8a1c-7f5e70207f8e`. Eine getrennte
Prüfinstanz hat die Texte gelesen und die Korrekturen des Autors nachgeprüft.
Die Reihe hat fünf Ziele und keine Kampagnenaufträge. Beide Befunde sind
behoben. Es gibt keine kritischen oder hohen Befunde, akzeptierten Risiken
oder offenen Fragen zum Auftrag.

1. Die archivierte GSDB-Bestandsprüfung bleibt abgeschlossen. Sie liefert
   die Lückenliste aus zwölf Checklisten. Die damaligen Befehle sind historisch.
2. Nur die Härtung ist als nächster Kandidat zulässig. Die zehn Paare
   H-344 und AC-H-344 binden die 50 Änderungen der Sicherheitsbasis.
   85 % Zweigabdeckung je kritischem Modul und 80 % Schnittstellenabdeckung
   mit positiven und negativen Fällen sind weiter nachzuweisen.
3. Das gemeinsame Update wartet auf die Härtung. 23 Anforderungen und
   zwölf Abnahmekriterien umfassen sieben Profile, beide nativen
   Architekturen und den geschützten Webzugang. FU-003 und FA-001 trennen
   das einzelne .NET-11-SDK von den Laufzeiten 10 und 11.
4. Die Selbstprüfung wartet auf Härtung und Update. A-344 und A-FU verlangen
   unabhängige Prüfende sowie Nachweise für den konkreten Quellstand und
   das konkrete Image. Offene anwendbare Prüfungen verhindern den Abschluss.
5. Der Selbstbau setzt erfolgreiche unabhängige Abnahme voraus. Der persönliche
   Fork bleibt Standard. Es gibt kein fertiges Projekt-Image. Rechte, sichere
   Datenhaltung und der Start ohne Konto bleiben eigene Prüfpunkte.

Die vier aktiven Texte erklären Vorkenntnisse, Begriffe und Reihenfolge
auf Deutsch und Englisch. Die Abhängigkeiten sind ohne Diagramm verständlich.
Die Prüfung der vorbereiteten Befehle und Quellen ergab keine eingebetteten
Zugangsdaten oder unnötigen persönlichen Daten. Dies ist keine praktische
Prüfung der Barrierefreiheit, der Plattformen oder der Lieferkette.

**Nachprüfung.** IR1101 (mittel) betraf die Zuordnung zum Oktober. Die
[Quelle zu Issue 101](../../requirements/baseline/sandbox-feature-update-2026-10-28/issue-101.md)
nennt damals 14 Presets. FU-016 verlangt heute in beiden Sprachen 15.
IR1102 (niedrig) betraf den alten Verweis im [Index](../../Pflichtenheft.md).
Index und Reihenansicht verweisen auf das aktuelle Ergebnis. Alle vier
Prüfwerkzeugabschnitte binden Assurance 0.1.11 mit dem neuen Datum.
Der Owner prüft zum Quartalsbeginn, am 3. Oktober sowie bei Profil- oder
Quelländerungen.

Gegen `6640ce4` wurden die Vorgänger, die Reihenansicht und die archivierte
Prüfung bytegenau verglichen. Alle 313 aktiven Quellenbindungen, 51
Markdown-Verweise, eine Wurzel und fünf gerichtete Abhängigkeiten stimmen.
Die erste Position bleibt unverändert. Die Prüfung gibt keinen Start,
keine Lieferung und keine menschliche Abnahme frei. Als Nächstes den
Reihenstatus mit dem unten genannten Befehl nur lesen.

## English

**Ready** on 19 December 2026. The linked request and result carry the same
review ID above. A separate reviewer assessed the texts and rechecked the
author's corrections. This series has five targets and no campaign workers.
Both findings are resolved. There are no critical or high findings, accepted
risks or open intake questions.

1. The archived GSDB assessment remains complete. Its twelve checklists
   supply the gap list. Its commands are historical.
2. Only hardening is eligible. Ten H-344 and AC-H-344 pairs cover the 50
   security baseline changes. Evidence is still required for 85% branch
   coverage per critical module and 80% interface coverage with positive
   and negative cases.
3. The combined update depends on hardening. Its 23 requirements and twelve
   acceptance criteria cover seven profiles, both native architectures and
   protected web access. FU-003 and FA-001 distinguish the single .NET 11 SDK
   from the two runtime majors 10 and 11.
4. Independent acceptance depends on both hardening and the update. A-344
   and A-FU require independent reviewers and evidence for the specific
   revision and image. Open applicable checks prevent completion.
5. Self-build requires successful independent acceptance. A personal fork
   remains the default. No ready-made project image is provided. Rights,
   safe storage and an account-free start require separate checks.

The four active texts explain prerequisites, terms and order in German and
English. Dependencies are understandable without a diagram. Review of the
prepared commands and sources identified no embedded credentials or
unnecessary personal data. This does not establish practical accessibility,
platform or supply-chain acceptance.

**Recheck.** IR1101 (medium) concerned October attribution. The linked
issue 101 snapshot records 14 presets then. FU-016 now requires 15 in both
languages. IR1102 (low) concerned an old reference in the linked index.
The index and order view now point to the current result. The four verification
tool sections bind Assurance 0.1.11 with the new date. The owner reviews at
the start of each quarter, every 3 October and on profile or source changes.

The predecessor copies, series view and archived review matched the bytes
at `6640ce4`. All 313 active source bindings, 51 Markdown references, the
single root and five directed edges agree. Position one remains unchanged.
This review grants no execution, delivery or human approval. The next step
is to inspect series status read-only.

```text
$speckit-intake-series-status specs/intake-series/sandbox-development-lifecycle/manifest.json
```
