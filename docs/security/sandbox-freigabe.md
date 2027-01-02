# Sandbox-Freigabe

## Git-Abgleich auf Mac C / Git sync on Mac C

**DE** Der Kandidat aus [Level 0 PR #462](https://github.com/hindermath/home-baseline/pull/462)
hat den Status `PendingOwnerApproval`. Die frühere Freigabe zur Vorschau
bleibt auf das damalige Gerät, Image und den damaligen Zweck begrenzt.
Für `GitSyncOnly` muss der Owner die konkrete Image-ID, die Gerätebindung,
den Paketstand, den Benutzer, die drei Mounts und das Ablaufdatum separat
bestätigen. Der schreibende Lauf für die 21 Ziele bleibt bis dahin gesperrt.
Die formelle Rollenfreigabe nach P1-4 ist ein eigener Schritt.

**EN** The candidate from [Level 0 PR #462](https://github.com/hindermath/home-baseline/pull/462)
is `PendingOwnerApproval`. The previous preview approval stays limited to
its original device, image and purpose. For `GitSyncOnly` the owner must
separately confirm the exact image ID, device binding, package, user,
three mounts and expiry. Writes to the 21 targets remain blocked until then.
Formal P1-4 role approval is separate.

- Level 0 (`home-baseline.lock.json`) `e79c49e8da6ab80f7cd86d19f5b1a15be36abf45`
- Wartungspaket / Maintenance package (183 files, SHA-256) `ea2dd112aab42486b23cfec38b941c5257de7f0d39864b45f530d81b195150ab`
- [Prüfumfang / Test scope](agent-session-log/2027-01-02-1521.md)

## Frühere Offline-Prüfung / Previous offline verification

[Offline-Prüfnachweis / Offline test record](agent-session-log/2027-01-01-offline-repair.md)

**DE:** Für den Offline-Kandidaten aus [Level 0 PR #461](https://github.com/hindermath/home-baseline/pull/461)
gilt zunächst `PendingOwnerApproval`. Frühere Entscheidungen unten sind
historisch. Für die Aktivierung müssen Image-ID, Paketfingerabdruck, Gerät,
Mounts und Ablaufdatum mit der gesonderten Owner-Freigabe übereinstimmen.
Der aktuelle [Level-0-Vertrag](https://github.com/hindermath/home-baseline/blob/main/scripts/config/maintenance-execution-contexts.json)
ist maßgeblich. Eine gesonderte Rollenfreigabe nach P1-4 ist nicht nachgewiesen.

**EN:** The offline candidate from [Level 0 PR #461](https://github.com/hindermath/home-baseline/pull/461)
starts as `PendingOwnerApproval`. Earlier decisions below are historical.
Activation requires an exact owner decision covering image ID, package digest,
device, mounts and expiry under the current [Level 0 contract](https://github.com/hindermath/home-baseline/blob/main/scripts/config/maintenance-execution-contexts.json).
Separate P1-4 role approval remains unproven.

- Eingebetteter Commit / Embedded commit (`home-baseline.lock.json`) `4e82a9c29ccd0075b49626303c4b95c6ce7005f8`
- Wartungspaket / Maintenance package (183 files, SHA-256) `a1b6e82c7be22b75d20ff92088a079450b087110e9bb3070e58fc2d1f9cc79ee`

Dieses Dokument hält die ausdrückliche Owner-Entscheidung fest. Sie ist keine vom Agenten erteilte Freigabe und weist keine zusätzliche CISO-/ISB-/KIB-Rolle nach. Der gesonderte PR-Ablauf für diese Rollen ist in `docs/security/sandbox-freigabe-review.md` beschrieben.

## Deutsch

### Propagation der Fleet / Fleet propagation

Am 22. Dezember 2026 hat der Workspace-Owner die unten genannte Image-ID,
die zentrale Vertragsbindung, den ABS-DD-Lock und die lokale Aktivierung
auf diesem Mac für die 21 Secure-Trader-Ziele genehmigt. Die drei
Workspace-Mounts bleiben unverändert. Zugangsdaten bleiben auf dem Host.
Die Freigabe endet am 31. Dezember 2026 UTC.

On December 22, 2026 the workspace owner approved this image identity,
the central binding, ABS-DD lock and local activation on this Mac for
the 21 Secure Trader targets. The same three workspace mounts apply.
Credentials stay on the host. Approval expires on December 31, 2026 UTC.

- Image-ID / Image ID (ARM64, all) `sha256:624c3bfb420586fd363b9674bd7e1419e495742a0cae2bb9d46ac4b4d58be230`
- ABS-DD-Basis / Build base `c15117e11a5ad62aeea81f336a8bfa38ee7903af`
- [Home Baseline PR #442](https://github.com/hindermath/home-baseline/pull/442) `14aef8d6ee7aa7b6aab0a813e878450f324aa2a9`
- Paket / Package (176 files, SHA-256) `b48a9815d997002c113b49da8b9f7c82c8dbb10edfb2e4a7899ca665c34d51a3`
- CycloneDX (28897 Komponenten / components, SHA-256) `822f65b488ca6adfba89b78c105c1016f2452091e2ef6f3f8fb3c4f436b380a3`

Im isolierten Test waren die Paketdateien und die Revision korrekt.
Die Quelle war schreibgeschützt. Der Benutzer hatte keine Root-Rechte
und keine effektiven Capabilities. NoNewPrivs war aktiv. Vor Zugriff
auf Projekte sind VM-Uhr und Container-Preflight zu prüfen. Die Freigabe
gilt nur für dieses Gerät und ersetzt keine formelle Sicherheitsfreigabe.

The offline test verified package files, source revision, read-only
source, non-root execution, zero effective capabilities and NoNewPrivs.
Check the VM clock and the container preflight before project access.
Approval is device-specific and does not grant formal security sign-off.

[Freigabenachweis / Approval record](https://github.com/hindermath/home-baseline/blob/37f1be02a336111e675e534702faa3b88fd0d2de/docs/maintenance/secure-trader-owner-approval-2026-12-22.md)

### Stand vom 18.12.2026 / December 18, 2026 (historisch / historical)

Am 18. Dezember 2026 hat der Workspace-Owner nach Vorlage der Image-ID,
Revision und Paketprüfsumme die zentrale Bindung, den ABS-DD-Lock und die
lokale Aktivierung auf diesem Mac für die 21 Secure-Trader-Ziele genehmigt.
Die drei Workspace-Mounts bleiben unverändert. Zugangsdaten bleiben auf
dem Host. Die Freigabe endet am 31. Dezember 2026 UTC.

On December 18, 2026, after reviewing the image ID, revision and package
digest, the workspace owner approved the central binding, ABS-DD lock
and local activation on this Mac for the 21 Secure Trader targets.
The three workspace mounts stay unchanged. Credentials stay on the host.
Approval expires on December 31, 2026 UTC.

- Image-ID / Image ID (ARM64, all): `sha256:432b0091feedbd8d8d47c1d169db602424361537090e64940e391aa09e49ba7c`
- ABS-DD-Basis / Build base: `8fc16e0cc098bc432ff6d0da9443a54b9b3c1a03`
- [Home Baseline PR #430](https://github.com/hindermath/home-baseline/pull/430): `259eb5e782c87fe73b4cf6d529ec5db6112ada06`
- Paket / Package (176 files, SHA-256): `e65fc6974d6234ef032a9c5dcaf2035e0efd28992976640aa8e48fbe851dd689`
- CycloneDX (28 897 Komponenten / components, SHA-256): `da90c3056ea3c917b4a58d5cbb698eb07857e7cdd194e732f04bea4cf79a8e6c`

Offline geprüft wurden Paket, Revision, schreibgeschützte Quelle,
Non-root-Benutzer, fehlende effektive Capabilities und NoNewPrivs.
Vor Projektzugriff sind VM-Uhr und Container-Preflight zu prüfen.
Keine Freigabe für weitere Geräte oder durch CISO, ISB oder KIB.

Offline checks verified the package, revision, read-only source,
non-root user, zero effective capabilities and NoNewPrivs. Check the VM
clock and container preflight before project access. This approval does
not extend to other devices or represent CISO, ISB or KIB approval.

[Freigabenachweis / Approval record](https://github.com/hindermath/home-baseline/blob/3247bcc195d79be0db6b066e86887917ebab6eee/docs/maintenance/secure-trader-owner-approval-2026-12-18-propagation.md)

### Image vom 18.12.2026 / Image approved on December 18, 2026 (historisch / historical)

Der Workspace-Owner hat die zentrale Bindung, den Lock und die lokale
Aktivierung für die 21 Secure-Trader-Ziele auf diesem Mac bis zum
31.12.2026 UTC freigegeben. Der Offline-Test war erfolgreich. Der
Container-Preflight bleibt vor dem Zugriff auf die Projekte erforderlich.

The workspace owner approved the central binding, lock and local activation
for the 21 Secure Trader targets on this Mac through December 31, 2026 UTC.
The offline test passed. Container preflight is required before project access.

- ARM64, all — `sha256:e86e0e859019b86ae49fef888d0ab4075e65b6824e55e87a7054a9e10f583a25`
- Level 0 — `1ceb3d9827233762c94ceb8c18f6b77093536bc2`
- 176 Dateien / files (SHA-256) — `30df5bd0ea996b655a25d352c549f9f827e4ba39e933ee223e563305e07b2dba`
- [Vertrag / Contract](https://github.com/hindermath/home-baseline/pull/429)

### Image vom 15.11.2026: historisch / historical, exakte Owner-Freigabe erteilt, Aktivierung ausstehend

Das neue ARM64-`all`-Image `sha256:53830cee3164a5112067a3681095e7d26f58ce930f452c7f9114592b0e1edb49` enthält Level-0 `a56d19cea928edb8048589428828727b76c51d6f` und den Paketfingerabdruck `37dee3bcbdb81874ba890110e7a7c4bcab0564e3d0a5f464ea5a62ec2f0ba3fd`. [Build-, SBOM- und Smoke-Nachweis](agent-session-log/2026-11-15-image-candidate.md) liegen vor. Thorsten antwortete auf die exakte Kandidatenfrage am 15.11.2026: „Ja, exakt dieses Image freigeben“. Der [gebundene Owner-Nachweis in Level-0](https://github.com/hindermath/home-baseline/blob/main/docs/maintenance/secure-trader-owner-approval-2026-11-15.md) begrenzt Umfang und Laufzeit. Bis zum technischen Wechsel läuft das vorherige Image weiter. Organisatorische Rollenfreigaben bleiben offen.

*The exact new image and package are owner-approved for bounded maintenance. Activation and formal role approvals remain separate.*

### Image vom 14.11.2026: historischer Owner-Nachweis; aktiviert

Der neue ARM64-`all`-Kandidat `sha256:f7cade21c421c19ee7ecfcbb1f4a44870be87b3dc4d1a851417993b359f43df2` enthält Level-0 `816efa2222f3d2054fb80ac945cea116e657b99a`. Sein Paketfingerabdruck lautet `40d302d05a0596a3593bad069a12d80755f77bc32ce30f049ed468059547e71f`. [Build-, SBOM- und Smoke-Nachweis](agent-session-log/2026-11-14-1751-image-candidate.md) sind vorbereitet. Thorsten Hindermann antwortete auf die ausdrücklich mit dieser Image-ID und diesem Paketfingerabdruck gestellte Frage am 14.11.2026: „Freigabe erteilt.“ Der [gebundene Owner-Nachweis in Level-0](https://github.com/hindermath/home-baseline/blob/main/docs/maintenance/secure-trader-owner-approval-2026-11-14.md) dokumentiert Umfang und Ablaufdatum. Die frühere Owner-Aussage zum laufenden Image `12359cbf…` wurde nicht auf andere Kandidaten übertragen. Das Image wurde nach Auditexport, Volume-Sicherung und technischem Preflight am 14.11.2026 aktiviert. Die organisatorischen Rollenfreigaben bleiben gesondert offen.

*The ARM64 all-profile candidate passed build and isolated checks. Thorsten explicitly approved its exact image and package on 14 November 2026. It was activated after verified audit export, volume backup and technical preflight. Separate organizational role approvals remain pending.*

### Image-Kandidat vom 08.11.2026: noch nicht freigegeben

Der separat beauftragte Build pinnt die Home-Baseline-Referenz auf Commit
`b232d5881f1d75092ddd9ecb345d210b4213732a` aus dem geprueften
[Transport-PR 366](https://github.com/hindermath/home-baseline/pull/366).
Dies ist ein Kandidatenstand, keine neue Owner-Freigabe. Image-ID und
Paketfingerabdruck muessen nach Build und Pruefung konkret durch den Owner
freigegeben werden. Bis dahin bleibt `PendingOwnerApproval` wirksam; der alte
gestoppte Container und seine Volumes bleiben erhalten. Das Ablaufdatum
31.12.2026 und die offenen organisatorischen Rollenfreigaben bleiben bestehen.

*The separately requested candidate build pins Home Baseline to commit
`b232d5881f1d75092ddd9ecb345d210b4213732a` from reviewed transport PR 366.
This is not a new owner approval. After build and verification, the owner must
explicitly approve the exact image ID and package fingerprint. Until then,
PendingOwnerApproval remains effective; the old stopped container and volumes
are preserved. Expiry remains 31 December 2026, separate from pending role
approvals.*

Gepruefter Kandidat, weiterhin nicht freigegeben / Verified candidate, still
not approved:

- Image: `sha256:5f530d888485537c160bddf9330f56844d99e98518d97e2d842bb27a76a1391d`.
- Paket / Package: `d18fc9005b6dda4023676c8fb22a032b6a4423cee187bc47924728aed322f5e0`.
- Build, SBOM und isolierter Smoke erfolgreich; keine Betriebsaktivierung.
  Build, SBOM and isolated smoke passed; no operational activation.
- Nachweis / Evidence: [Sitzungsprotokoll](agent-session-log/2026-11-08-1726.md).

Die folgende historische Entscheidung wird nicht auf dieses Image uebertragen.
The historical decision below is not transferred to this image.

| Feld | Wert |
|---|---|
| Sandbox-Typ | Container (Podman) |
| Sandbox-Identifikator | `mcr.microsoft.com/dotnet/sdk:10.0@sha256:e1ffd2a92ae84c1291bc1b6887501f8af98e6331e7af6d4c8d37168c5e87a64c` |
| Verantwortliche Person | Thorsten Hindermann, Repository-/Workspace-Owner |
| Freigabestatus | Owner-Freigabe für die unten abgegrenzten Wartungsupdates erteilt |
| Freigabedatum | 2026-09-19; dokumentiert um 23:54 CEST |
| Ablaufdatum / Re-Review | 31.12.2026, ausdrücklich vom Owner ergänzt |
| Genehmigte Modelle | Siehe `docs/security/ai-tools-inventory.md` |
| Isolationsnachweis | Siehe `docs/security/sandbox-isolation.md` |
| Genehmigte Mount-Liste | Siehe `compose.yml` und optional `compose.home-baseline.yml`; Kurzliste unten |
| Genehmigte Tool-Versionen | Siehe `Dockerfile`; Kurzliste unten |
| Offener Freigabehinweis | Freigabe durch CISO/ISB oder KI-Beauftragte:n (KIB) ausstehend |
| Freigabe-Review | Siehe `docs/security/sandbox-freigabe-review.md` |

### Owner-Entscheidung vom 2026-09-19

Quelle: ausdrückliche Nachricht von Thorsten Hindermann in der laufenden
Wartungssitzung, nach Hinweis auf die ausstehende Sandbox-Freigabe:

> Ich erteile hiermit durch meine Autorität als Owner die Freigabe. Bitte dokumentieren!

Der Gesprächskontext begrenzt die Entscheidung auf Korrektur und Aktualisierung
der 21 Secure-Trader-Flottenziele (drei Level-1-Workspaces und 18
Level-2-Repositories) innerhalb der wiederhergestellten Sandbox. Bestehende
Mounts, Sicherheitsgrenzen und der Schutz lokaler Änderungen bleiben erhalten.
Keine pauschale Produktions-, Modell-, Provider-, Secret- oder Datenfreigabe;
keine zusätzliche Commit-/Push-/Merge-Autorität aus dieser Entscheidung.
Zulässige Datenklassifikation wurde nicht angegeben. Der Owner ergänzte
ausdrücklich das Ablaufdatum 31.12.2026 und beauftragte anschließend den
Rollout. Diese Freigabe gilt für den oben abgegrenzten Wartungsumfang.

Zum Dokumentationszeitpunkt geprüft: Container `bdbf765955a4`, laufend,
lokales Image `sha256:4c279f0c0f3a5abfc436deda18e87c9ca4ea966f502a7cae003fa03bd70ba84f`.
Der oben aufgeführte Basisimage-Digest bleibt eine getrennte deklarierte
Referenz und wird nicht mit der lokalen Image-ID gleichgesetzt.
Technische Evidence: Sitzungsnachweis
`agent-session-log/2026-09-19-2350-sandbox-container-recovery.md`.

P1-4 wird durch diese Dokumentation nicht als vollständig abgeschlossen
markiert: Der bestehende Rollen-/Review-Vertrag und die fehlenden Angaben
bleiben sichtbar. Die Owner-Entscheidung wird unverfälscht dokumentiert,
nicht stillschweigend in eine CISO-/ISB-/KIB-Freigabe umgedeutet.

### Genehmigte Mount-Liste

| Quelle | Ziel | Zweck |
|---|---|---|
| `./workspace` | `/workspace` | Allgemeiner Arbeitsbereich |
| `${ADE_DEV_SANDBOX_DIR:-.}` | `/ade-dev-sandbox` | Checkout dieses Setup-Repositories fuer kontrollierte Wartungsaufgaben aus dem Container |
| `${RIDER_PROJECTS_DIR:-./workspace}` | `/rider-projects` | Rider- und .NET-Projekte |
| `${JAVA_PROJECTS_DIR:-./java-projects}` | `/java-projects` | Java-, Maven- und Spring-Boot-Projekte |
| `${GO_PROJECTS_DIR:-./go-projects}` | `/go-projects` | Go-Projekte |
| `${RUST_PROJECTS_DIR:-./rust-projects}` | `/rust-projects` | Rust-Projekte |
| `${PYTHON_PROJECTS_DIR:-./python-projects}` | `/python-projects` | Python-Projekte |
| `${POWERSHELL_PROJECTS_DIR:-./powershell-projects}` | `/powershell-projects` | PowerShell-Skriptprojekte |
| `${SWIFT_PROJECTS_DIR:-./swift-projects}` | `/swift-projects` | Swift-Projekte |
| `${SECURE_CASE_TRACKER_PROJECTS_DIR:-./secure-case-tracker-projects}` | `/secure-case-tracker-projects` | Secure-CaseTracker-Lern- und Projektarbeiten |
| `${SECURE_SERVICE_HARVESTER_PROJECTS_DIR:-./secure-service-harvester-projects}` | `/secure-service-harvester-projects` | Secure-Service-Harvester-Lern- und Projektarbeiten |
| `${SECURE_ORDER_DESK_PROJECTS_DIR:-./secure-order-desk-projects}` | `/secure-order-desk-projects` | Secure-OrderDesk-Lern- und Projektarbeiten |
| `${HOME_BASELINE_DIR}` | `/opt/home-baseline` | Optionaler beschreibbarer persoenlicher `home-baseline-source`-Checkout; `~/home-baseline-source` ist kanonisch, `~/home-baseline-tmp` bleibt als veralteter Kompatibilitaetslink |
| `./dotnet/ContainerBuild.props` | `/dotnet-config/ContainerBuild.props` | Read-only .NET-Build-Konfiguration |
| `dotnet_build` | `/dotnet-build` | Persistente .NET-Build-Artefakte ausserhalb von Host-Bind-Mounts |
| `opencode_data` | `/home/adedev/.local/share/opencode` | Persistente OpenCode-Daten |
| `codex_data` | `/home/adedev/.codex` | Persistente Codex-Daten |
| `claude_data` | `/home/adedev/.claude` | Persistenter Claude-Code-Zustand |
| `gemini_data` | `/home/adedev/.gemini-home` | Persistenter Gemini-CLI-Zustand |
| `copilot_data` | `/home/adedev/.copilot` | Persistenter GitHub-Copilot-CLI-Zustand |

### Genehmigte Tool-Versionen

Wartungshinweis 2026-10-25: Die folgende Tabelle bleibt der bisher dokumentierte
Freigabestand, nicht der neue Dockerfile-Sollstand. Die angefragten aktuellen
Versionen stehen im [Versionsabgleich](../maintenance/toolchain-version-audit-2026-10-25.md)
und im [KI-Werkzeug-Inventar](ai-tools-inventory.md). Technische Update- und
Build-Nachweise ersetzen keine erforderliche menschliche Freigabe.

*Maintenance note: the table below preserves the previously documented approval
state, not the new Dockerfile target. The linked version audit and inventory
describe the update. Technical update/build evidence does not replace any
required human approval.*

| Tool | Version / Quelle |
|---|---|
| .NET SDK | Microsoft .NET SDK aus MCR-Basisimage `mcr.microsoft.com/dotnet/sdk:10.0` plus hashgeprueftes Kompatibilitaets-SDK `10.0.301` |
| actionlint | `1.7.12`, architekturspezifisches GitHub-Release mit SHA-256-Pruefung |
| GitHub CLI | Nicht im Agentencontainer; `gh` und Provider-Credentials bleiben auf der getrennten Control Plane |
| Java | OpenJDK 21 aus Ubuntu-Paketquellen |
| Maven | Ubuntu-Paketquelle |
| Python | Ubuntu-Paketquelle (`python3`, `python3-venv`, `python-is-python3`) |

Codex bindet die Schreibberechtigung an den je Aufruf gewaehlten internen
Transaktionspfad `/home/adedev/codex-workspace`. Zusaetzliche Mounts benoetigen
ein ausdrueckliches `--add-dir`; eine pauschale Schreibfreigabe aller
Projektmounts ist nicht Teil des Sandboxprofils. Die Linux-Aufloesung von
Secret-Globmustern ist auf vier Verzeichnisebenen begrenzt, damit Bubblewrap
keine unbeschraenkte Argumentliste erhaelt. Im rootless Podman-Container bindet
ein enger Adapter das bereits von Podman isolierte Minimal-`/dev` und
Container-`/proc` ein. Nicht unterstuetzte synthetische Remounts werden nur fuer
die vorab root-eigenen, nicht beschreibbaren Metadaten-Platzhalter `.git`,
`.agents` und `.codex` durch Read-only-Binds ersetzt. Das im Profil
ausgeschlossene `/tmp` bleibt read-only; unnoetige synthetische Metadaten-Mounts
darunter werden verworfen. Direkte Host-Projektmounts sind fuer agentenlose
Installation und Tests vorgesehen; Agentenaenderungen werden ueber den internen
Transaktionspfad kontrolliert ein- und ausgefuehrt. Der Adapter benoetigt weder
Capabilities noch einen privilegierten Containerstart.

Interaktive Codex-Sitzungen verwenden `on-request`.
Der nicht-interaktive `codex exec`-Modus setzt technisch `never`; dieser Modus
ist nur zusammen mit den erzwungenen `read-only`- oder `workspace-write`-
Profilen zugelassen und kann die Dateisystem- oder Netzwerkgrenzen nicht
erweitern.
| PowerShell | `7.6.4`, vom digest-gepinnten Microsoft-.NET-SDK-Basisimage geliefert und im Build geprueft |
| Node.js / npm | NodeSource-Apt-Quelle, `NODE_MAJOR=22`, signiert ueber `/usr/share/keyrings/nodesource.gpg` |
| Go | `1.26.3` |
| gopls | `v0.21.1` |
| staticcheck | `v0.7.0` |
| govulncheck | `v1.3.0` |
| Delve | `v1.26.3` |
| Rust | `1.95.0` |
| Swift | `6.3.3-noble` aus `download.swift.org`, PGP-Signaturpruefung im Image-Build |
| OpenCode | `opencode-ai` `1.14.50` |
| Codex CLI | `@openai/codex` `0.144.1` |
| Claude Code | `@anthropic-ai/claude-code` `2.1.206` |
| Antigravity CLI | `google-antigravity/antigravity-cli` `1.1.1` |
| GitHub Copilot CLI | `@github/copilot` `1.0.70` |
| Spec Kit | `specify-cli` `v0.8.3` aus `github.com/github/spec-kit.git` |
| Syft | `anchore/syft` `1.46.0`, SHA256-Pruefung im Image-Build |
| uv / uvx | `0.11.16` aus GitHub-Release-Artefakt, SHA256-Pruefung im Image-Build |
| home-baseline Level-0-Quelle | Commit-Pin (kein Release-Tag) `9107cff07a73892076c18c6a28a4e396a250f519`, MIT; Schema 2 in `home-baseline.lock.json`; separater Image-Refresh beauftragt, Aktivierungsnachweis noch ausstehend |

Am 20.09.2026 genehmigte der Owner ausdruecklich das Sandbox-Image-Update
als Erweiterung des Wartungsauftrags. Es aktualisiert die eingebettete
Home-Baseline-Referenz, nicht Modelle, Provider, Mounts oder Rollenfreigaben.
Alle bestehenden Volumes bleiben erhalten; die Wartungsfreigabe endet weiterhin
am 31.12.2026. Build- und Wiederanlaufnachweise werden getrennt dokumentiert.

*On 2026-09-20 the owner explicitly approved the sandbox image update as an
extension of the maintenance task. It updates the embedded Home Baseline
reference, not models, providers, mounts or role approvals. Existing volumes
are retained and the maintenance approval still expires on 2026-12-31.
Build and restart evidence is recorded separately.*

Der Owner hat anschließend ausdrücklich die Lieferung des neuen
Container-Delegationspakets aus `home-baseline` PR #305 und den zugehörigen
Image-Pin in beiden Repositories per `MergeAndSync` genehmigt. Ein
Admin-Bypass ersetzt keine technischen Prüfungen. Die Referenz bleibt ein
vollständiger Commit-Pin; Provider, Modelle, Mounts, Volumes und das
Ablaufdatum 31.12.2026 bleiben unverändert.

*The Owner subsequently explicitly approved MergeAndSync delivery of the
container-delegation package from home-baseline PR #305 and its image pin in
both repositories. Admin bypass does not replace technical gates. The
reference remains a full commit pin; providers, models, mounts, volumes and
the 2026-12-31 expiry are unchanged.*

Am 26.09.2026 beauftragte der Owner die Einrichtung der fehlenden Windows-
Sandbox, die anschliessende Wartung der 21 Secure-Trader-Ziele und die
UTF-8-Verteilung. Er genehmigte ausdruecklich die Veroeffentlichung der
Korrektur und den neuen Image-Pin sowie `MergeAndSync` mit Admin-Bypass fuer
alle PRs dieses Auftrags. Technische Tests und Sandbox-Pruefungen bleiben
verbindlich. Diese Erweiterung aendert weder Rollenfreigaben noch Provider,
Modelle, Secrets, Sicherheitsgrenzen oder das Ablaufdatum. Der neue Pin ist
deklarierter Zielstand, kein Nachweis eines erfolgreich aktivierten Images.

*On 2026-09-26 the Owner explicitly authorized Windows sandbox setup, the
subsequent maintenance of the 21 Secure Trader targets, UTF-8 distribution,
publication of the correction and an updated image pin, with MergeAndSync
and admin bypass for this task's PRs. Technical tests and sandbox validation
remain mandatory. Roles, providers, models, secrets, security boundaries and
approval expiry remain unchanged. The new pin is the declared target, not
evidence of successful image activation.*

Die Home Runtime wird nie automatisch angewendet. Der ausdrueckliche Wrapper
`sync-home-baseline-runtime` kennt nur `--dry-run`, `--check-only` und
`--apply`. Er synchronisiert ausschliesslich manifestdefinierte `homeRuntime`-
Inhalte und laesst Zugangsdaten, Providerzustand und lokale Einstellungen
unangetastet.

*The Home Runtime is never applied automatically. The explicit
`sync-home-baseline-runtime` wrapper accepts only `--dry-run`, `--check-only`,
and `--apply`. It synchronizes manifest-defined `homeRuntime` content only and
leaves credentials, provider state, and local settings untouched.*

### Zugangsgrenze für Feature 004

Die [Entscheidung vom 23.12.2026](../architecture/004-container-hardening-followup/context-and-decisions.md)
schließt SSH-Benutzerzugang und Editor-Attach aus. OpenCode Web ist die
einzige geplante grafische Oberfläche. Die Web-Prüfung bleibt offen.
Die lokale Podman-CLI dient der Verwaltung. Bestehende Unterschriften
und der formelle Freigabestatus bleiben unverändert.

### Unterschriftsblock

| Rolle | Name | Datum | Unterschrift |
|---|---|---|---|
| Verantwortliche Person / Owner | Thorsten Hindermann | 2026-09-19 | Explizite Chat-Entscheidung oben; keine Unterschrift simuliert |
| CISO / ISB | `_TODO_` | `_TODO_` | `_TODO_` |
| KI-Beauftragte:r (KIB) | `_TODO_` | `_TODO_` | `_TODO_` |
| Betrieb / Plattform | `_TODO_` | `_TODO_` | `_TODO_` |

## English

| Field | Value |
|---|---|
| Sandbox type | Container (Podman) |
| Sandbox identifier | `mcr.microsoft.com/dotnet/sdk:10.0@sha256:e1ffd2a92ae84c1291bc1b6887501f8af98e6331e7af6d4c8d37168c5e87a64c` |
| Responsible person | Thorsten Hindermann, repository/workspace owner |
| Approval status | Owner approval granted for the bounded maintenance updates below |
| Approval date | 2026-09-19; recorded at 23:54 CEST |
| Expiration date / re-review | 2026-12-31, explicitly supplied by the owner |
| Approved models | See `docs/security/ai-tools-inventory.md` |
| Isolation evidence | See `docs/security/sandbox-isolation.md` |
| Approved mount list | See `compose.yml` and optional `compose.home-baseline.yml`; short list above |
| Approved tool versions | See `Dockerfile`; short list above |
| Open approval note | Approval by CISO/ISB or AI officer (KIB) pending |
| Approval review | See `docs/security/sandbox-freigabe-review.md` |

### Owner decision of 2026-09-19

Thorsten Hindermann explicitly granted approval in his capacity as owner in
the maintenance conversation and requested documentation. The conversation
limits its scope to maintenance corrections and updates of 21 Secure Trader
fleet targets (three Level-1 workspaces and 18 Level-2 repositories) inside
the restored sandbox. Existing mounts, security boundaries and local changes
remain protected. This is not a blanket production, model, provider, secret or
data approval and grants no additional commit, push or merge authority.
Data classification was not supplied. The owner subsequently specified
2026-12-31 as the expiration date and explicitly requested starting the rollout
within the bounded maintenance scope above.

Verified when recorded: running container `bdbf765955a4`, local image
`sha256:4c279f0c0f3a5abfc436deda18e87c9ca4ea966f502a7cae003fa03bd70ba84f`.
This image ID is distinct from the declared base-image digest above.
Technical evidence: `agent-session-log/2026-09-19-2350-sandbox-container-recovery.md`.
The decision is human-provided, not granted by the agent. No CISO/ISB/KIB role
or signature is inferred. P1-4 is not marked fully complete; its separate
role/review requirements and missing fields remain open. The review workflow
is documented in `docs/security/sandbox-freigabe-review.md`.

The [23 December 2026 decision](../architecture/004-container-hardening-followup/context-and-decisions.md)
excludes user SSH access and editor attachment for Feature 004.
OpenCode Web is the only planned graphical interface. Web checks remain
open. Use the local Podman CLI for administration. Existing signatures
and formal approval status remain unchanged.
