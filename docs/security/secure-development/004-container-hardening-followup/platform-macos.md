# macOS ARM64: getrennter Kandidat / separate candidate

## 26.12.2026 · Mac C · T059 · Teilnachweis / Partial evidence

DE: Auf Apple Silicon lief ein isolierter Test mit nativer Rootless-Verbindung.
Basis `9d63f0413d431869c86156b70de88aa78ba99bf8`. Die 23 Build-Eingaben
stammten aus Git. Das verwendete Testimage ist ein Derivat. Es gibt keine
Abnahme des unveränderten Dockerfiles oder des Webzugangs. Die getrennte
[Messdatei](mac-c-runtime-2026-12-26.json) enthält Eingabehashes, Argumente,
Schichtbezug, Grenzen und Prüfsummen der lokalen Ausgaben.

EN: Apple Silicon used a separate native rootless connection. The 23 build
inputs came from the Git revision above. The tested image was a derivative.
Neither the unchanged Dockerfile nor web access is accepted. The linked
measurement file records input hashes, arguments, layer identity, limits
and digests of local outputs.

| UTC · 26.12.2026 | Ergebnis / Result |
| --- | --- |
| 16:56:03–17:40:40 | Swift 6.4.2, TLS-Abbruch / connection ended, curl 56 |
| 17:42:34–18:03:24 | 45 Cache-Schritte / cached steps, erneut / repeat curl 56 |
| 18:07:22–18:40:28 | 66 geprüfte Bytebereiche / verified ranges, 1102122483 bytes |
| 18:40:40–19:07:27 | Swift-Signatur und Schlüsselbindung gültig / signature and signer verified. Stopp bei / stopped at 10660524032 bytes free |
| 19:09:27–19:47:14 | Fortsetzung ab Schicht 49 / continued from layer 49, exit 0 |
| 19:47–19:49 | Offline-Profile und ARM64-Verträge / offline profiles and ARM64 contracts |

DE: Die ersten beiden Versuche verwendeten das Original mit `--pull`.
Im temporären Dockerfile ersetzte ein schreibgeschützter Mount den
Swift-Archivdownload. Die Signaturprüfung bestätigte den vorgegebenen
Fingerabdruck. GPG meldete fehlendes persönliches Vertrauen in den Schlüssel.
Nach dem Speicherstopp wurde die lokale Schicht 49 per ID festgelegt.
Die Fortsetzung nutzte die ursprünglichen ARG-Werte, `--pull=never` und einen
eigenen npm-Cache, der vor dem Speichern der Schicht entfernt wurde.
Kein Rosetta- oder AMD64-Ersatz. Der niedrigste gemessene Platz in allen
Builds betrug 9,93 GiB. Stoppgrenze 10 GiB, geforderte Reserve 8 GiB.

EN: The first two attempts used the original with `--pull`. The temporary
Dockerfile used a read-only mount for the Swift archive. Verification
confirmed the required signer. GPG warned that the key lacked personal
trust. After the storage stop, the continuation used the exact local layer
49, original ARG values, `--pull=never` and a private npm cache removed
before committing the layer. No Rosetta or AMD64 fallback. Minimum observed
free space was 9.93 GiB with a 10 GiB stop threshold and 8 GiB required.

**linux/arm64 · all · 10245161299 bytes**
`sha256:32e4e039fde4d1ff20d74341cc8a4b4d5923b86ec1561a30fbefc1fbd27cf37d`

| Prüfung / Check | Standard / Default | Schreibgeschützt / Read-only |
| --- | --- | --- |
| Root-Dateisystem / Root filesystem | rw | ro |
| adedev UID/GID | 1655/1655 | 1655/1655 |
| CapPrm, CapEff, CapBnd, CapAmb | 0 | 0 |
| NoNewPrivs | 1 | 1 |
| Hostports / Host ports | 0 | 0 |
| JSON, Markdown → PDF, Sprachen / languages | 0, 0, 0 | 0, 0, 0 nach Anpassung / after adjustment |

DE: Die abgeleiteten Compose-Einmalprofile nutzten nur flüchtige
Testverzeichnisse, keine persönlichen Bindings, keine Env-Datei und
kein Netzwerk. Zunächst scheiterte der Codex-Sitzungsstart am
schreibgeschützten Home. Ein flüchtiges Verzeichnis für
`/home/adedev/smoke-tests` behob das. Das Entpacken scheiterte danach an
256 MiB Cache. Mit 768 MiB für Cache und Copilot wurden 413 MiB im Cache
belegt. Die Sprachtests liefen mit .NET, Java, Go, Rust, Python und Swift
sowie PowerShell und Node.js. Die absichtlich fehlende lokale Referenz
wurde erkannt. Der PDF-Test bestätigt keine Barrierefreiheit.
Der gesonderte ARM64-Vertragstest mit zehn Fällen lief als Container-UID 0
unter Rootless, ohne Capabilities und ohne Netzwerk. Kein Modellaufruf,
kein Webserver, kein Browser, kein SSH- oder Editorzugang zum Container.

EN: The derived one-off Compose profiles used only temporary test paths,
no personal mounts, environment file or network. Initial Codex session
startup failed on the read-only home. A temporary smoke-tests directory
fixed it. Package extraction then ran out of space with a 256 MiB cache.
With 768 MiB limits for cache and Copilot, cache use reached 413 MiB.
Language checks exercised .NET, Java, Go, Rust, Python, Swift, PowerShell
and Node.js. The deliberately missing link was detected. PDF accessibility
remains unverified. A separate ten-case ARM64 contract test used container
UID 0 under rootless Podman with no capabilities or network. No model turn,
web server, browser, SSH login or editor attachment to the container.

## 2026-12-24 · Daybreak-Korrekturen / Daybreak remediation

DE: [Lokale Korrekturen](daybreak-remediation.md) und
[Laufzeitnachweis](daybreak-remediation-evidence.json) belegen den
abgesicherten Git-Helfer und den synthetischen Codex-Prozesstest auf
einem getrennten ARM64-Derivat. Die vollständige Plattform- und
Coverage-Abnahme bleibt offen. Kein Einsatz in der geschützten Umgebung.

EN: The linked local changes and runtime evidence cover the hardened Git
helper and synthetic Codex process test on a separate ARM64 derivative.
Full platform and coverage acceptance remain open. No protected runtime
deployment occurred.

## 2026-12-23 · LP7.7 beendet / LP7.7 closed

DE: Beim Zwischenreview A (LP7.7b.4) blieben drei Sperren bestehen.
Die [Zugangsentscheidung](../../../architecture/004-container-hardening-followup/context-and-decisions.md)
beendet den Editorpfad. Kein weiterer Attach. Der frühere Schutzstopp bleibt
dokumentiert. T059 und G004-15 bleiben offen, insbesondere für das aktuelle
Read-only-Profil und die getrennte OpenCode-Web-Abnahme nach Q5.
Der Wechsel des Abnahmekriteriums ergibt keinen bestandenen Test.

EN: Three blockers remained at interim review A (LP7.7b.4).
The access decision ends the editor path. Do not retry attachment.
Preserve the previous safety stop below. T059 and G004-15 remain open,
including the current read-only profile and separate Q5 OpenCode Web checks.
Changing the criterion grants no test pass.

## 2026-12-23 · LP7.7 B · Attach beobachtet, Abnahme blockiert / Attachment observed, acceptance blocked

**Verbindliches Zwischenreview.** VS Code verband sich mit dem geprüften
Rootless-Kandidaten. Dev Containers richtete eine Weiterleitung zum
SSH-Agenten des Hosts und Git-Anmeldehilfen ein. Das verletzte die
vereinbarte Trennung. Die Verbindung wurde vor dem Öffnen des Testprojekts
getrennt. Es wurden keine Zugangsdaten angefordert und keine Schlüssel
getestet. Der Befund belegt keine Nutzung oder Offenlegung von Zugangsdaten.
T059 und G004-15 bleiben offen.

**Mandatory interim review.** VS Code connected to the verified rootless
candidate. Dev Containers configured host SSH agent forwarding and Git
credential helpers. This violated the required separation. The connection
was closed before opening the test project. The operator neither requested
credentials nor tested keys. The observation does not establish credential
use or disclosure. T059 and G004-15 remain open.

| Prüfkontext / Test context | Wert / Value |
|---|---|
| Git | `1aec1005568697fa720a5a505218f6446b1b589b` |
| Image ID | `sha256:2a2481da1e3bac5ce124c78af42d4b1eee99d5b9425aa6af49d95d2a4de34b15` |
| Container ID | `b5435160788c8f68392b81b6231c69c17d1d21ac3f3441c23769b6df7a9dbe63` |
| System | Mac C, AppleHV, Linux ARM64, rootless Podman 6.0.2, `all`, `adedev` 1655:1655 |
| Editor | VS Code Stable 1.151.1, Dev Containers 0.491.0 |
| Server commit | `5333c1dd678257d8b3d71cbd683e0923ad2d3d0d` |
| UTC 2026-12-23 | 21:55:51–22:01:37 |
| Compose SHA-256 | `7a95b4a3ee59291c49a7a14d4097e99bf439103238c881d40062d71f29c4a0c7` |
| Ereignisse / Events SHA-256 | `5f30e4232bfc5e55e82bfb20038e73d7e6535607c5ed4caf10f8079c1b60f716` |
| Bereinigter Auszug / Redacted observations SHA-256 | `36211bef78cf39b598a0484f880df0cb08963225b16a5d11b36cf9c588c7c3a0` |
| Speicherproben / Storage samples SHA-256 | `0b4769dcea14bd9d40dab98bc86ba08be20f727c31a9ceb0ab7d690267c44113` |

### Ablauf und Grenzen

1. Der Start mit dem langen privaten Pfad scheiterte am lokalen
   `1.15-main.sock` mit `EINVAL`. Beim Fensterabruf öffnete sich ein
   leeres Standardfenster. Es wurde ohne Projekt oder Attach geschlossen.
   Ein kürzerer privater Pfad mit identischer Einstellungsdatei funktionierte.
   Die Prozessargumente bestätigten getrennte Benutzerdaten und Erweiterungen.
2. Der Auswahldialog von `Dev Containers: Attach to Running Container`
   zeigte die vollständige Container- und Image-ID. Die Erweiterung nutzte
   die explizite Rootless-Verbindung. VS Code zeigte `Connected to remote`
   und `No forwarded ports`. Der zusätzliche Loopback-Port 41775 gehörte
   laut Protokoll und Prozessprüfung zum Editorserver. Kein veröffentlichter
   Anwendungsport, keine TCP-Listener auf 5100–5199 bei den Messungen.
3. Vor dem Attach gab es keinen Git-Helfer. Um 22:00:10 UTC meldete das
   Protokoll Weiterleitungen für SSH-Agent und X11 zum Host. Es protokollierte
   auch die Einrichtung von `credential.helper` auf System- und Benutzerebene
   im Container. Beide Einträge wurden dort bestätigt. Der Testprozess
   startete ohne `SSH_AUTH_SOCK` in seiner vorgegebenen Umgebung. Die
   isolierte Einstellung `dev.containers.gitCredentialHelperConfigLocation`
   blieb auf `none`. Die Ursache ist offen. Die leere Ports-Ansicht reicht
   als Nachweis der Trennung nicht aus.
4. Die Kontrolle per Podman bestätigte Markierung und Architektur. Die
   Bestätigung im integrierten Terminal, Bearbeiten, Vervollständigung,
   Fehlerdiagnose, Navigation und Go-Start im Editor entfielen wegen des
   Schutzstopps. Die Go-Erweiterung wurde nur bereitgestellt.
5. Nach `Remote: Close Remote Connection` und dem Schließen des Testeditors
   verschwand der Editorlistener. [Audit und Abgleich](platform-parity.md)
   bestanden. Kurzprofil, Rohprotokolle der Etappe B, synthetisches Passwort
   und Testprojekt wurden entfernt. Vor einer Wiederholung muss geklärt sein,
   wie sich die Hostweiterleitungen und die Git-Helfer wirksam verhindern lassen.

### Procedure and limits

1. Launching with the long private path failed at the local
   `1.15-main.sock` with `EINVAL`. Window discovery opened an empty
   default window. It was closed without opening a project or attaching.
   A shorter private path with identical settings worked. Process arguments
   confirmed separate user data and extensions.
2. The `Dev Containers: Attach to Running Container` picker showed the
   full container and image IDs. The extension used the explicit rootless
   connection. VS Code showed `Connected to remote` and `No forwarded ports`.
   Logs and process checks attributed the additional loopback port 41775 to
   the editor server. No application ports were published. Samples showed
   no TCP listeners on 5100–5199.
3. Before attachment there was no Git helper. At 22:00:10 UTC the log
   reported SSH agent and X11 forwarding to the host. It also recorded
   configuration of `credential.helper` at system and user scope in the
   container. Both entries were confirmed there. The supplied launch
   environment omitted `SSH_AUTH_SOCK`. The isolated setting
   `dev.containers.gitCredentialHelperConfigLocation` remained `none`.
   The cause is open. An empty Ports view alone cannot establish separation.
4. Podman checks confirmed the marker and architecture. The safety stop
   prevented integrated terminal confirmation, editing, completion,
   diagnostics, navigation and running Go in the editor. The Go extension
   was staged only.
5. After `Remote: Close Remote Connection` and editor shutdown, the
   editor listener disappeared. [Audit and comparison](platform-parity.md)
   passed. The short profile, stage B raw logs, synthetic password and
   test project were removed. Determine how to prevent host forwarding
   and Git helper setup before a repeat attempt.

## 2026-12-23 · LP7.7 A · VS Code vorbereitet / VS Code prepared

**Verbindliches Zwischenreview vor dem Start.** Die isolierte VS-Code-CLI
meldete ausschließlich Dev Containers 0.491.0 als installierte Erweiterung.
Go 0.60.0 liegt als geprüftes lokales Erweiterungspaket bereit. Kein
Editorfenster, kein Containerstart, kein Attach. T059 und G004-15 bleiben offen.

**Mandatory interim review before startup.** The isolated VS Code CLI
listed only Dev Containers 0.491.0 as an installed extension. Go 0.60.0
is staged as a checked local extension package. No editor window, container
startup or attachment. T059 and G004-15 remain open.

| Prüfkontext / Test context | Wert / Value |
|---|---|
| Git | `1aec1005568697fa720a5a505218f6446b1b589b` |
| LP7.6 Image ID | `sha256:2a2481da1e3bac5ce124c78af42d4b1eee99d5b9425aa6af49d95d2a4de34b15` |
| VS Code Stable 1.151.1 | `5333c1dd678257d8b3d71cbd683e0923ad2d3d0d` |
| Server Linux ARM64 SHA-256 | `7638f9fd9bb5bc1c0ccfed09db61be980d261eb081a75ebda7f925a739df3d9a` |
| Dev Containers VSIX SHA-256 | `acb648dc04610d54e28d6e8227ae5cfbb64c9a6dbee496c22872a0593ab7bcc0` |
| Go VSIX SHA-256 | `82de4771d5db6172739d6267a3a7c49045f1928fb181d75c4b0ef97bca15f677` |
| Einstellungen / Settings SHA-256 | `82862f9377568e32c7f0bee0c4a52257c0ea94540f2260b1af8991a87f61f23a` |
| Ereignisse / Events SHA-256 | `8c29d1ea1cf1208fd483c063a03eaa78b7add9c18d604fee7c3f3423b682d558` |
| Speicherproben / Storage samples SHA-256 | `5e46556dc28aa73532b382b1763814dca198bd749cff1faafde8122076d2b7c7` |

DE: Das Testprofil trennt Home, Benutzerdaten, Erweiterungen und
Servercache. Die private Verbindungsliste enthält nur den Rootless-Zugang.
Podman meldete mit und ohne explizites Verbindungsargument im Testkontext
Rootless, ARM64, das erwartete Image und null Container. Der globale
Standard blieb rootful. Das [Microsoft-Archiv](https://update.code.visualstudio.com/commit:5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/server-linux-arm64/stable)
stimmte mit der SHA-256-Angabe des Herstellers überein. Version, Commit
und ARM64-Architektur wurden im Archiv geprüft. Der Server wurde weder
installiert noch ausgeführt.

Die Testeinstellungen deaktivieren automatische und wiederhergestellte
Portweiterleitungen, Git-Konfigurationsübernahme und die Einrichtung von
Git- und Docker-Anmeldehilfen. Die Startumgebung enthält keinen
`SSH_AUTH_SOCK`. Die Wirksamkeit während einer Verbindung bleibt Gegenstand
von Etappe B. Vorher und nachher stimmten die Listener-Portmengen auf Mac
und VM überein, TCP 5100–5199 blieb in beiden Stichproben frei.
Die Bestandsprüfsummen entsprachen LP7.6. Von 21:47:06 bis 21:49:23 UTC
ergaben 540 Messungen mindestens 16,82 GiB frei in der VM, kein Alarm.

EN: The test profile separates home, user data, extensions and server
cache. Its private connection list contains only the rootless endpoint.
With and without an explicit connection argument, Podman in this context
reported rootless ARM64, the expected image and zero containers. The global
default stayed rootful. The [Microsoft archive](https://update.code.visualstudio.com/commit:5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/server-linux-arm64/stable)
matched the vendor's SHA-256 value. The version, commit and ARM64
architecture were checked inside the archive. The server was neither
installed nor run.

The test settings disable automatic and restored port forwarding, Git
configuration copying and Git and Docker credential helper setup. The
launch environment omits `SSH_AUTH_SOCK`. Effective behavior during
attachment remains for stage B. The sets of listening ports on the Mac
and VM matched before and after preparation. Neither sample showed TCP
listeners on 5100–5199. Inventory hashes matched LP7.6. Across 540 samples
from 21:47:06 to 21:49:23 UTC, at least 16.82 GiB remained free in the VM.
No alarm triggered.

## 2026-12-23 · LP7.6 · Funktionsmatrix / Functional checks

**Verbindliches Zwischenreview.** Die sechs Sprachbeispiele sowie die
Dokumentations- und JSON-Prüfungen bestanden offline. Das beschreibbare
LP7.4b-Profil veröffentlichte keine Ports. Das Projekt wurde nach
geprüftem Audit-Export gestoppt. Die Swift-Warnungen bleiben offen.
Kein VS-Code-Attach, kein Read-only-Lauf. T059 und G004-15 bleiben offen.

**Mandatory interim review.** All six language examples, documentation
and JSON checks passed offline. The writable LP7.4b profile published no
ports. The project stopped after verified audit export. Swift warnings
remain open. No VS Code attachment or read-only run took place. T059 and
G004-15 remain open.

| Prüfkontext / Test context | Wert / Value |
|---|---|
| Git | `1aec1005568697fa720a5a505218f6446b1b589b` |
| Image ID | `sha256:2a2481da1e3bac5ce124c78af42d4b1eee99d5b9425aa6af49d95d2a4de34b15` |
| Container ID | `dc39cadd953e99846e5c0febba1f21d1ddafd12ef50cfbf800cd2320c4b220f2` |
| System | Mac C, AppleHV, Linux ARM64, rootless Podman 6.0.2, `all`, `adedev` 1655:1655 |
| UTC 2026-12-23 | 21:34:50–21:37:20 |
| Compose SHA-256 | `7a95b4a3ee59291c49a7a14d4097e99bf439103238c881d40062d71f29c4a0c7` |
| Ereignisse / Events SHA-256 | `f0804f99b240f1a1272fba43613c377b7c5542714135d3aa4a4f199127b7e51e` |
| Speicherproben / Storage samples SHA-256 | `27b4feb528d4baa5d0384cd967c2cc6c378898a333611e7483fa9688be1d1003` |
| JSON SHA-256 | `94018b93191990c7e0df6dbd44a216d8d7f975a52135ebea39f6acedeed2e05f` |

### Ausführung / Execution

DE: Die Compose-Datei entsprach LP7.4b bytegenau. Nach dem Start wurde
nur der Kandidat von seiner Testbrücke getrennt. Vor den Tests war nur
Loopback vorhanden. Ohne Netz fehlt das Feld `Networks` in der Inspektion.
Die erste Vorprüfung des Hilfsskripts brach deshalb vor der Dateiübertragung
ab. Die korrigierte Prüfung verlangte zusätzlich die Schnittstellenliste
`lo`. Alle fünf Dateien stimmten im Container mit dem Git-Stand überein.
Die Bash-Skripte liefen als Dateien mit relativen Pfaden, weil
`BASH_SOURCE` im Quickstart-Aufruf über Standardeingabe fehlt.
Keine Änderungen an den Tests, kein zusätzlicher Download, Pull oder Build
des Images. Codex prüfte lokal die Konfiguration und den Sitzungsstart
ohne Modellanfrage.

EN: The Compose file matched LP7.4b byte for byte. Only the candidate was
disconnected from its test bridge after startup. Only loopback remained.
With no attached network the inspection omitted `Networks`, so the initial
helper check stopped before file transfer. The corrected check also
required the interface list to contain only `lo`. All five container files
matched Git. Bash ran real files with relative paths because the quickstart
invocation via standard input lacks `BASH_SOURCE`. The tests were unchanged.
No extra downloads, image pull or image build. Codex checked configuration
and local session startup without a model request.

| Aufruf im Testordner / Command in test directory | UTC | Exit |
|---|---|---:|
| `bash smoke-test-toolchains.sh` | 21:35:17–21:35:36 | 0 |
| `bash smoke-test-documentation.sh` | 21:35:37 | 0 |
| `bash smoke-test-toolchains.sh --json` | 21:35:37–21:35:43 | 0 |
| `bash smoke-test-toolchains.sh --json --repo "$PWD/sdk-test"` (synthetisch / synthetic) | 21:36:18–21:36:24 | 0 |

| Datei unter `scripts/` / File under `scripts/` | SHA-256 |
|---|---|
| `smoke-test-toolchains.sh` | `1f2d679c5369c39ac476448b6a14f072a7a4b4cb7279f76894c7c5acc8ae87f9` |
| `smoke-test-documentation.sh` | `63878daeb7b82f0c9f040d8d7e88165f4217cf29c0ea6fe89235ba24a154f1fc` |
| `lib/codex_session_smoke.py` | `67f1b72766b39f917833c9e5e5fe5edd9820501863abd6eb7f9cdd58eae97e77` |
| `tests/fixtures/documentation-toolchain/reference.md` | `379fe1d9208abf70de2418f69fc61ec406f685705859d2d6081ea638e43176cd` |
| `tests/fixtures/documentation-toolchain/technical-documentation.md` | `5ab2f383e40858fdb34a58d8f1660e87b8d4d7d62932e31c03896b378b487a1b` |

### Ergebnisse / Results

| Werkzeug / Tool | Geprüftes Ergebnis / Observed result |
|---|---|
| .NET SDK 11.0.100 | C# mit .NET 11 und separater .NET-10-Laufzeitprobe / C# on .NET 11 and separate .NET 10 runtime probe |
| OpenJDK 25.0.5.1 | `javac`, `java`, `hello from java` |
| Go 1.27.3 | `go test`, `go build`, `go: 42` |
| Rust 1.99.1 | Clippy, zusätzlicher Test 1/1 und Programm / extra test 1/1 and executable, `rust: 42` |
| Python 3.15.2 | `venv`, `hello from python` |
| Swift 6.4.2 | Direkt und per / directly and via `swift run`, `Hello, world!` |
| Shell, Node, Spec Kit | Bash 5.3.9, PowerShell 7.7.0, Node.js 24.24.0, npm 12.2.2, Specify 1.2.3, `specify check` exit 0 |
| Agenten-CLIs / Agent CLIs | Codex 0.164.0, Claude Code 2.1.319, OpenCode 2.2.6, Copilot 1.0.106, Gemini 0.65.0, Antigravity 1.4.7 |
| Sprachserver / Language servers | gopls 0.24.0, rust-analyzer 1.99.1, SourceKit-LSP (Swift 6.4.2), Tinymist 0.15.12 |
| Dokumentation / Documentation | Pandoc 3.12.1, Lychee 0.24.2, Typst 0.15.1, Tinymist 0.15.12 |

DE: JSON 1.0 meldete `linux/aarch64`, 15-mal `Pass` und für `gh`
`ControlPlane`. Ohne Repository war die SDK-Auswahl `NotApplicable`.
Mit synthetischer `global.json` und deaktiviertem Roll-forward stimmten
Anforderung und Auswahl 11.0.100 überein. Alle vier Sprachserver
initialisierten und beendeten das lokale Editorprotokoll erfolgreich.
Die separate Versionsreihe endete mit Exit 1, weil SourceKit-LSP
`--version` ablehnte (Exit 64). Der Server lieferte keine eigene Version.
Tinymist meldete beim Beenden die während des Herunterfahrens empfangene
`exit`-Nachricht als Warnung und endete mit Exit 0.

EN: JSON 1.0 reported `linux/aarch64`, 15 `Pass` entries and `ControlPlane`
for `gh`. SDK selection was `NotApplicable` without a repository. A synthetic
`global.json` with roll-forward disabled requested and selected 11.0.100.
All four language servers initialized and shut down using the local editor
protocol. The separate version batch exited 1 because SourceKit-LSP rejected
`--version` (exit 64). It reported no independent version. Tinymist warned
about receiving the `exit` notification during shutdown and exited 0.

SourceKit-LSP SHA-256: `a3dba4eabbc148eaec690918725a1bbe0d4d91af293a8e69d2784a48c5ebaf8f`.

### UPD-SMOKE-WARN

DE: Beide Swift-Starts endeten mit Exit 0 und identischer Ausgabe.
Nur `swift run SwiftSmoke` meldete die beiden folgenden Warnungen.
Keine Warnung über SwiftPM-Schreiborte in dieser Variante.

EN: Both Swift launches exited 0 with identical output. Only
`swift run SwiftSmoke` emitted the following warnings. This variant
showed no SwiftPM write-path warnings.

```text
warning: safeExec: signal(32, SIG_DFL) failed: Invalid argument
warning: safeExec: signal(33, SIG_DFL) failed: Invalid argument
```

DE: Lychee erkannte den absichtlich defekten Link. Pandoc und Typst erzeugten
eine einseitige PDF. `pdfinfo` und `pdftotext -layout` 26.01.0
(`poppler-utils 26.01.0-2ubuntu0.3`) lieferten für dieselbe Datei Exit 0
und leere Fehlerausgaben. Die frühere Warnung war hier nicht reproduzierbar.
Alle sechs Textmerkmale bestanden. PDF-Barrierefreiheit bleibt ungeprüft.

EN: Lychee detected the intentionally broken link. Pandoc and Typst created
a one-page PDF. Both `pdfinfo` and `pdftotext -layout` 26.01.0
(`poppler-utils 26.01.0-2ubuntu0.3`) exited 0 with empty standard error on
the same file. The previous warning did not recur here. All six text checks
passed. PDF accessibility remains untested.

PDF SHA-256: `8e9f5296d964c3de01c5bf72dae18410555c4faafafa389b7393fb0dcb7141bc`.

## 2026-12-23 · LP7.4b · Ohne Hostports / No host ports

**Verbindliches Zwischenreview.** Der isolierte ARM64-Kandidat war ohne
veröffentlichte Ports gesund. Der Zugriff aus einem zweiten Netz über
`host.containers.internal:5199` wurde abgelehnt. Die internen OpenCode-Tests
bestanden unmittelbar davor und danach. Der Lauf endete nach dem Audit-Stopp.
T059 und G004-15 bleiben offen.

**Mandatory interim review.** The isolated ARM64 candidate was healthy with
no published ports. The connection from a second network through
`host.containers.internal:5199` was refused. Internal OpenCode checks passed
immediately before and after this control. The run ended after audited
shutdown. T059 and G004-15 remain open.

| Prüfkontext / Test context | Wert / Value |
|---|---|
| Git | `1aec1005568697fa720a5a505218f6446b1b589b` |
| Image ID | `sha256:2a2481da1e3bac5ce124c78af42d4b1eee99d5b9425aa6af49d95d2a4de34b15` |
| Container ID | `354f45cc6b84ec21d35f6d3b1b03d42ed745054b9edc876d668919a88c88b6c2` |
| System | Mac C, AppleHV, Linux ARM64, rootless Podman 6.0.2, podman-compose 1.6.0 |
| UTC 2026-12-23 | 21:27:12–21:28:23 |
| Compose SHA-256 | `7a95b4a3ee59291c49a7a14d4097e99bf439103238c881d40062d71f29c4a0c7` |
| Ereignisse / Events SHA-256 | `d32572203e043f4a85d3ad5ed232a8a3dec92a97f89df36217ae97b108a33c64` |
| Speicherproben / Storage samples SHA-256 | `d597267b4e3e14c2f2cc600c5fd148f921926e137b4ca6a9bcf4914fe4f5f114` |

### Ablauf und Grenzen

1. Das private LP7.4-Profil wurde ohne den Eintrag `ports` verwendet.
   Die effektive Konfiguration, das erzeugte Objekt vor dem Start und der
   laufende Dienst hatten keine Portzuordnung. Kein Pull oder Build.
   14 Bind-Mounts, sechs vorhandene Testvolumes, beschreibbare Root-Schicht
   und eigener Netzwerkbereich blieben erhalten. Der synthetische Zugang
   wurde per Podman-Datei übergeben und nach dem Lauf entfernt.
2. Der Hauptprozess lief als `adedev` (UID/GID 1655). Alle fünf
   Capability-Masken waren null, `NoNewPrivs=1`, Seccomp-Modus 2.
   Die Prüfsummen beider Web-Prüfskripte entsprachen dem Checkout.
   `test-opencode-local-web` bestätigte zweimal HTTP 200 mit gültigem
   Passwort, 401 ohne und mit falschem Passwort sowie den stillen Healthcheck.
3. Für TCP 5100–5199 zeigten `lsof` auf dem Mac und `ss` im Gast vor,
   während und nach dem Lauf keine Listener. Ein kurzlebiger Testclient
   im separaten Standardnetz `podman` erhielt `ECONNREFUSED` über den
   Hostnamen. Die Aussage gilt für genau diesen Pfad. Der direkte Zugriff
   im selben Netz aus LP7.4a bleibt zu berücksichtigen. Keine Aussage zu
   externen Geräten oder Weiterleitungen bei aktivem VS-Code-Attach.
4. Die erste Projektprüfung vor dem Stopp scheiterte mit Exit 2, da
   `podman-compose ps -q ade` keinen Dienstnamen akzeptiert. `ps -q`
   bestätigte die einzige erwartete ID. Der PowerShell-Wrapper prüfte
   Audit-Mount, Export und Aufbewahrung vor `down` (Exit 0, null alte
   Dateien gelöscht, `session_coverage=not-exported`). Kein Testcontainer
   und kein zusätzliches Netz verblieben. Die sechs Testvolumes blieben erhalten.
5. 281 Messungen ergaben mindestens 16,60 GiB frei, maximal 0,26 s
   Messabstand. Kein Alarm bei 10 GiB. Siehe [Bestandsvergleich](platform-parity.md).
   Kein Produkt-Diff und kein Daybreak-Scan. Der Prüfpunkt für eine
   spätere dauerhafte Änderung unter LP7.4a bleibt bestehen.

### Procedure and limits

1. The private LP7.4 profile omitted the `ports` entry. Effective
   configuration, the created object before startup and the running service
   had no published ports. No pull or build occurred. The profile kept
   14 bind mounts, six existing test volumes, a writable root filesystem
   and its own network. Podman received a synthetic login through a file
   that was removed after the run.
2. The main process ran as `adedev` (UID/GID 1655). All five capability
   masks were zero, with `NoNewPrivs=1` and seccomp mode 2. Both web check
   scripts matched the checkout by hash. Twice, `test-opencode-local-web`
   confirmed HTTP 200 with a valid password, 401 with a missing or wrong
   password and a silent health check.
3. For TCP 5100–5199, `lsof` on macOS and `ss` in the guest showed no
   listeners before, during or after the run. A temporary client on the
   separate default `podman` bridge received `ECONNREFUSED` via the host
   alias. This covers that path only. Direct access on the same bridge
   observed in LP7.4a still matters. External devices and forwarding during
   an active VS Code attachment were outside this test.
4. The first project check before shutdown exited 2 because
   `podman-compose ps -q ade` does not accept a service name. `ps -q`
   confirmed the single expected ID. The PowerShell wrapper verified the
   audit mount, export and retention before `down` (exit 0, zero old files
   removed, `session_coverage=not-exported`). No test container or extra
   network remained. All six test volumes were retained.
5. Across 281 samples the minimum free space was 16.60 GiB and the maximum
   interval was 0.26 s. No 10 GiB alarm. See the [inventory comparison](platform-parity.md).
   No product diff or Daybreak scan. The LP7.4a review point still applies
   to any future permanent change.

## 2026-12-23 · LP7.4a · Netzgrenze / Network boundary

**Zwischenreview.** Ein Testcontainer in einem zweiten Rootless-Bridge-Netz
erhielt die zufällige Kennung des Dienstes über den Podman-Hostnamen
`host.containers.internal`, obwohl der Mac nur an Loopback veröffentlichte.
Ohne Portveröffentlichung wurde dieselbe Verbindung abgelehnt. Zwei getrennte
Standardnetze allein isolieren einen veröffentlichten Dienst hier nicht.
Die direkte Verbindung zur Gastadresse lief in einen Timeout. Die Ursache des
erfolgreichen Zugriffs lässt sich daher nicht allein dem Listener im Gast
zuschreiben. T059 und G004-15 bleiben offen.

**Interim review.** A test container on a second rootless bridge received the
service's random marker via Podman's `host.containers.internal` name even
though the Mac published on loopback only. Without publication the same
connection was refused. Two separate default bridges alone do not isolate
a published service here. Direct access to the guest address timed out.
The successful path cannot be attributed solely to the guest listener.
T059 and G004-15 remain open.

| Prüfkontext / Test context | Ergebnis / Result |
|---|---|
| Git | `1aec1005568697fa720a5a505218f6446b1b589b` |
| Image ID | `sha256:2a2481da1e3bac5ce124c78af42d4b1eee99d5b9425aa6af49d95d2a4de34b15` |
| System | Mac C, AppleHV, ARM64, Podman 6.2.1 / 6.0.2, rootless, gvproxy |
| UTC | 2026-12-23 20:47:59–20:51:25 |
| Mac, Loopback | Kennung erhalten / Marker received |
| Mac, eigene Schnittstellenadresse über lo0 / Own interface address via lo0 | Abgelehnt / Refused |
| Gast, Loopback und eigene Adresse / Guest, loopback and own address | Kennung erhalten / Marker received |
| Gleiches Netz, direkt / Same bridge, direct | Mit und ohne Veröffentlichung erreichbar / Reachable with and without publication |
| Zweites Netz, direkt zum Dienst oder zur Gastadresse / Second bridge, direct to service or guest address | Zeitüberschreitung / Timeout |
| Zweites Netz, Hostname / Second bridge, host alias | Mit Veröffentlichung Kennung erhalten, ohne abgelehnt / Marker received with publication, refused without it |
| Internes Clientnetz, Hostname und Gastadresse / Internal client bridge, host alias and guest address | Keine Route / Network unreachable |
| Client ohne Netzwerk, Gastadresse / Client without networking, guest address | Keine Route / Network unreachable |
| Ergebnisse / Results SHA-256 | `1a691c7679b59fad917901a60fcb2535bde11cb5816630b1f33355c48780e670` |
| Messreihe / Storage samples SHA-256 | `cea0a05f7bdced97431143c3848333ad3618973c55008c2de671b9d09003958f` |

### Umfang und Entscheidung

1. Nur ein synthetischer TCP-Dienst auf Port 5199 wurde für den Vergleich
   mit und ohne `--publish=127.0.0.1:5199:5199/tcp` eingesetzt. Die
   kurzlebigen Testcontainer liefen ohne Pull, Projekt-Mounts, Volumes,
   Zugangsdaten oder Agentenstart als `adedev` mit schreibgeschütztem
   Root-Dateisystem, `--cap-drop=ALL` und `no-new-privileges`.
2. Zwei Vorläufe endeten vor der Verbindungsmessung mit Exit 1, weil
   `netstat` den Listener nicht bestätigte. Zwei Messläufe mit Veröffentlichung
   und eine Gegenprobe ohne Veröffentlichung endeten mit Exit 0. Die Zuordnung
   erfolgte über Container-ID, Podman, `lsof`, `ss` und die Kennung.
   Ein Timeout ist kein Nachweis dauerhafter Sperrung.
3. Die Messung belegt einen lokalen Zugriffsweg. Sie belegt weder einen
   Authentifizierungsfehler in OpenCode noch Zugriff aus LAN oder Internet.
   Der Client mit internem Netz hatte keine Route. Das schützt nicht vor
   weiteren Clients mit normalem Netz. Port 5199 ist wieder frei. Die
   Bestandsprüfsummen beider Speicher stimmen überein.
4. Vor LP7.6 entscheiden, ob die folgenden isolierten Tests ohne
   Portveröffentlichung auskommen. Benötigte Freigaben einzeln prüfen.
   Die Abweichung vom Standardprofil dokumentieren. Eine dauerhafte Änderung
   an FR-002 erfordert eine eigene Entscheidung.

### Scope and decision

1. Only a synthetic TCP service on port 5199 was compared with and without
   `--publish=127.0.0.1:5199:5199/tcp`. Disposable containers ran as
   `adedev` with a read-only root filesystem, `--cap-drop=ALL` and
   `no-new-privileges`. No pulls, project mounts, volumes, credentials or
   agent startup were involved.
2. Two initial runs exited 1 before connection testing because `netstat`
   did not confirm the listener. Two published runs and one unpublished
   control exited 0. Attribution used the container ID, Podman, `lsof`,
   `ss` and the marker. A timeout does not establish permanent blocking.
3. This demonstrates a local connection path. It does not show an OpenCode
   authentication failure or access from the LAN or internet. The internal
   client had no route. That does not protect against other clients with
   ordinary networking. Port 5199 is free again. Both inventories match.
4. Before LP7.6 decide whether isolated tests can run without published
   ports. Check any necessary exceptions individually and record deviations
   from the default profile. A permanent FR-002 change needs a separate decision.

### Daybreak · geplanter Prüfpunkt / Planned review

DE: Nach einem produktiven Fix an Compose, Portfreigaben oder Startskripten
und vor dessen Laufzeitabnahme den lokalen Sicherheits-Diff vom geprüften
Ausgangscommit zum festgeschriebenen Fix prüfen. Wenn keine belastbare
Ausgangsprüfung oder kein Diff-Modus verfügbar ist, einen Standardscan
einplanen. Den Zugriff über den Hostnamen zusätzlich praktisch nachprüfen.
Der aktuelle Dokumentationsstand löst keinen Scan aus.

EN: After a production change to Compose, port publishing or startup scripts
and before runtime acceptance, plan a local security diff from the reviewed
baseline to the committed fix. Use a standard scan if a verified baseline
or diff mode is unavailable. Also repeat the host-alias runtime test.
This documentation update does not trigger a scan.

## 2026-12-23 · LP7.4 · Standardprofil / Default profile

**Zwischenreview.** T059 und G004-15 bleiben offen. Der Mac veröffentlichte
alle Testports nur lokal. Der Linux-Gast nahm Verbindungen auch über seine
eigene Netzwerkadresse an. Eine Erreichbarkeit von anderen Geräten wurde
nicht geprüft. Vor einem weiteren Start die Netzgrenze getrennt bewerten.
Die [Vorprüfung](platform-parity.md) und das
[Sitzungsprotokoll](../../agent-session-log/2026-12-23-1843.md) ergänzen den Befund.

**Interim review.** T059 and G004-15 remain open. The Mac published all test
ports on loopback only. The Linux guest also accepted connections to its own
network address. Access from other devices was not tested. Review the network
boundary before the next start. See the [preflight](platform-parity.md) and
[session record](../../agent-session-log/2026-12-23-1843.md).

| Bindung / Binding | Wert / Value |
|---|---|
| UTC | 2026-12-23 18:39:31–18:43:12 |
| Git | `1aec1005568697fa720a5a505218f6446b1b589b` |
| Image ID | `sha256:2a2481da1e3bac5ce124c78af42d4b1eee99d5b9425aa6af49d95d2a4de34b15` |
| Container ID | `1cfbe62dab158a15f98525e87bc84bee933e5db634c7d45a4c72ec403d0f1f9d` |
| Runner | AppleHV, Linux ARM64, rootless Podman 6.0.2, podman-compose 1.6.0 |
| Profil / Profile | `all`, Default, `ReadonlyRootfs=false` |
| Compose SHA-256 | `00579c3670aec9b8762c0a46b0c7039eb3440f8a63d9e8b663fc1134c024a82a` |
| Speicherproben / Storage samples SHA-256 | `b5f2f06e4dc13983e09ab3bf2f88047f348a5b97b1033c4ff1654fdc13bab679` |

### Ablauf und Befunde

- Das private Standardprojekt verwendete die feste Image-ID. Die lokale
  Compose-Version setzt Werte aus `env_file` in Prozessargumente ein. Daher
  erhielt nur Podman die synthetische Datei über `--env-file`. Im privaten
  Compose-Derivat entfiel das Feld. `up --no-start --no-build --no-recreate
  --pull never ade` und anschließend `podman start` per geprüfter ID
  endeten mit Exit 0. Der Container war gesund.
- PID 1 und Prüfprozess liefen als `adedev` mit UID und GID 1655.
  `NoNewPrivs=1`, Seccomp-Modus 2 und SELinux-Typ `container_engine_t`
  waren aktiv. Alle fünf Capability-Masken waren null.
- Alle 20 Mounts entsprachen der Liste. Nach Rückkehr zu privaten Rechten
  (0700 für die synthetischen Ordner, 0400 für die Props-Datei) bestanden
  Anlegen, Lesen und Entfernen in 13 Bind-Mounts und sechs Testvolumes.
  Schreibendes Öffnen der schreibgeschützten Props-Datei und der
  Baseline-Lizenz scheiterte mit `EACCES`. Die Baseline blieb sauber.
- `test-opencode-local-web` endete mit Exit 0 einschließlich stillem
  Healthcheck. Der Mac bestätigte an Port 5199 HTTP 200 mit korrektem
  Passwort und jeweils 401 mit falschem oder fehlendem Passwort.
  Podman und macOS meldeten 100 TCP-Ports an `127.0.0.1` (5100–5199).
  Im Gast meldete `ss` für alle 100 Ports Wildcard-Listener von
  `rootlessport`. Ein TCP-Verbindungsversuch vom Gast an seine eigene
  Netzadresse auf Port 5199 gelang zweimal. Das strengere Ziel, auch im
  Gast nur Loopback zu verwenden, ist damit nicht erfüllt.
- Der PowerShell-Audit-Wrapper mit `-Engine podman-compose` prüfte den
  aktuellen Export und die 30-Tage-Aufbewahrung vor dem Stopp (Exit 0).
  Keine alten Dateien entfernt. `session_coverage=not-exported`.
  Container und Testnetz wurden entfernt, sechs Testvolumes blieben erhalten.
  Kein Testport blieb belegt. Der geschützte Bestand blieb unverändert.
  Read-only, Funktionsmatrix und Editorzugriff wurden hier nicht geprüft.

### Procedure and findings

- The private default project used the fixed image ID. This Compose version
  expands `env_file` values into process arguments. The private configuration
  omitted that field and passed the synthetic file to Podman via `--env-file`.
  Both `up --no-start --no-build --no-recreate --pull never ade` and
  `podman start` with the verified ID returned 0. The container was healthy.
- PID 1 and the test process ran as `adedev` with UID and GID 1655.
  `NoNewPrivs=1`, Seccomp mode 2 and SELinux type `container_engine_t`
  were active. All five capability masks were zero.
- All 20 mounts matched the approved list. With private permissions restored
  (0700 for synthetic directories and 0400 for the props file), create, read
  and remove operations passed on 13 bind mounts and six test volumes.
  Opening the read-only props file and the baseline license for writing
  returned `EACCES`. The baseline stayed clean.
- `test-opencode-local-web` returned 0, including a silent health check.
  On port 5199 the Mac confirmed HTTP 200 with the correct password and 401
  with each missing or incorrect password. Podman and macOS reported 100 TCP
  ports bound to `127.0.0.1` (5100–5199). In the guest, `ss` showed wildcard
  listeners from `rootlessport` on all 100 ports. Two guest TCP connections
  to its own network address on port 5199 succeeded. The stricter requirement
  of guest-side loopback only was not met.
- The PowerShell audit wrapper with `-Engine podman-compose` verified the
  current export and 30-day retention before shutdown (exit 0). It removed
  no old files. `session_coverage=not-exported`. The test container and
  network were removed, six volumes retained and all ports released. The
  protected inventory matched. Read-only, functional matrix and editor
  access were outside this run.

## Historischer Lauf / Historical run · 2026-10-31

**Stand:** 2026-10-31. T059 ist teilweise belegt und bleibt Open.
Host: macOS `arm64`, AppleHV, Rosetta aus, Podman 6.1.4. Alle
Containeraktionen nutzten ausdrücklich die Verbindung
`podman-machine-default` mit `Rootless=true` und `arm64`. Die rootful
Lernumgebung wurde nicht gestartet, ersetzt oder gemountet.

## Build und Eingaben

Der getrennte Kandidat wurde aus dem uncommitteten Feature-004-Arbeitsbaum
auf Git-Head `51757c98f6a872419be6b9ae4d33685fe0782b67` gebaut:

```sh
podman --connection podman-machine-default build --pull --platform linux/arm64 -t localhost/absdd-feature004-arm64:20261031-candidate .
```

Die Basis blieb `mcr.microsoft.com/dotnet/sdk:10.0@sha256:747cbade5bfd918a175ac32f8f1d931edec2c7d0d5397a3de72eaef1ac1f66d2`.
Der erste Build scheiterte bei `dotnet tool update` trotz korrekter
PowerShell-Nupkg-Prüfsumme mit `Invalid cross-device link` im rootless
Overlay. Die Korrektur installiert das geprüfte Paket separat nach
`/opt/powershell-pinned`, bindet `/usr/bin/pwsh` darauf und verifiziert
die Version. Der zweite Build endete mit Exit 0. Die Image-ID ist
`b0cdf23d43df34458040743a3f0abd09c26b8619f5a1c9b93f89f07ad30f830d`
(Linux ARM64; erstellt 2026-10-31 15:56:43 UTC). Das ist ein
Testkandidat, nicht das finale Image aus T063.

## Getrennte Compose-Läufe

Der Compose-Test verwendete das eigene Projekt
`absdd-feature004-arm64-20261031`, synthetische Projekt-, Audit- und
Agentenorte unter `/private/tmp/feature004-arm64-20261031-test`, eine
leere `opencode.env` und eigene benannte Volumes. Es gab keine echten
Projekt- oder Credential-Mounts. Der Default-Lauf mit `--no-build`
endete erfolgreich: `adedev` UID/GID 1655, `no-new-privileges`, alle
üblichen elf Linux-Capabilities entfernt, Port 5199 nur auf
`127.0.0.1`. Der vollständige vorhandene Toolchain-Smoke baute und
startete alle sechs Sprachbeispiele mit Exit 0; der JSON-Modus und
Dokumentations-Smoke endeten ebenfalls mit Exit 0. Der aktuelle
Audit-Export und sein Run-Record wurden vor `down` mit dem
Retention-Verifier geprüft (`sessionMetadataCount=0`). `down` erfolgte
ohne `-v`.

Das optionale `compose.read-only.yml` ergab zur Laufzeit
`ReadonlyRootfs=true`; ein Schreibversuch nach `/home/adedev` scheiterte
mit `EROFS`, während `/home/adedev/.cache` flüchtig beschreibbar war.
Podman 6.1.4 akzeptierte für tmpfs keine `uid/gid`-Option; deshalb
verwendet der Cache `mode=1777`. OpenCode benötigte zusätzlich ein
eigenes `opencode_state`-Volume für `/home/adedev/.local/state`; nach
dieser Korrektur liefen `opencode --version`, der JSON-Modus, der
Dokumentations-Smoke sowie der aktuelle Audit-Export und dessen
Run-Record-Verifikation erfolgreich. Der letzte geprüfte Read-only-
Audit-Run war `6ee2b81b-068a-416f-9eba-6e3bd583e475` mit sechs
Records und null Session-Metadaten. Auch dieser Container wurde ohne
Volumelöschung gestoppt.

Der erste vollständige Read-only-Toolchain-Smoke endete mit Exit 1:
.NET benötigte `/home/adedev/.dotnet` und später `.templateengine`;
PowerShell benötigte `/home/adedev/.local/share/powershell`. Ein
Zwischenversuch mit `DOTNET_CLI_HOME=/dotnet-build` traf auf einen
`NuGet-Migrations`-Mutex-Fehler. Eng begrenzte, eigene Volumes für diese
Pfade und `.nuget` wurden ergänzt. Der anschließende vollständige
Toolchain-Smoke endete mit Exit 0 und baute/startete die sechs
Sprachbeispiele. Swift meldete im Read-only-Profil zusätzlich, dass
`/home/adedev/.swiftpm/configuration` und `security` für seinen
Benutzercache nicht beschreibbar sind; der Build und Start gelangen.
Der letzte aktuelle Audit-Run `02657395-4041-4fa2-a6b3-4c292b844ebf`
war vor `down` verifiziert (sechs Records, null Session-Metadaten).

**Offene Grenze G004-15:** Ein tatsächlicher VS-Code-Dev-Containers-
Attach wurde nicht beobachtet; die installierte Extension allein belegt
ihn nicht. T059 bleibt daher teilweise offen. Die fünf zusätzlichen
Read-only-Zustandsvolumes müssen für reale Nutzung und Retention noch
bewertet werden.

Swift startete als direktes Binary und per `swift run` mit gleicher
`Hello, world!`-Ausgabe. Nur `swift run` meldete vier Zeilen auf stderr,
darunter `safeExec signal(32/33)`. Poppler `24.02.0-1ubuntu9.11` meldete
bei sonst erfolgreichem Dokumentations-Smoke `Syntax Error: Suspects
object is wrong type (boolean)`. Beide Warnungen bleiben
`UPD-SMOKE-WARN`; sie wurden weder gefiltert noch als PDF-A11Y-Beleg
interpretiert.

## English

On 31 October 2026, a separate rootless Linux ARM64 image built
successfully from the uncommitted Feature 004 tree at the Git head above.
The first build exposed an overlay cross-device failure during the in-place
PowerShell update; a separate verified installation fixed the build. The
candidate image ID is recorded above and is not the final T063 image.

An isolated Compose project used synthetic mounts, empty provider settings,
and its own volumes. The default profile passed all six language examples,
JSON and documentation smokes, UID/capability/loopback checks and current
audit-run verification. The optional read-only profile passed root-filesystem,
OpenCode, JSON, documentation and audit checks after adding a separate
OpenCode state volume. An initial full language smoke failed on .NET and
PowerShell home writes; dedicated state volumes for those paths,
`.templateengine` and `.nuget` allowed the next full smoke to pass. Swift
still warned about its unavailable user cache. A real VS Code attach was
not observed. T059 and G004-15 therefore remain partially open. Swift
`swift run` and Poppler emitted the
specific warnings recorded above; they were not filtered or treated as
accessibility evidence. Both test containers were stopped without deleting
volumes, and the learner environment was untouched.
