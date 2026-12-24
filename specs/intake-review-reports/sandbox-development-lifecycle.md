# Unabhängige Prüfung der Sandbox-Reihe / Independent sandbox series review

**Ready · Series · learner-a11y-bilingual-series · 2026-12-24T15:16:24Z**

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
  `a722c9f7-520c-4a3e-bd2e-7a44a110cbb7`, SHA-256 `fb4bb972e16ffaecd047d2df897bd3cb5793313ed0a0a92a24c7ae5a9ce91239`
- [Ergebnis / Result](../intake-review-results/sandbox-development-lifecycle.json)
  · Schema 1.1 · Basis / base `1eebe622817d3644a4e417fb019dcb19016dff11`
- [Vorgänger / Predecessor](../../specs/intake-review-archive/1e5f9af8-418f-4a31-883b-7ead19fb8502/552019c9-406f-4b51-bd1d-1b80684e77c5/result.json)
  `1e5f9af8-418f-4a31-883b-7ead19fb8502`
- [Änderungsprotokoll / Change record](../../specs/intake-authoring-operations/552019c9-406f-4b51-bd1d-1b80684e77c5/proposal.json)
  SHA-256 `403a58ed0e1d3fc57739088e5025b1a41b0eaeb3789586d85521b7e9bea5747c`
- [Manifest](../intake-series/sandbox-development-lifecycle/manifest.json)
  SHA-256 `99798f1de5d6d7ca499023bafa5ddb5090e5182c5dae9abfa9ff6f8612952ac0`
- [Serienbeleg / Series receipt](../intake-series/sandbox-development-lifecycle/receipt.json)
  SHA-256 `696b94622ef7fabd4015a7612f7c0dcaaf12accfc4f47ad8e88ffe9340552afa`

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

| Position | Quellen / Sources | Erneuerte Verweise / Updated references | Aktiver Beleg / Active receipt | SHA-256 |
|---:|---:|---:|---|---|
| 2 | 96 | 2 | `44dca4af-7262-4336-8144-1b400a0794eb` | `eedbdba16f6f60dea409fd2d465c4d83c58951b2ad4232195e620145240897d7` |
| 3 | 28 | 0 | `3d11765e-2306-4c76-b8f7-689d8770928d` | `ed0f45eae32326faac9fbd3957f64092c43959e187416c978ed44fb2d7f2d9b0` |
| 4 | 102 | 2 | `a98803b5-fb68-403b-aee8-d30233dbd87f` | `2f1809d930f95102e8512c30f13a38af39c168e3ca26a398b59a5c9a453ddef8` |
| 5 | 97 | 2 | `1ba6243a-c69e-477d-a678-0af9ef7b92ba` | `66814f0e36cfe4dc89bf9c583ae743a1b592ec953dfaa75219824370d951d6c9` |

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
Versionswechsel schließt keine offenen Paketbefunde. Die 323 Bindungen stimmen überein. Sechs Verweise an den Positionen 2, 4 und 5 betreffen zwei Workflows. Position 3 bleibt bytegleich. Die Wartungsprüfung lädt die vollständige Git-Historie für den Vergleich der alten Dateiversionen und speichert keine Anmeldedaten im Checkout. Die Linkprüfung bindet drei Archivberichte über Prüfsummen und prüft Kopien im ursprünglichen Verzeichnis. Der Erfolg des CI-Laufs bleibt separat zu belegen.

EN: The dependency changes follow the version policy. Both base images use
fixed digests. The build retains shared utilities and removes the Go
compiler outside go and all. The registry covers 30 version arguments in
29 groups plus one profile selector. Final image evidence is still required.
A version change alone cannot close package findings. All 323 bindings match. Six references at positions 2, 4 and 5 changed for two workflows. Position 3 is byte-identical. Maintenance checks fetch full Git history for historical file comparisons and disable checkout credential persistence. The link check verifies three archived reports by digest and checks copies in the original directory. CI success requires separate evidence.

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
