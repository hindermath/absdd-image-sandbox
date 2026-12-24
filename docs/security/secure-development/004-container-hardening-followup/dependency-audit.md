# Dependency Audit — Feature 004

## Quellenprüfung / Source review · 2026-12-23 · T034–T035, T047–T048

### Deutsch

**Basis** `6e25a85e5eb1fd3b23ed22df505680612c08cb35`, Profil `all`.
Das [Dockerfile](../../../../Dockerfile) legt die Build-Eingaben fest.
Ein Pin bindet eine Version oder einen Inhalt. Die Tabelle nennt die im
Quelltext vorgesehenen Prüfungen. Die installierten Pakete und die
Wirksamkeit der Prüfungen sind am neuen Image noch zu bestätigen.

**Open, FR-005 / G004-06.** Die [Anforderung](../../../../specs/004-container-hardening-followup/spec.md#funktionale-anforderungen--functional-requirements)
und T034/T035/T038 nennen Renovate. Die [Update-Regeln](../../dependency-update-policy.md)
beschreiben inzwischen einen anderen Weg. Vor einer positiven Bewertung klären
Owner und Security Review die Abweichung. Das [Register](../../../../scripts/config/toolchain-pins.json)
ordnet 28 Versions- und Datumsfelder 27 Gruppen zu. Das Profil ist ein
eigener Selektor. Der [Workflow](../../../../.github/workflows/toolchain-pins.yml)
prüft diese Gruppen. [Dependabot](../../../../.github/dependabot.yml) betreut
unter anderem die Digests der freigegebenen MCR-Tags. Spec Kit und Home
Baseline brauchen einen manuellen Review. In dieser Prüfung wurde kein
Upstream abgefragt und keine Aktualisierung ausgelöst.

### English

**Basis** `6e25a85e5eb1fd3b23ed22df505680612c08cb35`, profile `all`.
The Dockerfile defines the build inputs. A pin fixes a version or content.
The table lists checks specified in source. Verify the installed packages
and the actual checks on the new image.

**Open, FR-005 / G004-06.** The requirement and T034/T035/T038 specify
Renovate. The linked update policy describes a different process. The owner
and Security Review must resolve this difference before a positive assessment.
The registry maps 28 version and date fields to 27 groups
plus a separate profile selector. The workflow checks these groups.
Dependabot covers the approved MCR tag digests among other inputs.
Spec Kit and Home Baseline require manual review. This review queried no
upstream service and triggered no update.

### Gemeinsames Verzeichnis / Shared inventory

| Paket und Herkunft / Package and origin | Sollstand / Target | Kontrolle und Grenze / Check and limit |
|---|---|---|
| Microsoft MCR · Ubuntu 26.04 | `dotnet/sdk:11.0.100-resolute`, `dotnet/aspnet:10.0.15-resolute` | Zwei SHA-256-Digests in [Zeilen 2–7](../../../../Dockerfile#L2). Nur gemeinsame Laufzeiten aus .NET 10. / Two pinned digests. Only shared runtimes copied from .NET 10. |
| Ubuntu APT · OpenJDK und Systempakete / and system packages | Java 25 | Signierte Paketlisten, variable Patchstände einschließlich System-Python und Poppler. / Signed indexes, variable patches including system Python and Poppler. |
| NodeSource APT · npm Registry | Node.js 24, npm 12.2.2 | `Signed-By`, Schlüsseldownload über HTTPS ohne festen Fingerabdruck. npm-Pin greift erst nach Agenteninstallation. / HTTPS key without a pinned fingerprint. npm pin applies after agent installation. |
| Apache CDN, Apache Archive · Maven | 3.10.2 | Archiv nur bei Downloadfehler, gleiche feste SHA-512. / Archive only on download failure, same fixed SHA-512. |
| Astral GitHub Releases · python-build-standalone | CPython 3.15.2, 20261124 | SHA-256 je AMD64/ARM64, getrennt von Ubuntu-Python. / Per-architecture SHA-256, separate from system Python. |
| Microsoft CDN · PowerShell.Linux | 7.7.0 | SHA-256 je Nupkg. Lokale Quelle per `--add-source`, Paketauflösung im Build prüfen. / Per-package SHA-256. Verify actual package resolution with the added local source. |
| go.dev, Go-Module / modules · Go, x/tools, honnef, x/vuln, go-delve | Go 1.27.3, gopls v0.24.0, staticcheck v0.8.2, govulncheck v1.9.0, Delve v1.27.2 | SHA-256 je Go-Archiv, Werkzeugmodule mit Version kompiliert. / Per-archive SHA-256, tools compiled from versioned modules. |
| Rust · static.rust-lang.org | Rust 1.99.1, rustup 1.29.3 | Installer und SHA-256 aus derselben Quelle. Unabhängige Prüfung offen. / Installer and SHA-256 share a source. Independent check open. |
| Swift · download.swift.org, swift.org | 6.4.2-resolute | Archivsignatur mit festem 6.x-Signierer, Wechsel erfordert Review. / Archive signature with pinned 6.x signer, review any change. |
| npm Registry · @opencode/cli, @openai/codex, @anthropic-ai/claude-code, @google/gemini-cli, @github/copilot | 2.2.6, 0.164.0, 2.1.319, 0.65.0, 1.0.106 | Direkte Versionen fest, transitive Pakete offen. [Rebuild](../../../../Dockerfile#L487) erlaubt vier benannte Hook-Pakete nur für diesen Schritt. / Direct pins, transitive dependencies open. The rebuild permits four named hook packages for that step only. |
| GitHub Releases · google-antigravity, Anchore, Astral | Antigravity 1.4.7, Syft 1.55.0, uv 0.13.7 | Je Archiv und Architektur feste SHA-256 vor Installation. / Fixed SHA-256 per archive and architecture before installation. |
| GitHub Releases · rhysd, jgm, lycheeverse, typst, Myriad-Dreamin | actionlint 1.7.12, Pandoc 3.12.1, Lychee 0.24.2, Typst 0.15.1, Tinymist 0.15.12 | Je Archiv und Architektur feste SHA-256 vor Installation. / Fixed SHA-256 per archive and architecture before installation. |
| GitHub · github/spec-kit | 1.2.3, `5ea8b1cf0a38699340a38e00d02770308997d8c0` | uv, [lokaler Patch / local patch](../../../../spec-kit/patch-specify-cli.py), Prüfung der Paketversion / package version check. |
| GitHub · hindermath/home-baseline | [Schema 2](../../../../home-baseline.lock.json), `14aef8d6ee7aa7b6aab0a813e878450f324aa2a9` | [Installer](../../../../scripts/install-home-baseline-reference.sh) prüft Quelle, Commit, MIT-Angabe, Lizenzdatei und Lernstartdatei. / Checks source, commit, MIT field, license and learner entry files. |
| Anchore GHCR · Grype, separater Scanner / separate scanner | v0.117.0 | Gleicher Standarddigest in [Bash](../../../../scripts/analyze-sbom.sh#L12) und [PowerShell](../../../../scripts/analyze-sbom.ps1#L31). Tatsächliche Auswahl und Datenbank bei T063 binden. / Same default digest. Bind actual selection and database at T063. |

### Beleggrenze / Evidence boundary

| Datei / File | SHA-256 |
|---|---|
| `scripts/config/toolchain-pins.json` | `105523db498e3f990f6a0f100ff57b27036f193e2939c1f01c48713289ad170a` |
| `home-baseline.lock.json` | `a6efbead239ea42cc8d87302f7f98964cc81c66ce8de5e86149ef112e07a1df2` |

DE: [T047](crypto-tls-inventory.md) enthält die Hashes des Dockerfiles und
der SBOM-Skripte. Für G04/G07 bleiben [Komponentenliste und Rechte](supply-chain-evidence.md)
offen. Vor Weitergabe prüft der Maintainer mit Security Review die
tatsächliche Herkunft, den OpenSSF-Scorecard-Bedarf, Signaturen und
Schwachstellen am selben Kandidaten aus T059/T063/T064. Rights Review
prüft die konkreten Paket- und Transitivrechte einschließlich der
Anbieterbedingungen und LIC-01/LIC-02. Die MIT-Angabe im Lock gilt nur für
den benannten Bezug. Bei jeder Quelländerung betroffene Belege erneuern.

EN: T047 lists Dockerfile and SBOM script hashes. The component inventory
and rights remain open for G04/G07. Before distribution, the maintainer
and Security Review assess actual provenance, the need for an OpenSSF
Scorecard, signatures and vulnerabilities on the same T059/T063/T064
candidate. Rights Review checks exact package and transitive terms,
provider terms and LIC-01/LIC-02. The MIT field applies only to its named
reference. Refresh affected evidence whenever sources change.

## Historischer Stand / Historical record · 2026-10-31

Stand: 2026-10-31. Quelle des installierten Sollstands: `Dockerfile`, `renovate.json`,
`home-baseline.lock.json`. Dies ist eine Quell- und Vertragsprüfung. Ein finaler
Image-Build, dessen SBOM und Schwachstellenbewertung gehören zu T059/T063.

## Deutsch

### Quellen, Versionen und Installationswege

| Inhalt / Maintainer | Version oder Pin | Register / Bezug | Build-Ausführung und Integrität | Lizenzstand |
|---|---|---|---|---|
| .NET SDK / Microsoft | 10.0, MCR-Digest `747cbade…1f66d2` | MCR `mcr.microsoft.com/dotnet/sdk` | `FROM` mit Digest; zusätzlich Kompatibilitäts-SDK 10.0.303 aus Microsoft Builds mit SHA-512 je Architektur | Microsoft-.NET-Bedingungen und Komponentenlizenzen: Image-SBOM/Rechteprüfung Open |
| Ubuntu-Pakete, OpenJDK 25, Node.js 24 / Ubuntu, Eclipse Adoptium/Ubuntu, NodeSource | Ubuntu 24.04-Basis, Java-/Node-Major | Ubuntu APT, NodeSource APT mit `Signed-By` | APT-Signaturen; NodeSource-Schlüssel über TLS geladen, Fingerprint nicht lokal gepinnt; Paket-Patchversionen nicht exakt | Paketbezogene Lizenzliste aus finaler SBOM Open |
| Maven / Apache | 3.10.0 | Apache CDN, danach Apache Archive | Archiv-Fallback nur nach Downloadfehler; feste SHA-512 im Dockerfile, vor Extraktion geprüft | Apache-2.0 (Upstream); Archiv-Lizenz im Image zu prüfen |
| CPython / Astral python-build-standalone | 3.15.1, Build 20261021 | GitHub Releases | Native AMD64/ARM64-Archive mit unterschiedlichen festen SHA-256; `/usr/bin/python3` bleibt Ubuntu-Python | Python-/Build-Standalone-Komponentenlizenz im Image Open |
| PowerShell / Microsoft | 7.6.8 | Microsoft-Paketquelle | Native Nupkg, feste SHA-256 pro Architektur und Versionstest | MIT (Upstream); Paketprüfung Open |
| Go und Werkzeuge / Go-Team, x/tools, honnef, x/vuln, Delve | Go 1.27.3; gopls 0.24.0; staticcheck 0.8.2; govulncheck 1.9.0; Delve 1.27.2 | go.dev, Go-Module | Go-Tarballs feste native SHA-256; Werkzeuge als versionsgebundene Module kompiliert | BSD-/MIT-/sonstige Modultexte und transitive Rechte in SBOM Open |
| Rust / Rust-Projekt | Rust 1.99.1, rustup 1.29.2 | static.rust-lang.org | Native rustup-Datei mit gleichherkunftiger SHA-256-Begleitdatei; danach gepinnte Toolchain | MIT OR Apache-2.0 (Upstream); genaue Komponentenrechte Open |
| Swift / Swift-Projekt | 6.4.1 Ubuntu 24.04 | download.swift.org | Native Archivsignatur und fest gepinnter Swift-6.x-Fingerprint per `gpg --assert-signer` | Apache-2.0 with Runtime Library Exception (Upstream); Archivprüfung Open |
| Node/npm / NodeSource, npm | Node 24, npm 12.2.1 | NodeSource APT, npm Registry | APT-Signatur; npm über Registry, keine feste transitive Lockdatei | Node/npm und Transitivrechte in finaler SBOM Open |
| OpenCode, Codex, Claude, Gemini, Copilot / jeweilige Maintainer | 2.1.4; 0.164.0; 2.1.310; 0.65.0; 1.0.103 | npm Registry | Exakte Top-Level-Versionen; nur benannte native npm-Hooks später erlaubt; kein transitive Lockfile | Upstream OpenCode MIT, Codex/Gemini Apache-2.0; exakte npm-Tarball-Rechte für alle fünf Open |
| Antigravity / Google | 1.4.7 | GitHub Release | Native AMD64/ARM64-Archive mit festen SHA-256 | Nutzungsbedingungen statt angenommener OSS-Lizenz; Rights Review Open |
| Syft / Anchore; uv / Astral | 1.55.0; 0.13.5 | GitHub Releases | Native AMD64/ARM64-Archive mit getrennten, fest eingebetteten SHA-256; keine mutable Begleitdatei als einziger Anker | Syft Apache-2.0; uv Apache-2.0 OR MIT; Archiv-/Transitivrechte Open |
| actionlint, Pandoc, Lychee, Typst, Tinymist / jeweilige Upstream-Projekte | 1.7.12; 3.12.1; 0.24.2; 0.15.1; 0.15.10 | GitHub Releases | Native AMD64/ARM64-Archive mit festen SHA-256 vor Extraktion | jeweilige Upstream-Lizenztexte im finalen Image Open |
| Spec Kit / GitHub | 1.2.3, Commit `5ea8b1cf…97d8c0` | Git-Repository | `uv tool install` vom exakten Commit; Build prüft Paketversion; lokaler Copy-Patch und Tests | Upstream-Lizenz für exakten Commit und transitive Pakete Open |
| Home-Baseline / hindermath | Commit `932a5eac…a27d9f` | öffentliches Git-Repository | Shallow-Fetch des Commits; exakte `FETCH_HEAD`-Prüfung; Lizenzdatei und Lernstartdatei verlangt | `MIT` im Lock; Inhalt der Lizenzdatei und Rechte vor Weitergabe prüfen |

Die Versionsangaben sind Build-Inputs, keine Aussage über tatsächlich gebaute
Artefakte. Die verlinkten [Go-Downloads](https://go.dev/dl/),
[Swift-Signierschlüssel](https://www.swift.org/download/#swift-signing-keys),
[Syft-Releases](https://github.com/anchore/syft/releases/tag/v1.55.0) und
[uv-Releases](https://github.com/astral-sh/uv/releases/tag/0.13.5) sind
öffentliche Upstream-Quellen. Die Upstream-Repositories nennen
[Codex Apache-2.0](https://github.com/openai/codex/blob/main/docs/license.md),
[Gemini Apache-2.0](https://github.com/google-gemini/gemini-cli/blob/main/docs/resources/tos-privacy.md),
[uv Apache-2.0 OR MIT](https://github.com/astral-sh/uv/blob/main/README.md),
[Syft Apache-2.0](https://github.com/anchore/syft/blob/main/LICENSE) und
[OpenCode MIT](https://github.com/anomalyco/opencode/blob/main/LICENSE).
Diese aktuellen Repo-Angaben ersetzen keine Paket- und Release-spezifische
Lizenzprüfung.

### Befund und Disposition

- Die vorhandenen Syft-/uv-Digests und die Swift-Signerbindung beheben die
  entsprechenden Standard-Scan-Befunde auf Quellniveau. Der native Build und
  das finale Image bleiben unbewertet.
- `renovate.json` erkannte bislang Home-Baseline-Schema 2 nicht: sein Regex
  verlangte einen `tag`, der im aktuellen Lock nicht existiert. Der tote
  Manager wurde entfernt. Ein neuer Commit-Pin benötigt bewusste Prüfung;
  keine Renovate-PR wird hierfür behauptet.
- Kritische öffentliche Bezugspunkte sind MCR, Ubuntu und NodeSource APT,
  Apache CDN/Archive, GitHub Releases und Git, go.dev, Swift, Rust-Distribution,
  Microsoft-Paket-/Buildserver sowie npm. Digest/Signatur senken das
  Austauschrisiko; CDN, Schlüsselbezug, npm-Transitiven und gleichherkunftige
  Rust-Prüfsumme bleiben gesonderte Grenzen.
- Eine [OpenSSF Scorecard](https://securityscorecards.dev/) für die konkreten
  Upstreams wurde in dieser Quellprüfung nicht ausgeführt. Owner: Repository
  Maintainer mit Security Review; vor Release/Weitergabe oder Quellwechsel.
  Weder Scorecard-Score noch SLSA-Level oder Signaturgrad wird erfunden.
- T033: 38 isolierte Tests für Pins, native Architektur, Maven-Fallback,
  falsche Prüfsummen, Home-Baseline-Lock und Spec-Kit-Patch bestanden am
  2026-10-31 auf macOS ARM64. Das ist kein Container-Build.
- Die [Kontrollmatrix](control-matrix.md) ordnet diese Quellnachweise G04,
  H-344-04 und AC-H-344-04 zu; das [Krypto-/TLS-Inventar](crypto-tls-inventory.md)
  begrenzt G07/H-344-07/AC-H-344-07. Beide Gruppen bleiben wegen der offenen
  Image-, Rechte- und Security-Review-Nachweise `Not Assessed`.

## English

This source audit binds the intended versions, maintainers, registries,
download scripts, integrity checks and license questions to the current
Dockerfile and locks. The table above is the authoritative row-level inventory;
the final image, package-level rights and vulnerabilities remain open for
T059/T063. The prior Renovate rule for tag plus commit could not match the
active commit-only home-baseline lock. It was removed, and commit updates now
require explicit manual review. The 38 isolated T033 tests passed on macOS
ARM64, without a build or provider call. The repository maintainer and Security
Review must assess upstream Scorecards and exact artifact rights before release
or distribution. Source integrity checks do not establish a SLSA level or
permission to distribute third-party content.
