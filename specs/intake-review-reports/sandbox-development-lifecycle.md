# Unabhängige Prüfung der Sandbox-Reihe / Independent sandbox series review

**Ready · Series · learner-a11y-bilingual-series · 2026-12-24T14:52:13Z**

DE: Ein unabhängiger Prüfer hat die fünf Lastenhefte und ihre Übergaben
geprüft, ohne an der Erstellung der neuen Belege mitzuwirken. Die Texte
beschreiben einen nachvollziehbaren Auftrag. Kein offener Befund im
Anforderungsreview, keine offenen Fragen und keine angenommenen Risiken.
Die Freigabe des Images und die Abnahme von Feature 004 bleiben offen.

EN: An independent reviewer who did not prepare the revised receipts
checked all five requirements documents and their handoffs. The work
is defined clearly. No open review findings, questions or accepted
risks. Image approval and Feature 004 acceptance remain open.

| Ziele / Targets | Workers | Critical | High | Medium | Low |
|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 0 | 0 | 0 | 0 |

## Festgehaltener Stand / Reviewed revision

- [Auftrag / Request](../intake-review-requests/sandbox-development-lifecycle.json)
  `1e5f9af8-418f-4a31-883b-7ead19fb8502`, SHA-256 `dc7c2fabd29efa1394104a39821adf2e7258202d3e1befc75121a3fdcee4d56f`
- [Ergebnis / Result](../intake-review-results/sandbox-development-lifecycle.json)
  · Schema 1.1 · Basis / base `e2454fd941e601a34ddd9536fa91716e7a7fcb10`
- [Vorgänger / Predecessor](../../specs/intake-review-archive/b06c4979-63cd-40ce-8b9e-8ebe618ea4d5/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/result.json)
  `b06c4979-63cd-40ce-8b9e-8ebe618ea4d5`
- [Änderungsprotokoll / Change record](../../specs/intake-authoring-operations/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/proposal.json)
  SHA-256 `ab1a43da33686bee8075783c0ca2d469e5ae10a2c18f7c40bd5798a889035023`
- [Manifest](../intake-series/sandbox-development-lifecycle/manifest.json)
  SHA-256 `2c2ff95666223ab20e2531f02fdc5882106610078eeabc055237a15c9bf548c3`
- [Serienbeleg / Series receipt](../intake-series/sandbox-development-lifecycle/receipt.json)
  SHA-256 `7687470cca5e4d59263c1e06e51459580ca303eb1a3e4d91f0b715ea29959430`

DE: Der neue Auftrag ersetzt das oben verlinkte frühere Urteil. Die
Prüfsummen schließen die lokalen Änderungen seit dem Basiscommit ein.
Jeder aktive Beleg führt zuerst den unveränderten Vorgängertext und
danach die bisherigen Quellen in derselben Reihenfolge. Die Identität
jedes Auftrags bleibt erhalten. Archiv und Eingabekopie jedes früheren
Belegs stimmen bytegenau überein.

EN: This review supersedes the linked previous decision. Hashes cover
local changes since the base commit. Each active receipt lists its
unchanged predecessor text first, followed by existing sources in their
original order. Intake identities are unchanged. Each previous receipt
matches its archived copy byte for byte.

| Position | Quellen / Sources | Erneuerte Verweise / Updated references | Neuer Beleg / New receipt | SHA-256 |
|---:|---:|---:|---|---|
| 2 | 95 | 7 | `6da76dc4-d269-494a-9d31-24708f56556c` | `883803b223c64c2d0651b6c7804cc45399d46de3f13b27f054859ea0f02a0055` |
| 3 | 28 | 4 | `3d11765e-2306-4c76-b8f7-689d8770928d` | `ed0f45eae32326faac9fbd3957f64092c43959e187416c978ed44fb2d7f2d9b0` |
| 4 | 101 | 7 | `1fe2fc94-d7ca-4a28-b850-a9b3e5275c69` | `61ceeacbe5d9d85dd5ba3787aba4b1e15da14bdcb9dfe0c860c95bdb884ffd38` |
| 5 | 96 | 7 | `3392f268-4c99-45b4-bc3c-0bb44b631556` | `f07ee60c7daf5e6b999025db73253beb2170c90a021258521de26b08e22eb0f0` |

## Ergebnis je Auftrag / Assessment by target

1. **GSDB · Completed.** Die archivierte Prüfung der generischen
   Sicherheitsbasis liefert eine Matrix für zwölf Checklisten und
   priorisierte Lücken. Die historischen Folgekommandos bleiben im Archiv.
   / The archived assessment of the generic security baseline supplies
   a twelve-checklist matrix and prioritized gaps. Its prompts stay historical.
2. **Härtung / Hardening · Eligible.** Einziger Kandidat. 50 Delta-IDs,
   85 % Zweigabdeckung je kritischem Modul und 80 % Schnittstellenabdeckung
   sind prüfbar. Für geänderte Schnittstellen sind positive und negative
   Fälle vorgeschrieben. Messlücken bleiben offen. / Sole candidate. The
   50 delta IDs, 85% branch coverage per critical module, 80% interface
   threshold and both test outcomes for changed interfaces are testable.
   Missing measurements stay open.
3. **Update · Blocked.** Der gemeinsame Auftrag für Ubuntu, OpenCode Web und
   die Sprachauswahl übernimmt die Härtung. FU-001 bis FU-023 und FA-001 bis
   FA-012 binden sieben Profile und trennen Entwicklungswerkzeuge von der
   gemeinsamen Infrastruktur. / The joint update inherits hardening. Its
   23 requirements and 12 acceptance criteria distinguish seven profiles,
   development tools and shared infrastructure.
4. **Selbstprüfung / Independent acceptance · Blocked.** Die Prüfung setzt
   Härtung und Update voraus. Je Plattform und Profil braucht sie die
   gemeinsame Quellrevision, das konkrete Image, die lokale Web-Anmeldung
   und eine synthetische Aktion. Ein CLI-Test allein genügt nicht. / Both
   hardening and update are prerequisites. Each platform and profile needs
   the same source revision, exact image, local authenticated web access
   and a synthetic action. Command-line tests alone cannot establish this.
5. **Selbstbau / Self-build · Blocked.** Erst nach der unabhängigen Abnahme
   dürfen Lernende dem freigegebenen Ablauf folgen. Fork oder institutionelle
   Kopie bleiben Standard. Vorlagenaktivierung und Rechteprüfung bleiben
   getrennt. / Independent acceptance precedes learner self-build. A fork
   or institutional copy remains the default. Template activation and rights
   review require separate decisions.

## Reihe, Quellen und Grenzen / Series, sources and limits

DE: Die einzige Wurzel ist Position 1. Alle fünf verbindlichen Übergaben
laufen vorwärts, von 1 zu 2, von 2 zu 3 und 4, von 3 zu 4 und von 4 zu 5.
Der Index, die Reihenfolge und der deutsche Namensstandard mit einer
Ausnahme für Position 5 stimmen überein. Das Schema 2.0 führt vier Rollen
und sechs Sammlungen. Die aktiven Texte erklären die nötigen Grundkenntnisse,
Begriffe und Folgeschritte zuerst auf Deutsch und dann auf Englisch.
Die Reihenfolge ist ohne Diagramm verständlich. Dies ist keine Prüfung
mit Lernenden oder Bestätigung der Barrierefreiheit.

EN: Position 1 is the only root. The five mandatory handoffs run forward
from 1 to 2, 2 to 3 and 4, 3 to 4, and 4 to 5. The index, order and German
naming convention agree, including one legacy name at position 5. Schema
2.0 defines four roles and six collections. The active texts explain prior
knowledge, terms and next steps in German followed by English. The order
can be understood without a diagram. Learner testing and accessibility
approval remain separate.

DE: Die Paketänderungen passen zur Versionspflege. Die beiden Basisimages
sind an feste Prüfsummen gebunden. Der Build übernimmt die gemeinsamen
Werkzeuge und entfernt den Go-Compiler außerhalb von go und all. Das
Register umfasst 30 Versionsargumente in 29 Gruppen und einen Profilwähler.
Die Texte fordern weiterhin Nachweise am endgültigen Image. Ein
Versionswechsel schließt keine offenen Paketbefunde. Die 25 Änderungen an 320 Bindungen betreffen sieben Dateien. Die CI prüft die beiden älteren Berichte anhand ihrer Prüfsummen und wertet relative Links im ursprünglichen Verzeichnis aus.

EN: The dependency changes follow the version policy. Both base images use
fixed digests. The build retains shared utilities and removes the Go
compiler outside go and all. The registry covers 30 version arguments in
29 groups plus one profile selector. Final image evidence is still required.
A version change alone cannot close package findings. The 25 changes across 320 bindings involve seven files. CI checks the two earlier reports against fixed hashes and resolves their links in the original directory.

DE: Die grafische Nutzung bleibt auf lokales OpenCode Web beschränkt.
Keine SSH-Anmeldung am Container, keine Editorverbindung und keine
Übernahme von Host-Zugangsdaten. Die Anleitungen verlangen synthetische
Daten und einen sicheren Stopp bei Auditfehlern. Datenbankmetadaten
belegen keine Sitzung. Die vorbereiteten Befehle bleiben auf
`LocalImplementation` begrenzt. Der aktuelle Lieferauftrag betrifft
allein diese Änderung. Er gibt keine Folgearbeit und keinen Betrieb frei.

EN: Local OpenCode Web remains the only graphical interface. No container
SSH login, remote editor connection or host credential forwarding. The
instructions require synthetic data and a safe stop on audit failure.
Database metadata cannot prove session coverage. Prepared commands retain
the `LocalImplementation` boundary. The separate delivery instruction
applies to this change only and grants no future execution or runtime approval.

## Nächster Schritt / Next action

DE: Serienstatus ausschließlich lesen. EN: Inspect series status read-only.

```text
$speckit-intake-series-status specs/intake-series/sandbox-development-lifecycle/manifest.json
```
