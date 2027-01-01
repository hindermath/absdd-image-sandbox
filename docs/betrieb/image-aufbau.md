# Image-Aufbau / Image Construction

Der Image-Refresh vom 05.11.2026 bindet die Level-0-Quelle
`9107cff07a73892076c18c6a28a4e396a250f519` mit Model Routing 0.2.6 und
Autonomous Run 0.4.10. Ein Build verwendet ein separates Image-Tag;
die Aktivierung im bestehenden Container bleibt ein eigener Schritt.
Der manuelle Runtime-Wrapper akzeptiert Release-Locks (Schema 1) und
Commit-Locks (Schema 2). Er wendet beim Image-Build nichts automatisch an.
Pruefergebnisse: [Refresh-Nachweis](../maintenance/image-refresh-routing-v026.md).

The 2026-11-05 image refresh pins the Level 0 source above with Model Routing
0.2.6 and Autonomous Run 0.4.10. Build with a separate image tag; activating
it in the existing container is a separate step. The manual runtime wrapper
accepts release locks (schema 1) and commit locks (schema 2). Image builds
never apply the Home Runtime automatically. See the linked validation record.

## Verbindliche Quellen / Authoritative Sources

| Thema / Topic | Kanonische Quelle / Canonical source |
|---|---|
| Basisimage, Toolversionen, Installation | `Dockerfile` |
| Update-Erkennung / Update discovery | `scripts/config/toolchain-pins.json`, `.github/dependabot.yml` |
| Codex-Untergrenzen | `codex/config.toml`, `codex/requirements.toml` |
| OpenCode-Berechtigungen | `opencode.jsonc` |
| Spec-Kit-Installationspatch | `spec-kit/patch-specify-cli.py` |
| Home-Baseline-Quelle | `home-baseline.lock.json` |
| Laufzeitstart und Stop-Hook | `scripts/container-entrypoint.sh` |

**DE:** Versionswerte werden hier nicht als zweite Tabelle kopiert. Lies die
aktuellen `ARG`-Werte im Dockerfile oder frage die laufenden Werkzeuge ab. So
bleibt das Dockerfile die einzige Versionsquelle.

**EN:** Version values are not copied into a second table here. Read the
current `ARG` values in the Dockerfile or query the running tools. This keeps
the Dockerfile as the single version source.

## Basis und Paketinstallation / Base and Package Installation

**DE:** Der Build startet mit dem Microsoft-.NET-SDK-Image aus MCR auf Ubuntu
26.04. Tag und
SHA256-Digest stehen gemeinsam in `FROM`: Der Tag bleibt lesbar, der Digest
macht den Inhalt reproduzierbar. Ubuntu-Pakete liefern System-Python,
Buildwerkzeuge und allgemeine CLI-Helfer; JDK und weitere Sprach-Toolchains
kommen nur in ihrem gewaehlten Profil oder in `all` hinzu. Das vorhandene
PowerShell-Tool aus dem Basisimage wird hashgeprüft aktualisiert.
CPython für Projekte und Apache Maven sind separate, hashgeprüfte
Releases. Node.js wird über ein signiertes NodeSource-APT-Repository
installiert.

**EN:** The build starts from the Microsoft .NET SDK image in MCR on Ubuntu
26.04. Tag and
SHA256 digest appear together in `FROM`: the tag remains readable and the
digest makes content reproducible. Ubuntu packages provide system Python,
build tools, and common CLI helpers. The JDK and other language toolchains are
installed only for their selected profile or `all`. The existing PowerShell tool
from the base image receives a hash-verified update.
Project CPython and Apache Maven use separate hash-verified releases.
Node.js is installed from a signed NodeSource APT repository.

**DE:** Jede `ARG`-Zeile besitzt unmittelbar davor `toolchain-pin`-Metadaten mit
passendem `argName`. Ein Update ist erst nach Build, Toolchecks und Review
zulässig. `latest` ist keine zulässige Versionsstrategie für die im
Dockerfile verwalteten Werkzeuge.

**EN:** Every `ARG` line has `toolchain-pin` metadata with a matching `argName`
immediately above it. An update is acceptable only after build, tool checks,
and review. `latest` is not an acceptable version strategy for tools managed
by the Dockerfile.

## Toolchain-Schichten / Toolchain Layers

**DE:** Pandoc, Lychee, Typst und Tinymist werden aus offiziellen Linux-Releases
mit fest hinterlegten SHA-256-Pruefsummen installiert. Der Build waehlt anhand
der Zielarchitektur ausschliesslich ARM64- oder AMD64-Binaries. Apple Silicon
benoetigt fuer dieses Image keine Rosetta-Uebersetzung. DejaVu-Schriften und
Poppler-Werkzeuge stammen aus Ubuntu APT; sie ermoeglichen die PDF-Erzeugung
und die Inhaltspruefung im Dokumentations-Smoke-Test.

**EN:** Pandoc, Lychee, Typst, and Tinymist are installed from official Linux
releases with committed SHA-256 checksums. The build selects only ARM64 or
AMD64 binaries matching the target architecture. This image does not require
Rosetta translation on Apple Silicon. DejaVu fonts and Poppler tools come
from Ubuntu APT and support PDF generation and content checks in the
documentation smoke test.

| Familie / Family | Installation und Kontrolle / Installation and control |
|---|---|
| .NET und PowerShell | MCR SDK 11 und zusätzliche .NET-/ASP.NET-Core-10-Runtimes per Digest; PowerShell-Pin unverändert / digest-pinned MCR SDK 11 and additional .NET/ASP.NET Core 10 runtimes; unchanged PowerShell pin |
| Java | Ubuntu OpenJDK 25 LTS und hashgeprüftes Apache Maven 3.10.1 / Ubuntu OpenJDK 25 LTS and hash-verified Apache Maven 3.10.1 |
| Go | Releasearchiv; zusätzliche Werkzeuge als Benutzer `adedev` / release archive; additional tools as user `adedev` |
| Rust | festes `rustup-init` mit SHA256-Prüfung; Komponenten über gepinnte Toolchain / pinned `rustup-init` with SHA256 verification; components through pinned toolchain |
| Python | nativer CPython-Standalone-Build 3.15.2 mit SHA-256 unter `/opt/cpython` im Profil `python`/`all`; Ubuntu-System-Python unverändert / native SHA-256-verified CPython 3.15.2 in the `python`/`all` profile; system Python unchanged |
| Swift | signiertes Ubuntu-Release, Architekturprüfung, SourceKit-LSP / signed Ubuntu release, architecture check, SourceKit-LSP |
| Node.js | signierte APT-Quelle; npm für globale Agentenpakete / signed APT source; npm for global agent packages |
| GitHub Actions | hashgeprüftes `actionlint`-Release für `amd64` und `arm64`; `gh` bleibt auf der Control Plane / hash-verified `actionlint` release for `amd64` and `arm64`; `gh` remains on the control plane |

**DE:** Im Container zeigen `dotnet --list-sdks` und `dotnet --list-runtimes`
den Unterschied: Ein `net10.0`-Programm kann mit der .NET-10-Runtime starten.
Ein Projekt, dessen `global.json` ein .NET-10-SDK verlangt, kann damit allein
nicht gebaut werden. Ein SDK-11-Projekt mit Ziel `net10.0` benötigt beim
Build gegebenenfalls zusätzliche Zielplattformpakete aus dem Paket-Feed.

**EN:** In the container, `dotnet --list-sdks` and `dotnet --list-runtimes`
show the distinction: A `net10.0` application can start on the .NET 10 runtime.
A project whose `global.json` requires an SDK 10 cannot build with that runtime
alone. An SDK 11 project targeting `net10.0` may need to restore additional
targeting packs from the package feed.

Das Swift-6-Archiv wird mit dem versionsspezifischen offiziellen
Release-Schlüssel und dessen fest erwarteter Fingerprint-Identität geprüft.
HTTP-komprimierte Schlüsselantworten werden vor dem GPG-Import dekomprimiert.

*The Swift 6 archive is verified with the version-specific official release
key and its fixed expected fingerprint identity. HTTP-compressed key responses
are decompressed before GPG import.*

Codex verwendet das paketierte Bubblewrap mit einem eng begrenzten,
rootless-kompatiblen Adapter. Er bindet die bereits vom aeusseren Container
isolierten `/dev`- und `/proc`-Dateisysteme ein und ersetzt nicht moegliche
synthetische Read-only-Remounts durch vorab root-eigene Metadatenverzeichnisse.
Der image-eigene Transaktionspfad `/home/adedev/codex-workspace` ist dafuer
vorbereitet; Host-Bind-Mounts werden nicht als verschachtelte Codex-
Schreibwurzel verwendet. / *Codex uses the packaged Bubblewrap through a
narrow rootless-compatible adapter. It passes through the `/dev` and `/proc`
filesystems already isolated by the outer container and replaces unsupported
synthetic read-only remounts with pre-created root-owned metadata directories.
The image-owned transaction path `/home/adedev/codex-workspace` is prepared for
that purpose; host bind mounts are not used as nested Codex writable roots.*

**DE:** Unterstützte Architekturen werden im Build explizit auf `amd64` und
`arm64` abgebildet. Ein unbekannter Wert bricht den Build ab, statt ein
unpassendes Artefakt zu laden.

**EN:** Supported architectures are mapped explicitly to `amd64` and `arm64`
during the build. An unknown value fails the build instead of downloading an
incorrect artifact.

## Host- und Image-Pruefung / Host and Image Guard

**DE:** `scripts/check-container-architecture.*` prueft physische Hardware,
Podman-Engine und optional ein Image. Die Standardplattform ist nativ:
`linux/arm64` auf Apple Silicon, `linux/amd64` auf Intel/AMD. Eine uebersetzte
macOS-Shell aendert diese Hardwareentscheidung nicht. Unbekannte Werte,
widersprechende Plattform-Umgebungsvariablen und nicht freigegebene
Abweichungen fuehren zum Fehlerstatus.

**EN:** `scripts/check-container-architecture.*` checks physical hardware,
the Podman engine, and optionally an image. The default target is native:
`linux/arm64` on Apple Silicon and `linux/amd64` on Intel/AMD. A translated
macOS shell does not change the hardware decision. Unknown values,
conflicting platform environment variables, and unapproved mismatches fail.

**DE:** `scripts/sandbox-lifecycle.*` bietet `build`, `up` und `recreate`.
Ein temporaerer Compose-Override setzt Image und Plattform explizit; bestehende
Mounts bleiben erhalten. Nach Build und vor Start wird das Image geprueft.
`up` ersetzt keine vorhandenen Container. `recreate` ist bewusst destruktiv
fuer deren beschreibbare Schicht: vorher Nutzerdaten sichern und Audit
exportieren. Keine Volumes werden geloescht. `scripts/build-and-sbom.*`
verwendet denselben Pruefvertrag, auch bei `SkipBuild`.

**EN:** `scripts/sandbox-lifecycle.*` exposes `build`, `up`, and `recreate`.
A temporary Compose override sets the image and platform explicitly without
changing mounts. Images are checked after build and before start. `up` never
replaces existing containers. `recreate` deliberately destroys their writable
layer: back up user data and export the audit first. Volumes are never removed.
The SBOM scripts use the same guard, including with `SkipBuild`.

**DE:** Cross-Builds brauchen sowohl eine explizite Plattform als auch
`-AllowCrossArchitecture` beziehungsweise `--allow-cross-architecture`.
Direkte Compose-Aufrufe umgehen die Host-Pruefung. Die Dockerfile-Auswahl
passender Binaries allein beweist keine native Host-Ausfuehrung. Die native
ARM64-Sandbox benoetigt keine Intel-Uebersetzung. Aussagen zum Lebenszyklus
von macOS-Intel-Apps gelten nicht automatisch fuer Linux-VM-Uebersetzung.
Die Befehle und Sicherungshinweise stehen im
[README](../../README.md#architekturgesicherter-neubau--architecture-checked-rebuild).

**EN:** Cross-builds require an explicit platform and the additional approval
option. Direct Compose calls bypass the host guard. Selecting correct target
binaries in the Dockerfile alone does not prove native host execution. The
native ARM64 sandbox needs no Intel translation. The lifecycle of Intel macOS
apps does not automatically describe translation inside Linux VMs. See the
README for commands and backup precautions.

## Agenten- und Sicherheitswerkzeuge / Agent and Security Tools

**DE:** OpenCode, Codex, Claude Code, Gemini CLI und GitHub Copilot CLI werden
als fest versionierte npm-Pakete installiert. Antigravity wird als
architekturspezifisches Release mit festem SHA256-Wert installiert. Syft wird
aus einem Releasearchiv geladen und gegen die veröffentlichte Checksumme
geprüft. Keine Installation nimmt einen Provider, ein Modell oder einen
Benutzeraccount vorweg.

**EN:** OpenCode, Codex, Claude Code, Gemini CLI, and GitHub Copilot CLI are
installed as fixed-version npm packages. Antigravity is installed from an
architecture-specific release with a fixed SHA256 value. Syft is downloaded
from a release archive and checked against the published checksum. No
installation preselects a provider, model, or user account.

**DE:** Codex erhält einen systemweiten Default-Layer und einen getrennten
Requirements-Layer. Der Default-Layer setzt das interaktive Verhalten; nur der
Requirements-Layer erzwingt die erlaubten Approval- und Sandbox-Mengen. Ein
Legacy-Managed-Layer würde diese Mengen unbeabsichtigt auf einzelne Werte
verengen und wird deshalb nicht erzeugt. OpenCode erhält eine kommentierte
Berechtigungskonfiguration. Benutzerzustand wird erst zur Laufzeit in
getrennten Volumes geschrieben.

**EN:** Codex receives a system-wide default layer and a separate requirements
layer. The default layer defines interactive behavior; only the requirements
layer constrains the allowed approval and sandbox sets. A legacy managed layer
would unintentionally narrow those sets to single values and is therefore not
created. OpenCode receives a commented permission configuration. User state is
written only at runtime into separate volumes.

## Spec Kit / Spec Kit

**DE:** Spec Kit wird mit `uv tool install` aus einem festgelegten Git-Tag
installiert. Der anschließende Python-Patch verändert nur die Kopieroperation,
damit Initialisierung auf Windows-/WSL2-Bind-Mounts stabiler funktioniert. Er
darf keine Spec-Kit-Kommandosemantik verändern.

**EN:** Spec Kit is installed with `uv tool install` from a fixed Git tag. The
following Python patch changes only the copy operation so initialization works
more reliably on Windows and WSL2 bind mounts. It must not change Spec Kit
command semantics.

## Benutzer und Dateirechte / User and File Permissions

**DE:** Systempakete und Dateien werden als `root` in das Image installiert.
Danach wird der Benutzer `adedev` angelegt. Der finale `USER` ist `adedev`;
auch der Compose-Service startet nicht privilegiert. `/dotnet-build` und die
Agentenverzeichnisse sind für diesen Benutzer vorbereitet.

**EN:** System packages and files are installed into the image as `root`.
Then user `adedev` is created. The final `USER` is `adedev`; the Compose service
also starts without privileged mode. `/dotnet-build` and agent directories are
prepared for this user.

## Eingebettete Home Baseline / Embedded Home Baseline

**DE:** `home-baseline.lock.json` enthält öffentliche Quelle, optionalen Release-Tag,
exakten Commit und Lizenz. Der Build prüft den Commit und gegebenenfalls den Tag, erstellt einen
shallow Git-Checkout unter `/opt/home-baseline` und entfernt Schreibrechte.
`/home/adedev/home-baseline-source` ist der kanonische Link;
`/home/adedev/home-baseline-tmp` bleibt nur als veralteter Kompatibilitätslink.

**EN:** `home-baseline.lock.json` records the public source, optional release tag, exact
commit, and license. The build verifies the commit and any tag, creates a shallow Git
checkout under `/opt/home-baseline`, and removes write permissions.
`/home/adedev/home-baseline-source` is the canonical link;
`/home/adedev/home-baseline-tmp` remains only as a deprecated compatibility
link.

**DE:** Die interaktive CLI bleibt auf Spec Kit 1.2.3. Für die delegierte
Preset-Reparatur installiert der Build separat die [Level-0-Testversion](https://github.com/hindermath/home-baseline/blob/main/.github/workflows/assurance-preset.yml)
0.12.11 aus Commit `e802a7dd52a6eceba9403cbbf40e60dced043238`.
Der Generator unter `/opt/home-baseline-cli` ist schreibgeschützt und gehört
nicht zum allgemeinen Suchpfad. So bleiben auch inaktive Agenten registriert
und die Ausführungsrechte der Archive erhalten.

**EN:** The interactive CLI remains on Spec Kit 1.2.3. Delegated preset
repair uses the separate [Level 0 test version](https://github.com/hindermath/home-baseline/blob/main/.github/workflows/assurance-preset.yml)
0.12.11 from commit `e802a7dd52a6eceba9403cbbf40e60dced043238`.
The read-only generator under `/opt/home-baseline-cli` stays outside the
general search path. This preserves inactive agent registrations and the
archives' executable bits.

**DE:** Beim Build lädt `scripts/lib/build_preset_cache.py` die 15 öffentlichen
ZIP-Archive aus der eingebetteten Standardmatrix. Die Quellenliste
`docs/maintenance/preset-source-lock.json` im selben Checkout bindet Adresse,
Tag, Commit und Prüfsumme. Nur nach vollständiger Prüfung stehen die Archive
schreibgeschützt unter `/opt/home-baseline-presets`. Ein fehlendes oder
abweichendes Archiv stoppt den Build. Das optionale 16. Preset bleibt außen vor.

**EN:** At build time, `scripts/lib/build_preset_cache.py` downloads 15 public
ZIPs from the embedded default matrix. The same checkout's source lock
`docs/maintenance/preset-source-lock.json` pins URL, tag, commit and checksum.
Only a fully verified set becomes available read-only at
`/opt/home-baseline-presets`. A missing or mismatched archive stops the build.
The optional sixteenth preset stays excluded.

**DE:** Dieser Lock ist die exakte Wahrheit fuer den eingebetteten und offline
lesbaren Stand. Die
[Home-Baseline-Architektur auf `main`](https://github.com/hindermath/home-baseline/blob/main/docs/architecture/source-and-home-runtime.md)
beschreibt den aktuellen Upstream-Vertrag und kann neuer als das Image sein.
Home Baseline besitzt den Lernpfad, die Git-/Hosting-Governance sowie den
Source-/Runtime-Vertrag. Dieses Repository besitzt Build, Werkzeugversionen,
Mounts, Containerbefehle und den installierten Runtime-Wrapper.

**EN:** This lock is the exact source of truth for the embedded,
offline-readable state. The
[Home Baseline architecture on `main`](https://github.com/hindermath/home-baseline/blob/main/docs/architecture/source-and-home-runtime.md)
describes the current upstream contract and may be newer than the image. Home
Baseline owns the learner path, Git and hosting governance, and the source and
runtime contract. This repository owns the build, tool versions, mounts,
container commands, and installed runtime wrapper.

**DE:** Beim Bau mit Netzwerkzugriff lädt root die 15 ZIP-Dateien per HTTPS.
Der Build lädt dafür das durch den Commit gebundene Level-0-Modul
`maintenance_preset_repair.py` und nutzt `prepare()` ausschließlich zur Prüfung.
Er führt keinen Code aus den ZIPs aus. Für den Generator prüft er das
Quellarchiv und alle Laufzeit- und Build-Abhängigkeiten einschließlich
Hatchling anhand der SHA-256-Werte in Dockerfile und
[Versionsliste](../../spec-kit/offline-generator.txt). Der lokale Build der
CLI erfolgt mit deaktiviertem uv-Netzzugriff und ohne neue Abhängigkeitsauflösung.
Beim Containerstart läuft keine Wartung. Nur der
explizite Wrapper `sync-home-baseline-runtime` kennt die drei Modi
`--dry-run`, `--check-only` und `--apply`. Ein Schreibmodus benötigt einen
bewussten Aufruf und bleibt auf manifestdefinierte `homeRuntime`-Inhalte
begrenzt.

**EN:** During the networked build root downloads 15 ZIPs over HTTPS.
The build loads the commit-bound Level 0 module `maintenance_preset_repair.py`
and calls `prepare()` only for validation. No ZIP code runs. The generator
source archive and all build and runtime dependencies including Hatchling
are checked against SHA-256 values in the Dockerfile and
[lock file](../../spec-kit/offline-generator.txt). The CLI build uses
offline uv with no new dependency resolution. No maintenance runs on startup. Only
the explicit `sync-home-baseline-runtime` wrapper supports the three modes
`--dry-run`, `--check-only`, and `--apply`. A write mode needs a deliberate
call and remains limited to manifest-defined `homeRuntime` content.

## Entrypoint und Lebenszyklus / Entrypoint and Lifecycle

**DE:** `ade-entrypoint` startet den Compose-Prozess als Kindprozess. Bei
`TERM`, `INT` und normalem Ende versucht er einmal, `audit-export` auszuführen.
Dieser Best-Effort-Hook ersetzt nicht den dokumentierten Stop-Wrapper, weil ein
Hard Kill oder Hostabbruch den Hook umgehen kann.

**EN:** `ade-entrypoint` starts the Compose process as a child. On `TERM`,
`INT`, and normal exit, it attempts to run `audit-export` once. This
best-effort hook does not replace the documented stop wrapper because a hard
kill or host abort can bypass it.

## Änderungskontrolle / Change Control

**DE:** Bei Änderungen am Dockerfile mindestens Pin-Register, Digest-
und Checksum-Verträge, beide Architekturen, Build, Toolversionen, Smoke-Test,
SBOM und Dokumentation prüfen. Ein erfolgreicher Build auf nur einer
Architektur ist kein vollständiger Multi-Arch-Nachweis.

**EN:** For Dockerfile changes, verify at least the pin registry, digest and
checksum contracts, both architectures, build, tool versions, smoke test,
SBOM, and documentation. A successful build on one architecture is not full
multi-architecture evidence.

Weiter zu [Compose und Speicher](compose-und-speicher.md). / Continue with
[Compose and storage](compose-und-speicher.md).

## Belegter Image- und Lieferkettenstand / Evidenced Image and Supply-Chain State

**DE:** Der finale lokale Build erzeugte genau das Image
`sha256:5bec1910211e61f60d140907a75689f9f6e31c2ec5baceaac7ff10b99d846eaf`.
Ein erneuter Build ist fuer diesen Feature-Lauf nur erlaubt, wenn sich das
technische Image-Subject aendert. Die Laufzeitpruefung bestaetigte sechs
Sprachfamilien, PowerShell und Node.js sowie OpenCode, Codex, Claude Code,
Gemini CLI, Antigravity CLI und GitHub Copilot CLI ohne Provideraufruf.

**EN:** The final local build produced exactly the image above. This feature
run may rebuild only if the technical image subject changes. Runtime checks
confirmed six language families, PowerShell and Node.js, plus OpenCode,
Codex, Claude Code, Gemini CLI, Antigravity CLI, and GitHub Copilot CLI without
a provider call.

**DE:** Syft 1.46.0 erzeugte genau eine aktuelle CycloneDX-SBOM. Der
digest-gepinnte Grype-Scanner 0.117.0 meldete 1.346 Matches in 426
Advisory-Gruppen. Alle bleiben `in_triage`; 14 Critical- und 360 High-Matches
sind offen. Das ist ein sichtbarer Blocker, keine Risikoakzeptanz und kein
technischer `not affected`-Nachweis.

**EN:** Syft 1.46.0 generated one current CycloneDX SBOM. Digest-pinned Grype
0.117.0 reported 1,346 matches across 426 advisory groups. All remain
`in_triage`, including 14 Critical and 360 High matches. This is a visible
blocker, not risk acceptance or a technical `not affected` decision.
