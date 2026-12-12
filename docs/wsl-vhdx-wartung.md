# WSL2-Datenträger kompaktieren / Compact WSL 2 virtual disks

- [Deutsch](#deutsch)
- [English](#english)

## Deutsch

Führe diese Wartung **auf dem Windows-Host** in PowerShell 7 aus, nicht in
Ubuntu, im Container oder auf macOS. Das Skript verkleinert die VHDX-Dateien
auf Windows. Die nutzbare Größe des Linux-Dateisystems bleibt gleich. Es
löscht keine Images, Container, Volumes oder Linux-Dateien und ersetzt keine
gezielte Bereinigung im Container-Engine-Speicher.

### Vorbereitung

- Plane eine Wartungsunterbrechung. Speichere deine Arbeit, beende laufende
  Builds und schließe WSL-Terminals sowie Programme, die WSL wieder öffnen.
  Das Skript erwartet, dass die ausgewählten Distributionen vor dem echten
  Lauf aktiv sind.
- Ermittle die Namen mit `wsl.exe --list --verbose` und für Podman mit
  `podman machine list`. Unterstützt sind registrierte WSL-2-Distributionen mit
  einer regulären dynamischen `ext4.vhdx` auf einem lokalen Laufwerk. Das
  Linux-Ziel muss systemd und `fstrim` bereitstellen. Die zusätzliche
  Podman-Maschine muss den WSL-Provider verwenden.
- Sichere wichtige Daten nach deinem Sicherungsverfahren. Das Skript erstellt
  **kein Backup**. `-AcknowledgeNoBackup` bestätigt, dass das Skript keine
  Kopie anlegt. Es sagt nicht, dass bereits eine Sicherung existiert.
- Starte PowerShell als normaler WSL-Benutzer, damit die richtige Registrierung
  verwendet wird. Bestätige die Windows-UAC-Abfrage für DiskPart direkt am Host.

### Vorschau und Ausführung

Aus dem Repository-Stamm. `Ubuntu-24.04` ist ein Beispielname. Die Vorschau
zeigt die ermittelten VHDX-Pfade und den Shutdown-Umfang. Sie startet und
stoppt keine Distribution und kompaktiert nichts.

```powershell
.\scripts\compress-wsl-vhdx.ps1 -DistributionName Ubuntu-24.04 `
    -IncludePodmanVhdx -AllWslShutdown -WhatIf
```

Nur Ubuntu kompaktieren; andere Distributionen nicht stoppen:

```powershell
.\scripts\compress-wsl-vhdx.ps1 -DistributionName Ubuntu-24.04 `
    -AcknowledgeNoBackup
```

Ubuntu und die Podman-VM kompaktieren:

```powershell
.\scripts\compress-wsl-vhdx.ps1 -DistributionName Ubuntu-24.04 `
    -IncludePodmanVhdx -AllWslShutdown -AcknowledgeNoBackup
```

`-PodmanMachineName` ersetzt bei Bedarf den Standardnamen
`podman-machine-default`. Beim vollständigen WSL-Shutdown werden aktive
Distributionen außerhalb der beiden benannten Ziele abgewiesen. Das Skript
stoppt die vorgesehenen Container und Distributionen geordnet und weitet
den Umfang bei einer gesperrten VHDX nicht automatisch aus. Prüfe bei einem
Abbruch, welche WSL-Anwendung den Datenträger offen hält.

Das Ergebnis enthält `BeforeBytes`, `AfterBytes` und `SavedBytes` pro VHDX.
Die Zahlen beziehen sich auf die Windows-Dateien vor dem Wiederanlauf. Die
TRIM-Meldung ist kein Maß für den frei gewordenen Windows-Speicher. Eine
erneute Kompaktierung kann auch null Byte einsparen. Das Skript prüft die
logische Größe und Referenzprüfsummen. Es startet die zuvor laufenden
Docker-, containerd- und PostgreSQL-Dienste ohne Änderung ihres automatischen
Startverhaltens. In den geprüften Podman- und Docker-Kontexten startet es nur
die zuvor erfassten Container wieder. `RecoveryVerified`
steht für diesen begrenzten Wiederanlauftest, nicht für einen Integritätstest
aller Daten oder Dienste.

### HCS-Anmeldefehler beim Wiederanlauf

`-RecoverVmcompute` ist standardmäßig aus und kann nur mit `-AllWslShutdown`
verwendet werden. Es greift nach erfolgreicher Kompaktierung ausschließlich
bei `Wsl/Service/CreateInstance/CreateVm/HCS/ERROR_LOGON_TYPE_NOT_GRANTED`
beziehungsweise `0x80070569` im selben HCS-Pfad. Eine zweite UAC-Abfrage kann
erscheinen. Nur wenn WSL gestoppt ist, `hcsdiag list` erfolgreich und leer
ist und keine `vmwp`-Prozesse laufen, wird `vmcompute` einmal neu gestartet.
Anmelderechte, Richtlinien und Starttypen werden nicht geändert.

Wenn nur der Wiederanlauf fehlgeschlagen ist, **nicht erneut kompaktieren**.
Der folgende Befehl für den Windows-Host versucht nur den WSL-Start mit der
beschriebenen Absicherung; er startet Podman und Container nicht mit:

```powershell
.\scripts\start-wsl-after-compaction.ps1 -DistributionName Ubuntu-24.04
```

Bei einer fehlgeschlagenen Sicherheitsprüfung keinen erzwungenen
Dienstneustart durchführen. Prüfe nach erfolgreichem WSL-Start mit
`wsl.exe --list --verbose`, `podman machine list` und `podman ps`, ob die zuvor
benötigten Komponenten wieder laufen. Starte die zuvor laufende Podman-VM und
ihre Container bei Bedarf gezielt.

## English

Run this maintenance task **on the Windows host** in PowerShell 7, not in
Ubuntu, a container, or on macOS. The script shrinks VHDX files on Windows
without changing the usable Linux filesystem capacity. It does not delete
images, containers, volumes, or Linux files, and does not replace targeted
container-engine storage cleanup.

### Preparation

- Schedule downtime. Save your work, finish any running builds, and close
  WSL terminals and applications that may restart WSL. The selected
  distributions must be running before a real run.
- Get the names from `wsl.exe --list --verbose` and, for Podman, from
  `podman machine list`. The script supports registered WSL 2 distributions
  with a regular dynamically expanding `ext4.vhdx` on a local disk. The Linux
  target needs systemd and `fstrim`. The additional Podman machine must use
  the WSL provider.
- Back up important data using your own backup process. The script creates
  **no backup**. `-AcknowledgeNoBackup` confirms that the script will not make
  a copy. It does not claim that a backup already exists.
- Start PowerShell as the normal WSL user to access the correct registration.
  Confirm the Windows UAC prompt for DiskPart on the host.

### Preview and run

Run from the repository root. `Ubuntu-24.04` is an example name. The preview
shows resolved VHDX paths and the shutdown scope. It does not start or stop
a distribution or compact a disk.

```powershell
.\scripts\compress-wsl-vhdx.ps1 -DistributionName Ubuntu-24.04 `
    -IncludePodmanVhdx -AllWslShutdown -WhatIf
```

Compact Ubuntu only, without stopping other distributions:

```powershell
.\scripts\compress-wsl-vhdx.ps1 -DistributionName Ubuntu-24.04 `
    -AcknowledgeNoBackup
```

Compact both Ubuntu and the Podman VM:

```powershell
.\scripts\compress-wsl-vhdx.ps1 -DistributionName Ubuntu-24.04 `
    -IncludePodmanVhdx -AllWslShutdown -AcknowledgeNoBackup
```

Use `-PodmanMachineName` to override the default `podman-machine-default`.
Full WSL shutdown refuses to proceed when distributions outside the two named
targets are active. The script stops the selected containers and distributions
gracefully and does not widen the scope automatically if a VHDX is locked.
If the run stops, check which WSL application has the disk open.

The result includes `BeforeBytes`, `AfterBytes` and `SavedBytes` for each
VHDX, based on the Windows file sizes before startup resumes. TRIM output is
not a measure of Windows disk space recovered. A repeat run may save zero
bytes. The script checks logical capacity and reference checksums. It restarts
previously running Docker, containerd, and PostgreSQL services without changing
whether they start at boot. In the checked Podman and Docker contexts, it
starts only previously recorded containers.
`RecoveryVerified` covers this limited startup test, not the integrity of all
data or services.

### HCS logon error during startup

`-RecoverVmcompute` is off by default and requires `-AllWslShutdown`. After
successful compaction it only handles
`Wsl/Service/CreateInstance/CreateVm/HCS/ERROR_LOGON_TYPE_NOT_GRANTED` or
`0x80070569` from the same HCS path. A second UAC prompt may appear. The script
restarts `vmcompute` once only when WSL is stopped, `hcsdiag list` succeeds and
returns no systems, and no `vmwp` process is running. It does not change logon
rights, policies, or startup types.

If only startup failed, **do not compact again**. The following Windows-host
command retries WSL startup with those safeguards; it does not also start
Podman or its containers:

```powershell
.\scripts\start-wsl-after-compaction.ps1 -DistributionName Ubuntu-24.04
```

Do not force a service restart if a safety check fails. After WSL starts, use
`wsl.exe --list --verbose`, `podman machine list`, and `podman ps` to check
the components you used before maintenance. Start the previously active
Podman VM and its containers explicitly if needed.

## Quellen / References

- [Microsoft: DiskPart `compact vdisk`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/compact-vdisk)
- [Microsoft: Basic commands for WSL](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)
