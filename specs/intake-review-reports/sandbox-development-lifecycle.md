# Unabhängiger Intake-Vollreview / Independent full intake review

**2026-12-06 23:05 CET · `Ready` · `94918009-498b-4119-a50a-6124a5d05fb0`**

## Deutsch

Ein separater Codex-Reviewer hat alle fünf Lastenhefte und die Reihenbindungen
nach dem Abgleich geprüft. Basis war `159de814f7749787c705bbd37fe97b7b22839c03` mit den lokalen Fassungen,
deren Hashes der neue Reviewauftrag bindet. Der Reviewer hat die Kandidaten
gelesen und das Urteil unabhängig vom Quellenautor getroffen. Der frühere
Review, sein Auftrag und sein Bericht bleiben bytegleich archiviert.

| Intake | Neue Quittung | Quellen |
| --- | --- | ---: |
| Lastenheft_Secure-Development-Container-Hardening.md | `89388159-4830-4413-87f3-6d3635aa405c` | 91 |
| Lastenheft_Sandbox-Feature-Update-Ubuntu2604-OpenCode-Web-MSL.md | `89f7c587-f2aa-4ccc-8a63-336e417084fe` | 25 |
| Lastenheft_Sandbox-Secure-Development-Selbstpruefung.md | `f37944c1-56b8-4f18-b854-e092b2560f06` | 97 |
| intakes/learner-fork-self-build-sandbox.md | `0d0c3e0e-ffb5-49a5-86c6-48986f24d471` | 92 |

- **IR1001.** Die 19 veralteten Quellenbindungen der Quittung zum Selbstbau
  durch Lernende wurden gegen den aktuellen Quellstand und den Git-Verlauf
  abgeglichen. In der Selbstprüfung wurde zusätzlich der Verweis auf das
  geänderte Ubuntu/OpenCode-Lastenheft neu gebunden.
- **IR1002.** Vier Lastenhefte und ihre vorbereiteten Prompts verweisen für
  spätere beauftragte Prüfungen auf das installierte Assurance-Preset 0.1.10.
  Die früheren Werkzeugstände 0.1.8 und 0.1.9 bleiben historische Nachweise.
- **IR1003.** FU-003 verlangt in allen Profilen das gepinnte .NET-11-SDK
  und die gepinnten Shared Runtimes. Der Kompatibilitätsumfang für .NET 10
  umfasst `Microsoft.NETCore.App` und `Microsoft.AspNetCore.App` als Laufzeit.
  FA-001 fordert für den späteren Nachweis getrennte Listen für SDK und
  Laufzeiten, die passenden Pins und eine Bindung an das geprüfte Image.

Der Vollreview meldet keine offenen Intake-Befunde. Der Reviewer hat die Quellen aller vier Quittungen sowie die neuen Ziel- und Serienbindungen geprüft. Für FA-001 bleibt der technische Nachweis am vorgesehenen Image offen. Es wurde kein Risiko akzeptiert.

Die Vorgängertexte und Quittungen sowie Manifest, Reihenquittung und
Reihenfolgeansicht wurden bytegleich archiviert. Die vier Intake-IDs sowie
die fünf Ziele, eine Wurzel, fünf bindenden Kanten und Statusfolge
`Completed → Eligible → Blocked → Blocked → Blocked` bleiben erhalten.

Dokumentationsauswirkung `UpdateRequired` für Lastenhefte, Bindungen,
Archive und Review. NIST SSDF und CWE Top 25 bleiben die Prüfbasis.
SBOM und bei Bedarf VEX gehören zur separaten technischen Prüfung.
FA-001 und T068 werden durch diesen Intake-Review nicht abgenommen.
Home Baseline Position 8 bleibt `Blocked`. Build, Laufzeittests und
Baseline-Freigabe waren nicht Teil des Auftrags.

## English

A separate read-only Codex reviewer reviewed all five intake texts and the
series bindings after remediation. The new review request binds the working-tree
target hashes on the source base shown above. The previous request, result and
report were archived byte for byte.

- **IR1001.** The 19 stale learner self-build bindings were reconciled with
  the current sources and Git history. The self-assessment receipt was also
  rebound to the revised Ubuntu/OpenCode text.
- **IR1002.** Four intakes and their prompts reference installed Assurance
  preset 0.1.10 for later authorized verification. Versions 0.1.8 and 0.1.9
  remain part of the historical evidence.
- **IR1003.** FU-003 requires the pinned .NET 11 SDK and pinned shared runtimes
  in every profile. .NET 10 compatibility covers the `Microsoft.NETCore.App`
  and `Microsoft.AspNetCore.App` runtimes. FA-001 requires later separate
  SDK and runtime inventories, matching pins and candidate image binding.

The full review reports no open intake findings. The reviewer verified all four receipts and the new target and series bindings. Candidate-specific technical proof for FA-001 remains open. No risks were accepted.

The table lists the renewed receipts. Predecessor texts, receipts, manifest,
series receipt and order view were archived byte for byte. Four intake
identities, five targets, one root, five binding edges and the lifecycle above
remain intact. Documentation impact is `UpdateRequired`. NIST SSDF and
CWE Top 25 remain applicable. SBOM and any VEX belong to separate technical
verification. This intake review does not satisfy FA-001 or T068. Build,
runtime tests and baseline approval were outside scope. Home Baseline
position 8 remains `Blocked`.
