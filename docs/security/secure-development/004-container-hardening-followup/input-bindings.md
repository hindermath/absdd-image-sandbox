# Eingabebindungen für Feature 004 / Feature 004 input bindings

## 26.12.2026 · Mac C · T075

DE: Ausgangspunkt ist `9d63f0413d431869c86156b70de88aa78ba99bf8` mit
lokalem Test- und Dokumentationsstand. Der Vertrag behält seinen
Planungsbezug `82a3393`. Der [Status](gate-status-2026-12-26.json)
trennt diesen Bezug vom Arbeitsstand. Die 25 Vertragsquellen werden als
Rohbytes und mit LF-Zeilenenden geprüft. Die [Teständerungen](daybreak-source-amendment.json)
und [Teilwerte](mac-c-measurement-2026-12-26.json) ergänzen die historischen
Modul- und Modusdateien. [Build](platform-macos.md) und [Lieferkette](supply-chain-evidence.md)
weisen die Grenzen des Imagebezugs aus.

Q1 prüft in Bash und PowerShell die Konfiguration, fünf Autorenbelege,
Manifest, Serienbeleg und Review. Die vier aktiven Belege umfassen
96 + 28 + 102 + 97 = 323 Bindungen. Eine Wurzel und fünf Kanten.
Die Reihenfolge bleibt Completed, Eligible, dreimal Blocked. Der Review
`a722c9f7-520c-4a3e-bd2e-7a44a110cbb7` betrifft die Serie. Kein
Receipt wurde erneuert und keine Folgearbeit gestartet.

EN: The base is `9d63f04` plus local test and documentation changes.
The status file distinguishes the contract's planning reference `82a3393`
from this working copy. Verify the 25 contract inputs as raw bytes and
LF-normalised text. Test amendments and partial measurements supplement
historical catalogs. Platform and supply-chain records delimit image claims.

Q1 checks configuration, five authoring receipts, manifest, series receipt
and review in Bash and PowerShell. The four active receipts contain 323
bindings. One root, five edges. The order stays Completed, Eligible and
three Blocked. The review ID above covers the series. No receipts were
renewed and no follow-on activity started.

## 2026-12-24 · Nach CI-Korrektur / After CI correction · Q1 Ready

DE: Der [Folgevorgang](../../../../specs/intake-authoring-operations/552019c9-406f-4b51-bd1d-1b80684e77c5/proposal.json)
bindet die Positionen 2, 4 und 5 an zwei aktualisierte CI-Dateien.
Der Wartungstest braucht die Git-Historie zum Vergleich mit `e2454fd`.
Die Linkprüfung behandelt auch den dritten eingefrorenen Bericht am
ursprünglichen Ort. Drei neue Vorgängerbelege erhöhen die Zahl der
Verweise auf 96 + 28 + 102 + 97 = 323. Beleg 3 und alle Texte bleiben gleich.
Der [unabhängige Review](../../../../specs/intake-review-reports/sandbox-development-lifecycle.md)
`a722c9f7-520c-4a3e-bd2e-7a44a110cbb7` bestätigt fünf Ziele ohne
Befunde, Fragen oder Risikoannahmen. Die Reihenfolge und der Umfang der
Lieferung bleiben gleich. Die Abnahme des Images bleibt offen.

EN: Positions 2, 4 and 5 now reference two updated CI workflows. The
maintenance suite needs Git history to compare files with `e2454fd`.
The link check also uses the original location for the third frozen
report. Three new predecessor references bring the total to 323.
Receipt 3 and all intake texts remain unchanged. The independent review
confirmed all five targets with no findings, open questions or accepted
risks. Delivery scope and order remain unchanged. Image acceptance is open.

| Datei / File | SHA-256 |
|---|---|
| `specs/intake-authoring-receipts/secure-development-container-hardening.json` | `eedbdba16f6f60dea409fd2d465c4d83c58951b2ad4232195e620145240897d7` |
| `specs/intake-authoring-receipts/sandbox-secure-development-selbstpruefung.json` | `2f1809d930f95102e8512c30f13a38af39c168e3ca26a398b59a5c9a453ddef8` |
| `specs/intake-authoring-receipts/learner-fork-self-build-sandbox.json` | `66814f0e36cfe4dc89bf9c583ae743a1b592ec953dfaa75219824370d951d6c9` |
| `specs/intake-authoring-receipts/sandbox-feature-update-ubuntu2604-opencode-web-msl.json` | `ed0f45eae32326faac9fbd3957f64092c43959e187416c978ed44fb2d7f2d9b0` |
| `specs/intake-series/sandbox-development-lifecycle/manifest.json` | `99798f1de5d6d7ca499023bafa5ddb5090e5182c5dae9abfa9ff6f8612952ac0` |
| `specs/intake-series/sandbox-development-lifecycle/receipt.json` | `696b94622ef7fabd4015a7612f7c0dcaaf12accfc4f47ad8e88ffe9340552afa` |
| `specs/intake-review-requests/sandbox-development-lifecycle.json` | `fb4bb972e16ffaecd047d2df897bd3cb5793313ed0a0a92a24c7ae5a9ce91239` |
| `specs/intake-review-results/sandbox-development-lifecycle.json` | `a92faee9590e09ccb79c1fd8161870b044b9308a0a1df074d3e3cea8739a6f38` |
| `specs/intake-review-reports/sandbox-development-lifecycle.md` | `4dbc351ff0b1bb5fc495cc49bc3a00624b3b52d89c1d3d87403c76aca2879d06` |
| `specs/intake-authoring-operations/552019c9-406f-4b51-bd1d-1b80684e77c5/operation.json` | `f49231675ccd47b815a5fb57da40570cc2b4440b5c1c6b1c68a5feeb0b98f258` |
| `specs/intake-authoring-operations/552019c9-406f-4b51-bd1d-1b80684e77c5/proposal.json` | `403a58ed0e1d3fc57739088e5025b1a41b0eaeb3789586d85521b7e9bea5747c` |

## 2026-12-24 · Vor der CI-Korrektur / Before CI correction

DE: Der [Vorgang](../../../../specs/intake-authoring-operations/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/proposal.json)
erneuert die Belege der Positionen 2 bis 5. Alle vier Texte und ihre IDs
bleiben gleich. Zu 22 Verweisen auf sechs Paketquellen kamen drei
Verweise auf die Linkprüfung im Dokumentationsworkflow. Die Prüfung
verwendet für zwei unveränderte Archivberichte den ursprünglichen
Linkkontext. Die bisherigen Belege und Texte sind bytegleich archiviert.
Jeder Vorgänger steht als erste Quelle im neuen Beleg. Damit stimmen
95 + 28 + 101 + 96 = 320 aktive Bindungen. Position 1 bleibt abgeschlossen.

EN: The operation renews receipts at positions 2 through 5. All four texts
and identities remain unchanged. The update covers 22 references to six
dependency inputs and three references to the documentation workflow.
Two archived reports retain their original bytes and link context.
Each new receipt lists its archived predecessor first. All 320 active
bindings match. The first position remains completed.

DE: Der [unabhängige Serienreview](../../../../specs/intake-review-archive/1e5f9af8-418f-4a31-883b-7ead19fb8502/552019c9-406f-4b51-bd1d-1b80684e77c5/report.md)
`1e5f9af8-418f-4a31-883b-7ead19fb8502` ist Ready für fünf Ziele ohne
Befunde, Fragen oder Risikoannahmen. Bash und PowerShell bestätigten
Konfiguration, Einzelbelege, Vorgang, Manifest, Serienbeleg und Ergebnis.
Die Statusprüfung ließ 1.563 Dateien unter specs und .specify sowie den
Git-Status unverändert. Eine Wurzel, fünf Kanten und nur Position 2 als
Kandidat bleiben erhalten. MergeAndSync gilt für diese Lieferung.
Abnahmen, Betriebsfreigaben und spätere Ausführungsrechte bleiben getrennt.

EN: The independent series review is Ready for five targets with no
findings, questions or accepted risks. Bash and PowerShell confirmed
configuration, receipts, operation, manifest and review result. The
read-only status check preserved 1,563 file hashes and Git status.
One root, five edges and position 2 as the only eligible target remain.
MergeAndSync applies to this delivery only. Product approval, runtime
activation and later execution authority remain separate.

| Datei / File | SHA-256 |
|---|---|
| `specs/intake-authoring-receipts/secure-development-container-hardening.json` | `883803b223c64c2d0651b6c7804cc45399d46de3f13b27f054859ea0f02a0055` |
| `specs/intake-authoring-receipts/sandbox-feature-update-ubuntu2604-opencode-web-msl.json` | `ed0f45eae32326faac9fbd3957f64092c43959e187416c978ed44fb2d7f2d9b0` |
| `specs/intake-authoring-receipts/sandbox-secure-development-selbstpruefung.json` | `61ceeacbe5d9d85dd5ba3787aba4b1e15da14bdcb9dfe0c860c95bdb884ffd38` |
| `specs/intake-authoring-receipts/learner-fork-self-build-sandbox.json` | `f07ee60c7daf5e6b999025db73253beb2170c90a021258521de26b08e22eb0f0` |
| `specs/intake-series/sandbox-development-lifecycle/manifest.json` | `2c2ff95666223ab20e2531f02fdc5882106610078eeabc055237a15c9bf548c3` |
| `specs/intake-series/sandbox-development-lifecycle/receipt.json` | `7687470cca5e4d59263c1e06e51459580ca303eb1a3e4d91f0b715ea29959430` |
| `specs/intake-review-requests/sandbox-development-lifecycle.json` | `dc7c2fabd29efa1394104a39821adf2e7258202d3e1befc75121a3fdcee4d56f` |
| `specs/intake-review-results/sandbox-development-lifecycle.json` | `2222de24e5c5604fcb3b7b9ba1efe839e000140d2287a626f93d4cb205264e4e` |
| `specs/intake-review-reports/sandbox-development-lifecycle.md` | `b9acf4bf7a58a1cdbefc67896ee00b9a176d073e0c276821585c77fdf027f4de` |
| `specs/intake-authoring-operations/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/operation.json` | `1653681034560ca0762240bd88339728bcea485eac02a64a818790248c65860c` |
| `specs/intake-authoring-operations/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/proposal.json` | `ab1a43da33686bee8075783c0ca2d469e5ae10a2c18f7c40bd5798a889035023` |

## Vor der Erneuerung / Before renewal · 24.12.2026 · Q1 Open

DE: Nach den [Paketkorrekturen](supply-chain-evidence.md) stimmen 294 von
316 aktiven Quellbindungen. Die Positionen 2, 3, 4 und 5 haben jeweils
6, 4, 6 und 6 Abweichungen. Alle vier binden Dockerfile, Pin-Register,
Dependabot-Konfiguration und Update-Policy. Hinzu kommen für 2, 4 und 5
das Lernendenprofil und test_toolchain_version_pins.py. Vor weiterer
Q1-Abnahme sind ein autorisierter Abgleich und ein unabhängiger
Serienreview erforderlich. Die alten Belege sind unverändert.

EN: After dependency changes 294 of 316 active source bindings match.
Positions 2 through 5 differ in 6, 4, 6 and 6 entries. All four bind the
Dockerfile, pin registry, Dependabot configuration and update policy.
Positions 2, 4 and 5 also bind the learner profile and the pin test.
Prior receipts remain intact. Q1 needs authorized reconciliation and
an independent series review before acceptance.

## 2026-12-24 · Vor den Paketkorrekturen / Before dependency changes

DE: Die [Quellenänderung](daybreak-source-amendment.json) bindet die
aktuellen Sicherheitskorrekturen und die historische Coverage getrennt.
Der [Prüfbericht](daybreak-remediation.md) erklärt die Messgrenzen.
Die Intake-Quellen bleiben durch diese Codeänderungen unberührt.
EN: The source amendment distinguishes current security changes from
historical coverage. The linked report explains measurement limits.
These code changes do not alter the intake sources.

## 2026-12-23 · Q1 · Historische Prüfung / Historical review

**DE · Ready.** Nach der Zugangsentscheidung sind die drei
[Änderungen](../../../../specs/intake-authoring-operations/318fda04-fa67-46eb-af99-b495d861f8d6/proposal.json) für Härtung,
Selbstprüfung und Selbstbau nachvollziehbar. Im
[unabhängigen Serienreview](../../../../specs/intake-review-archive/b06c4979-63cd-40ce-8b9e-8ebe618ea4d5/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/report.md) wurden alle fünf Ziele
geprüft. Auftrag und [Ergebnis](../../../../specs/intake-review-archive/b06c4979-63cd-40ce-8b9e-8ebe618ea4d5/fcaec66d-af51-4c3f-9a32-33d67f0a78a4/result.json) tragen die Kennung
`b06c4979-63cd-40ce-8b9e-8ebe618ea4d5`. Der vorige Stand ist im [Archiv](../../../../specs/intake-review-archive/5b82cdb3-237f-5d68-8a1c-7f5e70207f8e/318fda04-fa67-46eb-af99-b495d861f8d6/result.json)
erhalten. Die Sperre wegen der fünf geänderten Quellen ist behoben.

Die vier aktiven Lastenhefte binden 94, 27, 100 und 95 Quellen. Alle 316
Bindungen stimmen. Die drei geänderten Texte binden jeweils zusätzlich
die Zugangsentscheidung. Positionen 1 und 3 sind unverändert. Bash und
PowerShell bestätigten Konfiguration, fünf Einzelbelege, neuen Vorgang,
Manifest, Serienbeleg und Review. Die beiden Reihenansichten stimmen.
Eine Wurzel, fünf Kanten und genau ein Kandidat bleiben erhalten.
Der historische Vorgang vom 19. Dezember enthält nur `newTargetSha256`.
Der heutige Validator verlangt auch `normalizedSha256`. Der neue Vorgang
enthält beide Werte. Die alten Dateien blieben unverändert.

**EN · Ready.** The linked change record covers hardening, independent
acceptance and learner self-build. A separate reviewer assessed all five
targets. Request and result share the ID above. The archive preserves
the earlier review. The five changed sources now match the refreshed records.

The four active intakes bind 94, 27, 100 and 95 sources. All 316 bindings
match. The three changed texts each add the access decision as a source.
Positions 1 and 3 are unchanged. Bash and PowerShell verified the configuration,
five receipts, new operation, manifest, series receipt and review. Both order
views match. One root, five edges and a single candidate remain. The historical
19 December proposal used only `newTargetSha256`. The current validator also
requires `normalizedSha256`. The new proposal includes both. Earlier records
remain unchanged.

DE: Basis `1aec1005568697fa720a5a505218f6446b1b589b` mit lokalen Änderungen. Kein Start, keine
Plattformabnahme oder menschliche Freigabe. T059–T061 bleiben offen.
EN: Base revision above with local changes. No start, platform acceptance
or human approval. T059–T061 remain open.

| Datei / File | SHA-256 |
| --- | --- |
| `specs/intake-authoring-receipts/secure-development-container-hardening.json` | `e4a8f860c431098acae8df7ce2addc613b99c469dadbfd94b39a0837e12a7ec0` |
| `specs/intake-authoring-receipts/sandbox-secure-development-selbstpruefung.json` | `4b5b694e5675741f50259548e680a7be38a26c6cf61438a3500866a57e62b2d5` |
| `specs/intake-authoring-receipts/learner-fork-self-build-sandbox.json` | `7b0e9e196b94f807aa7567a9a23fd39a906af9cc88c0c9171f7a06d21a2e2aea` |
| `specs/intake-series/sandbox-development-lifecycle/manifest.json` | `91143f0113d8e873c401dc272a23a4ce5545c21eb6a67bd29fa5476ba1d69bbc` |
| `specs/intake-series/sandbox-development-lifecycle/receipt.json` | `b272b0add4fd7e9cdcbc6cff502d2988ddc50ffd2118d746d55793d8e4b964a0` |
| `specs/intake-review-requests/sandbox-development-lifecycle.json` | `6456675ba02412bb9b2e78f8e4631a9be4b7f3853a33b90dd793412e4a6c388a` |
| `specs/intake-review-results/sandbox-development-lifecycle.json` | `2577b29d170acd013985f8a679061e850bd1075d246bbaf299ba84df42033485` |
| `specs/intake-review-reports/sandbox-development-lifecycle.md` | `5160976116a3a8d7231ab2bad9a7f765f666c6deb4c5f08e2209b5a1e7a45d00` |
| `specs/intake-authoring-operations/318fda04-fa67-46eb-af99-b495d861f8d6/operation.json` | `2901bd26ee8b5a5e941516579b623c214d26ca684f1dc102b33c44db354a8a06` |

## 2026-12-23 · Q1 vor Erneuerung / Q1 before renewal

**Open / Blocked.** Die [Entscheidung](../../../architecture/004-container-hardening-followup/context-and-decisions.md)
ersetzt die Attach-Pflicht für Feature 004. Der frühere Q1-Nachweis unten
gilt für den Stand davor. Fünf geänderte Quellen betreffen je drei
Intake-Belege. Der Validator meldet pro betroffenem Beleg Exit 2.
Lastenhefte, Receipts und Serienreview bleiben unverändert. Die geänderten
Hashwerte im Gate-Vertrag binden nur die aktuellen Dateien und erneuern
keine Freigabe. Vor dem nächsten Q1-abhängigen Lauf muss der Maintainer
die betroffenen Aufträge und ihre Quellbindungen abgleichen und die
Reihe erneut unabhängig prüfen lassen.

**Open / Blocked.** The access decision supersedes the Feature 004 attach
requirement. The earlier Q1 result below predates this change. Each of five
changed sources affects three receipts. The validator returned exit 2 for
each affected receipt. Original intakes, receipts and series review remain
unchanged. Gate hashes bind current files only. Before the next Q1-dependent
run, the maintainer must reconcile affected requirements and source bindings
and obtain a fresh independent series review.

| Geänderte Quelle / Changed source | Betroffene Belege / Affected receipts |
| --- | --- |
| `README.md` | A, B, C |
| `docs/security/toolchain-followups-2026-10-25.md` | A, B, C |
| `docs/fuer-lernende/README.md` | A, B, C |
| `docs/fuer-lernende/entwickler-kurzpfad.md` | A, B, C |
| `docs/fuer-lernende/troubleshooting.md` | A, B, C |

- A · `secure-development-container-hardening`
- B · `sandbox-secure-development-selbstpruefung`
- C · `learner-fork-self-build-sandbox`

## Q1 · Mac C · 2026-12-23 · Vorher / Before

DE: Auf Basis von `6e25a85` stimmen die 313 Quellbindungen der vier
aktiven Aufträge. Bash und PowerShell bestätigten die fünf Zielbelege und
die Lebenszyklusreihe. Die Tabelle vom 19. Dezember bleibt der Bezug.
Kein Beleg wurde erneuert. Die lokalen Änderungen an Tests und Dokumentation
werden über die [Messung](secure-coding-review.md) und den
[Gate-Vertrag](../../../../specs/004-container-hardening-followup/gate-requirements.json)
getrennt nachgewiesen. Das Feld `gitHead` im Gate-Vertrag gehört zur
historischen Vertragsprüfung. Es bezeichnet keinen freigegebenen
Auslieferungsstand. Die Hashwerte unter `sourceBindings` beziehen sich
auf den aktuellen Inhalt der 22 Dateien im Arbeitsverzeichnis.

EN: At base `6e25a85`, all 313 source bindings of the four active requests
matched. Bash and PowerShell validated the five target receipts and the
lifecycle series. The December 19 table remains the reference. No receipt
was renewed. The measurement and gate contract separately identify local
test and documentation changes. The contract's `gitHead` identifies the
historical contract review. It grants no release approval. Its
`sourceBindings` hashes refer to the current contents of 22 worktree files.

## T001 · 2026-12-19

DE: Der Owner genehmigte das Update der vier aktiven Lastenhefte und die
unabhängige Prüfung der ganzen Reihe. Die [Operation](../../../../specs/intake-authoring-operations/df1160c6-789b-4eb4-8efe-f5c902ddb474/proposal.json)
bindet die alten und neuen Hashwerte samt Archivpfaden. Die erste Position
blieb unverändert. Alle 313 Quellbindungen der vier aktiven Aufträge stimmen.
Bash und PowerShell bestätigten Konfiguration, fünf Receipts, Manifest,
Serienreceipt und [Vollreview](../../../../specs/intake-review-archive/5b82cdb3-237f-5d68-8a1c-7f5e70207f8e/318fda04-fa67-46eb-af99-b495d861f8d6/report.md).
Beide Reihenansichten verweisen auf dieselben fünf Ziele. Eine Wurzel und
fünf Abhängigkeiten ergeben Completed, Eligible und dreimal Blocked.
Der Review schließt IR1101 und IR1102. Er erlaubt keine Laufzeitfreigabe.

EN: The owner authorized four active updates and an independent full review.
The operation records both sets of hashes and byte-preserving archives.
Position one is unchanged. All 313 active source bindings match. Both shells
validated the configuration, five receipts, manifest, series receipt and full
review. Both order views resolve to the same targets. One root and five edges
retain Completed, Eligible and three Blocked members. IR1101 and IR1102 were
resolved. This review grants no runtime approval.

| Datei / File | ID | Quellen / Sources | SHA-256 |
|---|---|---:|---|
| `specs/intake-authoring-receipts/gsdb-spec-kit-intensivpruefung.json` | 45ec1d16-8b48-4883-87a0-b57da62824d8 | 3 | `ff23faf347a2353bf223700d3aa40edc5cf424af75403bffc5fe9ca61f7cefb7` |
| `specs/intake-authoring-receipts/learner-fork-self-build-sandbox.json` | cb9b3fd0-1ad4-50ac-8e11-7b9b26081efe | 94 | `651c3bf37d4054b597225d86deec61f65afd4cfc124a8ee7dca35f3e87ff761f` |
| `specs/intake-authoring-receipts/sandbox-feature-update-ubuntu2604-opencode-web-msl.json` | d2ef7100-c150-57f4-9958-a845a7025425 | 27 | `cae86bccee3dc194e5bcacddd1d4f6ed73dd20cc6b89421e900d6523a8a02965` |
| `specs/intake-authoring-receipts/sandbox-secure-development-selbstpruefung.json` | 7d2b5319-1386-5a2d-9906-945f1f0a65e0 | 99 | `6a9ce35d5690d5e59e94625c7b13bd9f086e3c3df0c108119213f6b51458c0e6` |
| `specs/intake-authoring-receipts/secure-development-container-hardening.json` | e8db3bca-90c2-507a-8e07-52104ce2857d | 93 | `7d96be74e67024cd4278ec388099b403dc7b48b55a1bc0ce90f290909fcd95a8` |
| `specs/intake-series/sandbox-development-lifecycle/manifest.json` | 65371068-4b1d-4465-9ce7-120e6b15b926 | – | `f952bcff4ac93ffcd8d5c1feec38b0cc91f035c67e0605471f5c91b33522e023` |
| `specs/intake-series/sandbox-development-lifecycle/receipt.json` | f002082f-cc8a-518a-a710-ecb0d683d493 | – | `db8425b19094aad9fca3ec1911d58efd8ad2bcc96709e44f9c4fb221df696dce` |
| `specs/intake-review-requests/sandbox-development-lifecycle.json` | 5b82cdb3-237f-5d68-8a1c-7f5e70207f8e | – | `eb2ebcd4a66629c347a802f751e14ea14a2d8f4943b7346c7466448b8b289dce` |
| `specs/intake-review-results/sandbox-development-lifecycle.json` | 5b82cdb3-237f-5d68-8a1c-7f5e70207f8e | – | `27ac1ec43a84425e7171606617227fabd78e9e0e7fb7b02f4f7551addbd15c92` |
| `specs/004-container-hardening-followup/spec.md` | – | – | `b56f191d211d2d2fb7f2457734d05499b4c61bd88b90b9c9e61c0de773b2ad45` |
| `specs/004-container-hardening-followup/plan.md` | – | – | `a7c8d8d67a59ba881a8a2c361687cbb33502dabe48de36387887340c30624479` |

## Historie / History


## Deutsch

**Prüfzeit:** 2026-10-31 13:44 UTC. **Git-Head:** `51757c98f6a872419be6b9ae4d33685fe0782b67` auf `codex/004-container-hardening-followup`. Die drei älteren, unversionierten Agent-Sitzungslogs waren bereits vor dieser Prüfung vorhanden; sie sind keine Intake-Quelle. Diese Prüfung ist T001 und ersetzt weder Intake-Autorenschaft noch einen unabhängigen Review.

| Eingabe | Aktuelle Identität und Zustand | SHA-256 der Datei |
| --- | --- | --- |
| Hardening-Intake-Receipt `specs/intake-authoring-receipts/secure-development-container-hardening.json` | Intake `a92a7ced-bbf3-4408-9754-7b739be19a41`; Receipt `71199876-8169-4f52-ab13-57213f4463b2`; `ReadyForReview`; 77 Quellen | `6dd378395037179ac12f059b9608e92b305c369542bec16b0ed60adc8f8f59b4` |
| Ubuntu/OpenCode-Intake-Receipt `specs/intake-authoring-receipts/sandbox-feature-update-ubuntu2604-opencode-web-msl.json` | Receipt `e97125cf-2cec-4286-be91-009424a8123c`; `ReadyForReview`; 11 Quellen | `bf6a752d5f2fcbbdceb06f9ca3f349e6c7151d62a1428ae769a9e2b598b885fa` |
| Selbstprüfungs-Intake-Receipt `specs/intake-authoring-receipts/sandbox-secure-development-selbstpruefung.json` | Receipt `3e964899-a59f-44dd-a35e-2bd2de6bc2de`; `ReadyForReview`; 83 Quellen | `8e8e0d6be4de1dccf1c7ae74f53e334b510a2e03302f6f52711b099983510ae3` |
| Reihenmanifest `specs/intake-series/sandbox-development-lifecycle/manifest.json` | Reihe `65371068-4b1d-4465-9ce7-120e6b15b926`; `Active`; fünf Ziele; Hardening `Eligible` | `6f3c90e8fe8165d8925c59241f06597f346aa24923d83717c6e764e958dfd0db` |
| Reihenreceipt `specs/intake-series/sandbox-development-lifecycle/receipt.json` | Receipt `2b1ab440-21e3-4158-8ee2-eb70227be4d3`; `Ready` | `88341c3454c98dc8880634817ed303f475dc89e6f390ccfa55e5ba60e41229ef` |
| Unabhängiges Reihenergebnis `specs/intake-review-results/sandbox-development-lifecycle.json` | Review `aa89a3d1-59a0-42bb-965b-1614e3758c04`; `Ready`; fünf Ziele; keine Findings im Review | `bb938648633a97bd9a7e544e2a3cd46cf7867ddcea52790d771719ad0bfb09ff` |
| Feature-Spezifikation `specs/004-container-hardening-followup/spec.md` | Raw SHA-256 stimmt mit `tasks.md` überein | `2b4c407f2900e1cb97e8c373804e4f66dfb32a5eef2b7ec25b238811801cdf25` |
| Feature-Plan `specs/004-container-hardening-followup/plan.md` | Raw SHA-256 stimmt mit `tasks.md` überein | `34237fd1cd790dc4fd218f5ed11e27792b4743ae71b64695fd5d67581ffa8f61` |

**Prüfung:** Die vorhandenen Bash-Validatoren für die drei Authoring-Receipts, das Reihenmanifest, das Reihenreceipt und das Reihenergebnis wurden vom Repository-Root ausgeführt; alle sechs lieferten Exit 0. Das Reihenergebnis band die aktuellen Ziel-Hashes und meldete `Ready`. `spec.md` und `plan.md` wurden zusätzlich roh mit SHA-256 gegen die in `tasks.md` genannten Werte geprüft. Keine Receipt-Datei oder Intake-Quelle wurde geändert.

**Historische Planungsangabe:** `tasks.md` nannte bei Erstellung das Hardening-Receipt `9c16f468-1871-4a4d-9bb7-3d6e50143e6f` mit 71 Quellen und das Review `5c452360-9bf7-44d9-84e0-10cae34e72ea` mit vier Zielen. Die aktuellen, gültig validierten Artefakte stammen aus einer späteren Reihenfortschreibung. Der Hardening-Zielhash `b90f4fe498c573d0e5e4036d01aaee76551195f5c2ffa82ae19abb05dadb9560` ist im aktuellen Manifest und Review gleich; die Feature-Spec und der Plan sind unverändert gebunden. Diese Abweichung ist dokumentierte Metadatenfortschreibung, keine stillschweigende Intake-Erneuerung durch T001. Die alten Kennungen bleiben historische Evidenz und dürfen nicht als aktuelle Autorität zitiert werden.

**Driftstopp:** Vor jeder abhängigen Gatebewertung die genannten Validatoren und Spec-/Plan-Hashes erneut prüfen. Bei geändertem Zielhash, fehlendem oder nicht `Ready` bewerteten Review, unklarer Reihenfolge oder widersprüchlichen Bindungen anhalten. T001 darf keine Receipts oder Intake-Quellen erneuern; dafür wären ein separat autorisiertes Intake-Update, Archivierung und ein neuer unabhängiger Vollreview nötig. Änderungen am Feature-Code, Katalog oder Image machen die jeweils betroffenen Tests und Nachweise erneut prüfpflichtig.

## English

At 2026-10-31 13:44 UTC, all three authoring receipts, the series manifest and receipt, and the independent series review passed their repository validators. The current review is `Ready` for five targets, and the hardening target remains `Eligible`. Raw hashes of the Feature 004 specification and plan match the values recorded in `tasks.md`. The table above gives current IDs and file hashes. The older 71-source receipt and four-target review named in the original task planning are historical; the later valid series update did not change the hardening target hash. T001 records the current authority and changes no intake source. Recheck bindings before dependent gates; stop on source or review drift and obtain a separately authorized update and independent full review before rebinding.

## T005: Vertragsprüfung vor Codeänderung / Contract review before code changes

DE: `scripts/lib/secure_development_hardening.py` setzt derzeit `FEATURE_DIR` fest auf `specs/003-secure-development-container-hardening` und verwendet die historischen `EXPECTED_BINDINGS` und `autonomous-run-gate-requirements.json`. Die öffentlichen Bash-/PowerShell-Einstiege übergeben bislang keine Feature-Auswahl. Das ist ein zu erhaltender Feature-003-Standard, kein Feature-004-Nachweis. T005 hat nur Quellcode und die vorhandenen Tests gelesen; weder Produktivcode noch Tests wurden hierbei geändert oder ausgeführt.

Vor T012 sind nach T006–T011 folgende isolierte Vertragsfälle in `gate-requirements.json` und Tests zu binden: gültiges Feature-004-Verzeichnis; fehlendes, absolutes oder aus dem Repository führendes Verzeichnis; fehlende oder alte Gate-Datei; exakte Statuskombinationen `Applicable`/`N/A`/`Open` gegenüber `Fulfilled`/`Partly Fulfilled`/`Not Fulfilled`/`Not Assessed`; Pflichtfelder für Owner, Reviewer, Restrisiko, Folgeaktion, Frist und Trigger; normalisierter Texthash gegenüber rohem Binärhash; veralteter Quellen-/Katalog-/Imagekontext; `All` mit fehlenden Pflichtnachweisen; Vorschau ohne Tests und Schreibzugriff. Ohne `--feature-directory`/`-FeatureDirectory` müssen die bestehenden Feature-003-Pfade, Exitklassen und historischen Fixtures unverändert gelten. Ein explizites Feature 004 darf nicht still auf Feature-003-Evidence zurückfallen.

EN: The current core fixes `FEATURE_DIR` to Feature 003 and uses its historical bindings and gate requirements. Existing public wrappers do not pass a feature selector. Preserve this default. Before T012, bind the listed positive and negative Feature 004 cases to reviewed inventories and gate requirements, including exact status combinations, required ownership fields, raw versus normalized hashes, stale context, missing evidence and write-free preview. Explicit Feature 004 selection must never fall back to Feature 003 evidence. T005 involved source and test reading only, with no production edit or test execution.

## Aktuelle Fortsetzung am 02.11.2026 / Current continuation on 2026-11-02

DE: Die vorherigen Abschnitte sind historische T001-/T005-Aufzeichnungen,
nicht die aktuellen Receipt- oder Reviewkennungen. Die autorisierte Operation
`f4aa58a9-39ce-4808-b373-89f557054ce4` bindet die sieben erklaerten PR-107-
Quellen neu, mit 19 bytegleichen Vorgaengerarchiven und unveraenderten
Intake-Texten. Aktuell: Hardening-Receipt
`1bc91192-2ccf-48b5-977c-d0ca0a957472` (79 Quellen), Selbstpruefung
`17aaf045-b6e1-4c67-b3df-5a386c46123a` (85) und Lernenden-Selbstbau
`9887132c-ac8a-49b8-b842-e20111114cfa` (81). Mit den elf unveraenderten
Update-Quellen sind 256 lokale Referenzen geprueft. Bash-/PowerShell-
Receipt-/Reihenvalidatoren bestanden; der unabhaengige Fuenf-Ziel-Review
`04d3e335-7b7a-494d-bc78-9587e1659572` ist Ready ohne Findings.

DE: Erst danach begann die gesondert beauftragte Mac-A-Teilmessung auf Basis
`e115fa863e754a83eff212c72f130f6f8543a988`. Neue Tests/Evidenz sind
uncommittet auf `codex/004-mac-a-coverage`. Das ist kein T053-Freeze und
keine Lieferung. [Aktueller Messbericht](mac-a-coverage-2026-11-02.md) und
[Plattformuebergabe](coverage-platform-handoff.md) trennen Messung, fehlende
Varianten und Startautoritaet. Anforderungen, 85/80 und der fuenfgliedrige
Lifecycle bleiben unveraendert. Die zwei aktualisierten Evidenztexte werden
im Feature-Gatevertrag neu gehasht, ohne einen Gate-Status zu schliessen;
sie sind keine Intake-Quellen. Spaetere Drift verlangt erneut betroffene
Pruefung, nicht stilles Ersetzen.

EN: Earlier sections are historical T001/T005 records, not current receipt
or review identities. The authorized operation above renews seven explained
PR-107 sources with 19 byte-identical predecessor archives and unchanged
intake texts. Current hardening, acceptance and learner receipt IDs/counts
are listed above: 79, 85 and 81 sources, plus eleven unchanged update sources.
All 256 local references and native Bash/PowerShell receipt/series validators
passed. Independent five-target review 04d3e335-7b7a-494d-bc78-9587e1659572
is Ready with no findings, not technical or human acceptance.

EN: Only then did the separately authorized Mac-A measurement begin at the
base SHA above. New tests/evidence are uncommitted, not T053 freeze or delivery.
The linked report/handoff retain missing variants and separate authority.
Requirements, 85/80 and lifecycle remain unchanged. Refresh only the two
changed evidence hashes in the feature gate contract; no gate closure or
intake source change. Revalidate later drift rather than silently replacing it.
