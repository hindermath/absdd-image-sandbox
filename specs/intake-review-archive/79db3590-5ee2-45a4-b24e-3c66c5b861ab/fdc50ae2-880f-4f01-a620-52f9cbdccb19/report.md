# Unabhängiger Intake-Vollreview / Independent full intake review

**2026-12-06 22:57 CET · `NeedsRemediation` · `79db3590-5ee2-45a4-b24e-3c66c5b861ab`**

## Deutsch

Ein separater Codex-Reviewer hat alle fünf Lastenhefte und die Reihenbindungen im eingefrorenen Stand `159de814f7749787c705bbd37fe97b7b22839c03` geprüft. Der Reviewer hat die Kandidatendateien nur gelesen und das Urteil unabhängig vom Quellenautor getroffen. Der bisherige Review `796186b3-1508-4e81-8dd4-8cf8ac968bfa` ist bytegleich mit Auftrag und Bericht archiviert. Das neue Ergebnis ersetzt ihn.

| Intake | Alte Quittung | Neue Quittung | Aktualisierte Quellen |
| --- | --- | --- | ---: |
| Lastenheft_Secure-Development-Container-Hardening.md | `59a173e6-5bd5-45c9-810f-cbf28b4989d2` | `ede33ce3-251c-4906-a490-ec214ea44b58` | 19 |
| Lastenheft_Sandbox-Feature-Update-Ubuntu2604-OpenCode-Web-MSL.md | `19ce7687-7bb7-4c57-bb5b-ce581207dd4a` | `62c4a59c-7892-49ff-8c63-d9b1b5392b05` | 5 |
| Lastenheft_Sandbox-Secure-Development-Selbstpruefung.md | `ef9d87da-80b5-4b5b-bb6e-5b04b6eea9b0` | `9fcef0cb-d6fc-4240-89fa-42c14daef0bb` | 19 |

Alle drei Lastenhefte und Vorgängerquittungen wurden bytegleich archiviert. Die vorherigen Quellhashes sind im Git-Verlauf nachvollziehbar. Der Reviewer hat sie gegen die neuen Git-Blobs und die lokalen Dateien geprüft. Titel, Anforderungen, Prompts, Zielhashes, Reihenmanifest und Reihenquittung sind unverändert. Drei Quittungen umfassen jetzt 89, 22 und 95 Quellen. Die datierten Vorgängertexte stehen jeweils zuerst als Bindungsquelle.

### Geprüfte Ziele

1. **Archivierte GSDB-Bestandsaufnahme.** Zwölf Checklisten, priorisierte Lücken, frühere Baseline-Entscheidung und die Übergabe an die technische Härtung wurden geprüft.
2. **Technische Härtung.** Zweisprachige Einstiegsvoraussetzungen, Kontrollanforderungen, 85/80-Coverage, Secrets, Mounts, ausgehende Verbindungen, SBOM, Plattformen und menschliche Entscheidungen wurden geprüft.
3. **Ubuntu, OpenCode und Toolchains.** Anforderungen und Abnahme, synthetische Authentifizierung, Profile, Volumenerhalt und Audit-Spur, native Plattformen sowie Tastatur- und Browserprüfung wurden abgeglichen. Der SDK-Nachweis bleibt offen.
4. **Selbstprüfung.** Geprüft wurden der gemeinsame finale Quell- und Image-Stand, risikobasierte unabhängige Nachweise, die Wiederverwendung belegter Ergebnisse sowie separate Start- und Abnahmeentscheidungen.
5. **Selbstbau durch Lernende.** Geprüft wurden alle vier Ausbildungsberufe ab dem ersten Jahr, Voraussetzungen, Fork und institutionelles Upstream, providerunabhängiger Selbstbau mit Wiederherstellung und zweisprachige Barrierefreiheit.

Die Reihe hat fünf Ziele, eine archivierte Wurzel, fünf bindende Kanten sowie die Statusfolge `Completed → Eligible → Blocked → Blocked → Blocked`. Der Review umfasste auch Zielhashes, Rollen, Pfade, Quellen und reservierte Freigaben.

### Offene Befunde

- **IR1001 · High.** Die Quittung für den Selbstbau durch Lernende hat 19 veraltete Quellenhashes. Für diese vierte Quittung ist eine eigene Aktualisierung mit Archivierung nötig.
- **IR1002 · Medium.** Vier Lastenhefte beziehen sich in Werkzeugangaben oder Prompts auf Assurance 0.1.9. Installiert ist 0.1.10. Die zuständigen Rollen müssen den Versionsbezug der Texte klären.
- **IR1003 · Medium.** FU-003 verlangt den Erhalt eines .NET-Kompatibilitäts-SDK. Das aktuelle Dockerfile liefert .NET 11 als SDK und übernimmt .NET 10 als Laufzeiten. Vor FA-001 braucht es entweder den geforderten SDK-Nachweis oder die fachlich genehmigte Anpassung von FU-003 und FA-001.

Dokumentationsauswirkung `UpdateRequired` für Quittungen, Archiv und Review. NIST SSDF und CWE Top 25 bleiben die Prüfbasis. SBOM und bei Bedarf VEX gehören zur separaten technischen Prüfung. Für diese reine Dokumentationsänderung wurden keine Produkt-, Plattform- oder Lieferkettenkontrollen abgenommen. Der unabhängige Intake-Review ersetzt T068 nicht. Build, Laufzeittests und Baseline-Freigabe wurden nicht durchgeführt. Home Baseline Position 8 bleibt `Blocked`.

## English

A separate read-only Codex reviewer reviewed all five requirements texts and the series bindings at the frozen source revision above. The new review supersedes the prior review, whose request, result and report were archived byte for byte. The table identifies the three refreshed receipts and the source counts that changed. All three predecessor texts and receipts were archived byte for byte. The reviewer verified old source hashes in Git and compared the current files and blobs. Requirements, prompts, target hashes, series manifest and series receipt remain unchanged. The new receipts contain 89, 22 and 95 sources, with each archived predecessor text as the first binding source.

The review covered the twelve-checklist historical GSDB root and its gaps and handoff, the hardening controls and 85/80 coverage thresholds, the Ubuntu/OpenCode and toolchain acceptance clauses with synthetic credentials and platform/accessibility boundaries, the independent self-assessment against the final source and image, and the accessible provider-independent self-build and recovery path for first-year learners in the four IT professions. It verified the five targets, one archived root, five binding edges, unchanged lifecycle, source bindings and reserved approval gates.

- **IR1001 · High.** The learner self-build receipt contains 19 stale source hashes. Renewing and archiving this fourth receipt requires separate authority.
- **IR1002 · Medium.** Four intakes refer to Assurance 0.1.9 in tool statements or prompts. The installed version is 0.1.10. The owners need to resolve the version binding.
- **IR1003 · Medium.** FU-003 calls for preserving the .NET compatibility SDK. The current Dockerfile provides a .NET 11 SDK and imports .NET 10 runtimes. FA-001 needs retained-SDK evidence or an authorized amendment to FU-003 and FA-001.

Documentation impact is `UpdateRequired` for receipts, archive and review. NIST SSDF and CWE Top 25 remain applicable. SBOM and any VEX belong to separate technical evidence. This documentation change did not accept product, platform or supply-chain controls. The intake review does not satisfy T068. Build, runtime testing and baseline approval were excluded. Home Baseline position 8 remains `Blocked`.
