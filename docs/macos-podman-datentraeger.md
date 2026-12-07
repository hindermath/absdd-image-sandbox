# Podman-Datenträger auf macOS kompaktieren / Compact a Podman disk on macOS

[Deutsch](#deutsch) · [English](#english)

## Deutsch

Diese manuelle Wartung kann ungenutzte Blöcke des virtuellen Podman-Datenträgers
an macOS zurückgeben. Die virtuelle Kapazität bleibt gleich. Der Ablauf gilt
für Apple Silicon, den Podman-Provider `applehv` und ein RAW-Abbild auf APFS.
Für Windows gibt es die [WSL2-Anleitung](wsl-vhdx-wartung.md#deutsch).

Die Unterbrechung betrifft die gesamte Podman-VM. Teilen sich ABSDD und ADE-DEV
eine VM, genügt ein Durchlauf. Plane die Unterbrechung ein und halte ein
separates Sicherungsmedium bereit. Lösche für diesen Ablauf keine Containerdaten,
Images, Volumes oder Build-Caches.

### 1. Ziel und Ausgangszustand erfassen

Führe die Host-Befehle im macOS-Terminal mit Bash oder Zsh aus. Wähle den Namen
und die Verbindungen aus der Ausgabe. Im Beispiel heißt die VM
`podman-machine-default`.

```bash
machine=podman-machine-default
podman machine list
podman machine inspect --format '{{.Name}} {{.State}} {{.ConfigDir.Path}}' "$machine"
podman system connection list
```

Bestätige `applehv` und ermittle den RAW-Pfad aus dem Feld `ImagePath.Path`
in der Konfigurationsdatei der gewählten VM. `ConfigDir.Path` zeigt den Ordner.
Die Datei heißt dort `<VM-Name>.json`. Weise den ausgelesenen absoluten Pfad der
Shell-Variablen `raw` zu. Brich ab, wenn der Pfad nicht eindeutig ist oder auf
einen Link, ein anderes Format oder einen anderen Datenträger zeigt.

Erfasse in beiden zur VM gehörenden Verbindungen (normaler Benutzer und Root)
mit `podman --connection <Name> ps -a`, `podman --connection <Name> images`
und `podman --connection <Name> volume ls` die vorhandenen Ressourcen und welche
Container laufen. Ersetze `<Name>` durch den angezeigten Verbindungsnamen.
Notiere für laufende Sandboxen außerdem Compose-Dateien, Projektname und
veröffentlichten Webport. Verschiebe die Wartung bei weiteren aktiven Workloads.

Prüfe in beiden Verbindungen mit `podman --connection <Name> info` die
Speicherpfade `graphRoot` und `volumePath`. Ermittle im Linux-Gast per SSH mit
`sudo findmnt -T <Speicherpfad>` den Mount und mit `lsblk -D` die Discard-Fähigkeit
seines Blockgeräts. Fahre mit diesem Ablauf nur fort, wenn beide Podman-Speicher
auf dem erwarteten lokalen Mount `/var` liegen und das Gerät Discard meldet
(`DISC-MAX` größer als null). Die Befehle im nächsten Abschnitt verwenden `/var`.

### 2. Audit-Stopp, Sicherung und Messung

Führe im jeweiligen Repository die dokumentierte Audit-Abschaltung für jede
laufende Sandbox aus. Der folgende Befehl läuft auf dem Host im Projektordner
mit derselben Podman-Verbindung und denselben Compose-Dateien wie beim Start.

```bash
bash scripts/compose-down-with-audit.sh --podman
```

Brich bei einem fehlgeschlagenen Audit-Export ab. Prüfe danach, dass beide
Podman-Verbindungen keine laufenden Container mehr melden. Erst dann stoppe
die VM und notiere die Ausgangswerte.

```bash
podman machine stop "$machine" &&
  test "$(podman machine inspect --format '{{.State}}' "$machine")" = stopped &&
  stat -f 'logical_bytes=%z allocated_512_byte_blocks=%b' "$raw" &&
  df -k "$raw"
```

Die VM muss `stopped` melden. Die Messbefehle zeigen die logische Größe,
die belegten 512-Byte-Blöcke und den freien Speicher des Host-Dateisystems. Sichere erst bei gestoppter VM das
RAW-Abbild als unabhängige Kopie auf ein separates Medium. Sichere dort auch
die zugehörige VM-Konfiguration und den EFI-Variablenspeicher aus der
Konfiguration. Plane Platz für die volle logische RAW-Größe ein und prüfe die
Kopie etwa mit `cmp` gegen das Original. Wenn die Kopie nicht verifiziert
werden kann, beginne nicht mit TRIM.

### 3. Freie Blöcke melden und Ergebnis prüfen

Starte vom macOS-Host nur die VM mit `podman machine start "$machine"`.
Prüfe in beiden Verbindungen erneut, dass keine Workloads laufen und der
Speicher weiterhin auf dem bestätigten Mount liegt. Die `fstrim`-Befehle
laufen im Linux-Gast. Der zweite startet nur, wenn die Vorschau erfolgreich
war. Bei einem Fehler prüfe Mount, Verbindung und Discard-Unterstützung.

```bash
podman machine ssh "$machine" 'sudo fstrim --dry-run -v /var' &&
  podman machine ssh "$machine" 'sudo fstrim -v /var && sync'
```

Stoppe die VM für eine vergleichbare Messung erneut.

```bash
podman machine stop "$machine" &&
  test "$(podman machine inspect --format '{{.State}}' "$machine")" = stopped &&
  stat -f 'logical_bytes=%z allocated_512_byte_blocks=%b' "$raw" &&
  df -k "$raw"
```

Die logische Größe muss gleich bleiben. Multipliziere die Differenz der
belegten Blöcke mit 512, um die Einsparung in Bytes zu berechnen. `df` zeigt
den freien Host-Speicher, den auch andere Prozesse und APFS-Snapshots
beeinflussen können. Die TRIM-Ausgabe allein belegt keine Einsparung.
**Null eingesparte Bytes sind ein gültiges Ergebnis.** Wiederhole TRIM in
diesem Fall nicht und fülle freien Platz im Gast nicht mit Nullen.

### 4. Wiederanlauf und optionaler Offline-Versuch

Starte die VM mit `podman machine start "$machine"`. Vergleiche beide
Podman-Verbindungen und ihre Images, Volumes und übrigen Container mit dem
Ausgangszustand. Die Audit-Abschaltung entfernt die Compose-Container der
zuvor laufenden Sandboxen. Starte nur diese Sandboxen aus ihren Projektordnern
mit den zuvor erfassten Compose-Dateien und dem normalen `podman compose up -d`.
Prüfe den Gesundheitszustand und rufe OpenCode Web am erfassten lokalen Port
auf, standardmäßig `http://127.0.0.1:5199/`. Erwartet werden `healthy` und
HTTP 200. Wenn eine Prüfung fehlschlägt, dokumentiere den Befund und bewahre
die Sicherung für die Wiederherstellung auf.

Bei null Einsparung endet der Standardablauf. In einer separat freigegebenen
Wartung kannst du bei gestoppter VM und geschlossenem RAW-Abbild mit
`qemu-img convert -f raw -O raw -S 4k` eine zweite, platzsparende RAW-Datei
auf einem Pfad erzeugen, der noch nicht existiert. Prüfe die logische Größe,
die belegten Blöcke und mit `qemu-img compare -f raw -F raw` den Inhalt. Ein
Austausch erfordert eine eigene Freigabe und kommt nur bei identischem Inhalt,
gleicher Kapazität und weniger belegten Blöcken infrage. Bewahre das Original
bis zum bestätigten Wiederanlauf auf. [QEMU – Abbildkonvertierung und -vergleich](https://www.qemu.org/docs/master/tools/qemu-img.html)

### Testnachweis vom 7. Dezember 2026

Der Test lief auf einer separaten Apple-Silicon-VM mit Podman 6.2.1, `applehv`,
RAW auf APFS und XFS auf `/var`. Im Testvolume wurde eine temporäre 1-GiB-Datei
angelegt und wieder gelöscht. Eine zweite Datei blieb zur Prüfung erhalten.

| Messgröße | Vor TRIM | Nach TRIM |
| --- | ---: | ---: |
| Virtuelle Größe in Bytes | 21.474.836.480 | 21.474.836.480 |
| Belegte 512-Byte-Blöcke | 18.402.464 | 4.103.256 |
| Freier Platz auf dem Host in KiB | 444.357.900 | 451.506.612 |

Die RAW-Datei belegte **7.321.194.496 Bytes (rund 6,82 GiB) weniger**.
Das Testvolume war nach dem Neustart vorhanden und der SHA-256-Wert seiner
Prüfdatei identisch. Der Datenträger der produktiven Podman-VM wurde bei
diesem Test nicht getrimmt.

## English

This manual procedure can return unused blocks from a Podman virtual disk to
macOS. The virtual capacity stays the same. It covers Apple Silicon, Podman's
`applehv` provider, and a RAW image on APFS. For Windows, see the
[WSL 2 instructions](wsl-vhdx-wartung.md#english).

The downtime affects the entire Podman VM. If ABSDD and ADE-DEV share one
VM, run the procedure once. Schedule downtime and have separate backup media
ready. The procedure requires no deletion of container data, images, volumes,
or build caches.

### 1. Identify the target and record its current state

Run host commands in Bash or Zsh in macOS Terminal. Select the machine and
connections from the output. The example uses `podman-machine-default`.

```bash
machine=podman-machine-default
podman machine list
podman machine inspect --format '{{.Name}} {{.State}} {{.ConfigDir.Path}}' "$machine"
podman system connection list
```

Confirm `applehv` and read the chosen VM's RAW path from `ImagePath.Path` in
its configuration file. `ConfigDir.Path` shows the directory, which contains
`<VM-name>.json`. Assign the absolute path to the shell variable `raw`. Stop
if the path is ambiguous or identifies a link, a different format, or a
different disk.

For both connections to the VM (regular user and root), use
`podman --connection <name> ps -a`, `podman --connection <name> images`, and
`podman --connection <name> volume ls` to record the resources and running
containers. Replace `<name>` with the connection name displayed earlier.
For running sandboxes, also record the Compose files, project name, and
published web port. Postpone maintenance if any other workloads are active.

Use `podman --connection <name> info` to find `graphRoot` and `volumePath` for
both connections. In the Linux guest over SSH, use `sudo findmnt -T <storage-path>`
to find the mount and `lsblk -D` to check discard support on its block device.
Proceed only when both Podman stores are on the expected local mount `/var`
and the device reports discard support (`DISC-MAX` greater than zero). The
commands below use `/var`.

### 2. Export audit metadata, shut down, and back up

For each running sandbox, use the audited shutdown from its repository. Run
the host command from the project directory with the same Podman connection
and Compose files used at startup.

```bash
bash scripts/compose-down-with-audit.sh --podman
```

Stop if the audit export fails. Verify that neither Podman connection shows
running containers before stopping the VM and recording the baseline.

```bash
podman machine stop "$machine" &&
  test "$(podman machine inspect --format '{{.State}}' "$machine")" = stopped &&
  stat -f 'logical_bytes=%z allocated_512_byte_blocks=%b' "$raw" &&
  df -k "$raw"
```

The VM must report `stopped`. The measurements show the logical size, the
number of allocated 512-byte blocks, and the free space on the host filesystem. Once the VM is stopped, copy the
RAW image to separate backup media. Also save the VM configuration and the
EFI variable store it references. Allow for the full logical RAW size and
verify the copy against the original, for example with `cmp`. If you cannot
verify the backup, stop before running TRIM.

### 3. Discard unused blocks and measure the result

From the macOS host, start the VM alone with `podman machine start "$machine"`.
Check both connections again for running workloads and confirm the storage
mount. The `fstrim` commands run inside the Linux guest. The second runs only
if the preview succeeds. If a command fails, check the mount, connection,
and discard support.

```bash
podman machine ssh "$machine" 'sudo fstrim --dry-run -v /var' &&
  podman machine ssh "$machine" 'sudo fstrim -v /var && sync'
```

Stop the VM again for a comparable measurement.

```bash
podman machine stop "$machine" &&
  test "$(podman machine inspect --format '{{.State}}' "$machine")" = stopped &&
  stat -f 'logical_bytes=%z allocated_512_byte_blocks=%b' "$raw" &&
  df -k "$raw"
```

The logical size must stay the same. Multiply the difference in allocated
blocks by 512 to calculate bytes reclaimed. `df` shows available host space,
which can also change because of other processes and APFS snapshots. TRIM
output alone does not establish a saving. **Zero bytes reclaimed is a valid
result.** In that case, keep the measurement and skip further TRIM runs or
zero-filling free guest space.

### 4. Verify startup and consider an offline trial separately

Start the VM with `podman machine start "$machine"`. Compare both Podman
connections and their images, volumes, and other containers with the baseline.
The audited shutdown removes Compose containers for sandboxes that were
running. Restart only those sandboxes from their project directories with
the original Compose files and the usual `podman compose up -d`. Check
container health and open OpenCode Web on the recorded local port, by default
`http://127.0.0.1:5199/`. Expect `healthy` and HTTP 200. If a check fails,
record the finding and keep the backup available for recovery.

If no space was reclaimed, the standard procedure ends. With separate
approval, you can try `qemu-img convert -f raw -O raw -S 4k` while the VM is
off and the RAW image is closed, writing a separate sparse RAW image to a
path that does not exist. Check logical size, allocated blocks, and content
with `qemu-img compare -f raw -F raw`. Swapping the images requires separate
approval, identical content and capacity, and fewer allocated blocks. Keep
the original until startup has been verified. [QEMU – image conversion and comparison](https://www.qemu.org/docs/master/tools/qemu-img.html)

### Test evidence from 7 December 2026

The test used a separate Apple Silicon VM with Podman 6.2.1, `applehv`,
RAW on APFS, and XFS on `/var`. A temporary 1 GiB file was created and deleted
in the test volume. A second file was kept for verification.

| Measurement | Before TRIM | After TRIM |
| --- | ---: | ---: |
| Virtual size in bytes | 21,474,836,480 | 21,474,836,480 |
| Allocated 512-byte blocks | 18,402,464 | 4,103,256 |
| Host free space in KiB | 444,357,900 | 451,506,612 |

The RAW file occupied **7,321,194,496 fewer bytes (about 6.82 GiB)**.
After restarting the VM, the test volume was present and the SHA-256 checksum
of its verification file matched. The production Podman disk was left out of
this TRIM test.
