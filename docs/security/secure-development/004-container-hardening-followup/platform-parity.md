# Plattform- und Schreibgrenzen / Platform and write boundaries

## 26.12.2026 · T059–T061, T078

DE: [Mac C](platform-macos.md) belegt zwei angepasste Offline-Profile.
[Windows](platform-windows.md) und [WSL2](platform-wsl2.md) bleiben offen.
Beim Speicherstopp wurden 51 eigene Arbeitscontainer anhand von Name,
Zeitfenster und Image-ID abgeglichen und bereinigt. Nach dem Test stimmten
alle 132 Rootless-Image-IDs mit dem Build-Protokoll überein. Das Derivat
und seine temporären Schichten wurden entfernt. Danach null Rootless-Images
und null Testcontainer. Keine Löschung von Volumes. Keine globale Bereinigung.

Vorher, nach den Tests und nach der Bereinigung ergab der Vergleich der
beiden geschützten Container mit Status, Start-/Endzeiten und Neustarts,
der geschützten Image-IDs und beider Netzwerk- und Volumenlisten denselben
SHA-256-Wert. Beide Container blieben beendet. Die Images `624c3bfb4205`
und `432b0091feed`, 18 Rootful- und sechs Rootless-Volumes blieben erhalten.
Die VM hatte zum Schluss 30471561216 Bytes frei und wurde wie vor dem
Test gestoppt. Es wurden weder Volumeninhalte noch Sitzungsdaten gelesen.

EN: Mac C demonstrates two adjusted offline profiles. Windows and WSL2
remain open. After the storage stop, 51 build containers were matched by
name, creation window and image ID and removed. All 132 rootless image IDs
matched the build logs. The derivative and temporary layers were removed.
Zero rootless images and test containers remained. No volume deletion or
global prune. The inventory digest matched before, after testing and after
cleanup. It covers both protected container identities, states, start and
finish times, restart counts, protected image IDs and both network and volume
lists. Both containers stayed exited. Both images above and all 18 rootful
and six rootless volumes remain. The VM had 30471561216 bytes free and was
returned to its stopped state. No volume contents or session data were read.

`736cbf9398b5916168e828cc2168d6d13efbbb5b6ae1197403aef254301340d8`

## 2026-12-23 · T059–T061 · G004-15 bis / through G004-17

DE: [Q5](../../../../specs/004-container-hardening-followup/quickstart.md)
verlangt je Plattform und Profil eigene Nachweise für OpenCode Web.
Frühere Attach-Aufträge sind aufgehoben. Lokale CLI-Prüfungen bleiben
getrennt. Alle drei Plattformabnahmen sind offen.
EN: Q5 requires separate OpenCode Web evidence per platform and profile.
Earlier attach instructions are withdrawn. Local CLI checks remain distinct.
All three platform reviews remain open.

## T058 · Mac C · LP7.7 B · 2026-12-23

DE: [Attach mit Schutzstopp](platform-macos.md). Die laufende Überwachung
ergab 1.367 Messungen mit mindestens 16,06 GiB frei und maximal 0,269 s
Abstand. Kein Alarm bei 10 GiB. Der PowerShell-Wrapper prüfte Audit-Export
und Aufbewahrung vor dem Stopp (Exit 0, null alte Dateien entfernt).
Die Bestandsprüfsummen vor und nach dem Test entsprachen LP7.7 A. Beide
geschützten Container blieben gestoppt. Startzeiten, Neustartzähler,
Zuordnungen, 114 geschützte Image-IDs und 18 geschützte Volumes blieben
unverändert. Kein Vergleich von Volume-Inhalten. Sechs LP7-Volumes blieben
erhalten. Kein Testcontainer, zusätzliches Netz oder zusätzlicher
TCP-Listener blieb zurück. Keine Abnahme von T059 oder G004-15.

EN: [Attachment stopped for safety](platform-macos.md). Continuous monitoring
recorded 1,367 samples, at least 16.06 GiB free and a maximum interval of
0.269 s. No 10 GiB alarm. The PowerShell wrapper verified audit export and
retention before shutdown (exit 0, zero old files removed). Inventory hashes
before and after the test matched LP7.7 A. Both protected containers
remained stopped. Start times, restart counts, mappings, 114 protected
image IDs and 18 protected volumes were unchanged. Volume contents were
outside the comparison. Six LP7 volumes were kept. No test container,
extra network or extra TCP listener remained. T059 and G004-15 stay open.

## T058 · Mac C · LP7.6 · 2026-12-23

DE: [LP7.6](platform-macos.md) nutzte dasselbe portfreie Rootless-Profil
wie LP7.4b. Die Funktionsprüfungen liefen nur mit Loopback. Nach Rückkehr
ins eigene Testnetz bestätigten sich OpenCode-Anmeldung und Healthcheck,
UID/GID 1655, leere Capability-Masken, Seccomp-Modus 2 und
`NoNewPrivs=1`. Keine TCP-Listener auf 5100–5199 bei den Messungen auf
Mac und VM. 596 Speicherproben von der Erzeugung bis zum Bestandsabgleich
ergaben mindestens 16,53 GiB frei, maximal 0,273 s Messabstand, kein Alarm
bei 10 GiB. Der PowerShell-Audit-Wrapper verifizierte Export und Aufbewahrung
vor dem Stopp (Exit 0, null alte Dateien entfernt). Beide Bestände stimmten
überein, einschließlich Startzeiten, Neustartzählern, Mounts, Netzen und
Portzuordnungen der zwei geschützten Container, 114 geschützten Image-IDs
und 18 geschützten Volumes. Keine Inhaltsprüfung der Volumes. Die sechs
LP7-Volumes blieben erhalten. Kein Testcontainer oder zusätzliches Netz blieb.

EN: [LP7.6](platform-macos.md) used the same rootless profile without
published ports as LP7.4b. Functional tests ran with loopback only. After
reconnecting to the project network, OpenCode authentication and health,
UID/GID 1655, zero capability masks, seccomp mode 2 and `NoNewPrivs=1`
were confirmed. Measurements found no TCP listeners on 5100–5199 on the
Mac or in the VM. Across 596 samples from creation through inventory
comparison, at least 16.53 GiB stayed free, with a maximum interval of
0.273 s and no 10 GiB alarm. The PowerShell audit wrapper verified export
and retention before shutdown (exit 0, zero old files removed). Both
inventories matched, including start times, restart counts, mounts, networks
and port mappings for both protected containers, 114 protected image IDs
and 18 protected volumes. Volume contents were outside the comparison.
The six LP7 volumes were retained. No test container or extra network remained.

## T058 · Mac C · LP7.4b · 2026-12-23

DE: Vor [LP7.4b](platform-macos.md) war die AppleHV-VM aktiv. Der
Standardzugang blieb rootful. Das isolierte Projekt nutzte ausdrücklich
die Rootless-Verbindung, das vorhandene ARM64-Image und sechs ungenutzte
LP7-Volumes. Keine Rootless-Container, nur das Standardnetz und 16,84 GiB
frei in der VM. Die Prüfung verglich vor und nach dem Lauf die
Containerkennungen, Namen, Images, Zustände, Mount-Zuordnungen, Volume-
und Netzwerkmetadaten sowie alle Image-IDs. Beide Bestände stimmten
überein. Geschützt blieben zwei gestoppte Container, 114 Image-IDs und
18 Volumes. Volume-Inhalte wurden nicht gelesen.

EN: Before [LP7.4b](platform-macos.md), the AppleHV VM was running. The
default connection remained rootful. The isolated project explicitly used
the rootless connection, the existing ARM64 image and six idle LP7 volumes.
There were no rootless containers, only the default network and 16.84 GiB
free in the VM. The comparison covered container IDs, names, images,
states, mount mappings, volume and network metadata and all image IDs.
Both inventories matched before and after the run. Two stopped containers,
114 image IDs and 18 volumes remained protected. The inventory check did
not read volume contents.

## T058 · Mac C · 2026-12-23

DE: Vor [LP7.4](platform-macos.md) war die AppleHV-VM aktiv. Der
Standardendpunkt war rootful. Das Testprojekt verwendete ausdrücklich die
geprüfte Rootless-Verbindung auf ARM64. Dort waren keine Container,
Testnetze oder Volumes vorhanden. Das separate Image war bereits gebaut.
Die Ports 5100–5199 waren frei. Auf dem gemeinsamen XFS-Dateisystem waren
16,86 GiB frei. Zwei gestoppte Bestandscontainer, ihre Images, Zuordnungen,
Volumes und Netzwerke blieben geschützt. Der Vergleich vor und nach dem
Lauf stimmte überein. Die Loopback-Bindung auf macOS belegt keine
gleichwertige Begrenzung im Linux-Gast. Siehe den aktuellen Laufbericht.

EN: Before [LP7.4](platform-macos.md), the AppleHV VM was running. The
default endpoint was rootful. The test project explicitly selected the
verified ARM64 rootless connection. It had no containers, test networks or
volumes. The separate image was available. Ports 5100–5199 were free.
The shared XFS filesystem had 16.86 GiB available. Both stopped existing
containers, their images, mappings, volumes and networks stayed protected.
Pre-run and post-run inventories matched. Loopback on macOS does not prove
the same restriction in the Linux guest. See the current run report.

## Historische Konfiguration / Historical configuration

Stand: 2026-10-31. Quelle: `Dockerfile`, `compose.yml`,
`compose.home-baseline.yml`, `compose.read-only.yml`. Dies ist ein
Konfigurationsinventar; native Laufzeitbelege folgen getrennt.

## Default

Der Prozess läuft laut letztem `USER` im Dockerfile als `adedev`, nicht als
Root. Compose entfernt alle Linux-Capabilities, setzt `no-new-privileges`,
veröffentlicht 5100–5199 nur an `127.0.0.1` und nutzt den normalen
Compose-Netzwerkmodus. Das Image-Dateisystem bleibt im Default beschreibbar.
Dateirechte der Host-Bind-Mounts werden vom Host vorgegeben; ein Nicht-Root-
Container macht diese Mounts nicht automatisch schreibgeschützt.

Beschreibbare Projekt-Bind-Mounts sind `/workspace`, `/ade-dev-sandbox`,
`/rider-projects`, `/java-projects`, `/go-projects`, `/rust-projects`,
`/python-projects`, `/powershell-projects`, `/swift-projects` sowie die drei
Secure-*-Projektorte. `/audit` ist der Host-Auditbereich. Das
`dotnet/ContainerBuild.props`-Bind-Mount ist `ro`. Getrennte benannte Volumes
halten `dotnet_build` und die Zustände von OpenCode, Codex, Claude, Gemini
und Copilot. Das optionale Home-Baseline-Override bindet einen persönlichen
Checkout beschreibbar über `/opt/home-baseline`; ohne Override ist die
eingebettete Referenz schreibgeschützt. Temporäre Dateien liegen unter
`/tmp`; Agenten und Sprachwerkzeuge können zusätzliche Caches im Home
anlegen. Host-Dateirechte und konkrete UID-Zuordnung sind vor Nutzung
jeweils zu prüfen.

## Optionales Read-only-Profil

`compose.read-only.yml` setzt nur das Container-Root-Dateisystem auf
`read_only`. Drei tmpfs-Orte erlauben temporäre Dateien (`/tmp`),
Laufzeitdateien (`/run`) und einen nicht persistenten Benutzer-Cache
(`/home/adedev/.cache`). Fünf nur hier verwendete Volumes halten
OpenCode-, .NET- und PowerShell-Home-Zustand an eng begrenzten Pfaden
beschreibbar; Podmans `:U` ordnet ihren Inhalt der Container-UID zu.
Sie sind persistent und gehören zur optionalen Agenten-/Toolchain-Grenze.
Die Projekt-Bind-Mounts und übrigen benannten Volumes bleiben beschreibbar.
`USER`, Capability-Drops, `no-new-privileges` und
Loopback-Portbindung bleiben aus `compose.yml` erhalten. Andere
Home-Schreiborte einzelner Werkzeuge können mit diesem Profil scheitern;
der getrennte ARM64-Test belegt nur die unten genannten Smokes. Es ist eine ausdrückliche Wahl,
keine Änderung des Defaults und keine Behauptung über Host-Dateischutz.
Der native ARM64-Kandidat meldete für `adedev` UID/GID 1655. Podman 6.1.4
lehnte `uid=1655,gid=1655` als tmpfs-Mountoption ab. Der Cache nutzt daher
einen flüchtigen Sticky-Bit-Bereich wie `/tmp` (`mode=1777`); er ist kein
privater Credential-Speicher. Bei neuer Podman- oder Basisversion sind
Benutzerzuordnung und tmpfs-Semantik erneut zu prüfen.

Auf dem Host im Repository ausführen, mit Podman Compose Provider und
vorhandener `opencode.env`:

```sh
podman-compose -f compose.yml -f compose.read-only.yml config
```

Erwartet wird eine gültige Compose-Konfiguration mit `read_only: true`.
Bei einem Fehler zuerst die ausgegebene Pfad-/Compose-Meldung prüfen;
keine Volumes löschen und keinen laufenden Lerncontainer für diesen
Konfigurationstest ersetzen.

## T058: nativer macOS-ARM64-Vorlauf (31.10.2026)

**Autorität:** Der Repository Owner hat einen **separaten Test-Build** auf
macOS ARM64 erlaubt und anschließend einen **getrennten Test-Container mit
synthetischen Mounts/Volumes** freigegeben. Damals war ein beobachteter
VS-Code-Attach gefordert. Diese Vorgabe ist aufgehoben.
Windows und Ubuntu/WSL2 stehen nicht bereit. Die bestehende Lernumgebung
blieb unangetastet. Die Tabelle dokumentiert den Vorlauf; die späteren
Build- und Runtime-Ergebnisse stehen im T059/T062-Abgleich darunter.

| Vorbedingung | Beobachtung am 31.10.2026 | Konsequenz |
| --- | --- | --- |
| Host und Werkzeuge | `Darwin arm64`; `pwsh`, `podman` und `podman-compose` vorhanden; Host-Dateisystem ca. 45 GiB frei. | Native ARM64-Kandidatenplanung möglich; Platz vor dem tatsächlichen Build erneut messen. |
| Podman-Machine | `podman-machine-default` läuft mit AppleHV, 6 CPUs, 73-GiB-Disk und ca. 46 GiB frei im VM-Dateisystem `/var`; Rosetta aus. | Keine neue Machine starten oder bestehende umkonfigurieren. Größe/Platz bleiben eine aktuelle Beobachtung, keine Build-Garantie. |
| Dynamischer Endpunkt | `podman machine inspect` lieferte `.ConnectionInfo.PodmanSocket.Path`; Datei wurde als Socket verifiziert. Der konkrete Hostpfad und der dynamische SSH-Port werden nicht gespeichert. | Endpunkt für spätere Befehle jeweils neu ermitteln. Die Machine-Standardverbindung ist derzeit **rootful**; `podman --connection podman-machine-default info` bestätigte für die ausdrücklich gewählte Verbindung `Rootless=true`. Den Standardendpunkt nicht für einen als rootless behaupteten Test verwenden. |
| Geschützte Runtime | In der rootful Verbindung existiert der gestoppte Lerncontainer `absdd-image-sandbox_ade_1`. Bestehendes Lern-Image `localhost/absdd-image-sandbox_ade:latest`, Aktivierungs- und Recovery-Tag sowie sechs benannte Projektvolumes (`opencode_data`, `codex_data`, `dotnet_build`, `claude_data`, `gemini_data`, `copilot_data`) und zwei unbenannte Volumes wurden nur gelesen. Die rootless Verbindung hatte zum Abfragezeitpunkt keine Container, Images oder Volumes. | Keine vorhandenen Container, Tags oder Volumes ersetzen, löschen, starten oder mit Testdaten verbinden. Rootless Kandidat nur mit eigenem Namen und eigener Verbindung. |
| Getrennte Testnamen | Image-Tag `localhost/absdd-feature004-arm64:20261031-candidate`; Compose-Projekt `absdd-feature004-arm64-20261031`; synthetische Testpfade unter `/private/tmp/feature004-arm64-20261031-test`. | Nur die rootless Verbindung und synthetische Projekt-/Agentendaten wurden verwendet. Kein echter Credential- oder Lern-Volume-Mount. |

**T059/T062-Abgleich:** Der separate rootless ARM64-Kandidat wurde mit
`--pull` gebaut. Default und optionales Read-only liefen mit synthetischen
Mounts; beide vollständigen Toolchain-Smokes, JSON- und Dokumentationsmodi
endeten nach der engen Read-only-Korrektur mit Exit 0. Aktuelle Audit-Runs
wurden vor dem jeweiligen `down` verifiziert; Volumes blieben erhalten.
Image-ID, Eingaben, erste Fehler und Korrekturen stehen in
`platform-macos.md`. Ein tatsächlicher VS-Code-Attach fehlt; T059/G004-15
bleiben teilweise Open. Das Read-only-Profil hat fünf zusätzliche
persistente Zustandsvolumes und Swift-Cache-Warnungen. T060/T061 bleiben
mangels Windows-/WSL2-Runner als `UPD-AMD64` Open/Blocked.

**UPD-SMOKE-WARN:** Swift 6.4.1 startete direkt als Binary und über
`swift run` mit gleicher Ausgabe. Nur der Runner meldete `safeExec`
`signal(32/33)`; im Read-only-Lauf warnte Swift zudem über seine nicht
beschreibbaren `.swiftpm`-Caches. Poppler `24.02.0-1ubuntu9.11` meldete
`Suspects object is wrong type (boolean)` bei sonst erfolgreichem
PDF-Funktionstest. Keine Warnung wurde gefiltert. Owner: Platform Review;
Trigger: Podman-/Swift-/Poppler-Update oder Plattformnachtest. Daraus
folgt keine Aussage zur PDF-Barrierefreiheit.

## English

The final Dockerfile user is `adedev`. Compose drops all Linux capabilities,
sets `no-new-privileges`, and publishes ports 5100–5199 on loopback only.
The default image filesystem, project bind mounts, audit mount, and separate
agent/build volumes are writable. The host controls bind-mount permissions.
The optional Home Baseline override mounts a writable personal checkout;
the embedded reference is read-only without it.

The optional `compose.read-only.yml` makes the container root filesystem
read-only and supplies temporary `/tmp`, `/run`, and user cache paths. Five
separate named volumes keep required OpenCode, .NET and PowerShell home
state writable; Podman's `:U` maps ownership to the container user. Project
mounts and other named volumes remain writable. The separate ARM64 tests
passed the named smokes after narrow profile corrections, but other tools
may need different home paths. Run the configuration
command above on the host with a Compose provider and `opencode.env` present.
It should show `read_only: true`. If it fails, inspect the reported path or
Compose error. Do not remove volumes or replace the live learner container.
The tested ARM64 image reports UID/GID 1655 for `adedev`. Podman 6.1.4
rejected `uid/gid` as tmpfs options, so the transient cache uses a sticky
`mode=1777` area like `/tmp`; it is no private credential store. Recheck user
and tmpfs behavior after a Podman or base-image change.

**T058–T062, 31 October 2026:** The Owner authorised a separate macOS
ARM64 test build and, in a later reply, a separate test container with
synthetic mounts and volumes. Both isolated Compose profiles passed the
full language, JSON, documentation and current-audit checks after the
profile correction. A real VS Code attach was not observed.
The AppleHV Podman machine is running with Rosetta off;
approximately 45 GiB was free on the host and 46 GiB in its VM `/var` at the
check. Its dynamically reported socket is a real socket, but the default
machine connection is rootful. The explicitly selected
`podman-machine-default` connection reports `Rootless=true` and had no
containers, images or volumes. The rootful connection holds the stopped
learner container, existing image tags and six named plus two anonymous
volumes, all protected from candidate work. The candidate tag and temporary
test names above were used only in the rootless connection. Swift 6.4.1
and Poppler 24.02.0-1ubuntu9.11 produced the warnings documented above;
none was suppressed or interpreted as PDF accessibility proof. Windows
and Ubuntu/WSL2 native evidence remain `UPD-AMD64` Open/Blocked.
