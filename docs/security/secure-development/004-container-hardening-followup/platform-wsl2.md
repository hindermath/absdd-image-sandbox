# Ubuntu/WSL2 / Ubuntu on WSL2

## 26.12.2026 · T061 · Open

DE: Mac C bietet keine Ubuntu-WSL2-Umgebung. [Q5](../../../../specs/004-container-hardening-followup/quickstart.md)
erfordert einen eigenen Linux-Checkout, lokale Rootless-Laufzeit als Nutzer
ohne Root-Rechte, Bash und PowerShell 7 auf AMD64. Keine Ausführung oder Image-ID.
EN: Mac C has no Ubuntu WSL2 environment. Q5 needs a Linux checkout and its
own non-root runtime, Bash and PowerShell 7 on AMD64. No run or image ID.

**Stand 2026-10-31: UPD-AMD64 Open/Blocked.** Eine getrennte Ubuntu/WSL2-
Umgebung mit Checkout im Linux-Dateisystem, Bash und PowerShell 7, UID
ungleich 0, eigenem rootless Podman, nativem `linux/amd64`-Build
und eigener Laufzeit steht hier nicht bereit.
Es gibt daher keinen ausführbaren WSL2-Befehl, Exitcode, Testzeitpunkt,
Image-Digest oder Runtimebeobachtung für den Kandidaten. Der Windows-Podman-
Pfad darf nicht als WSL2-Nachweis kopiert werden.

Owner: Ubuntu/WSL2 Platform Review. Nächste Aktion: nach finalem Code-/
Katalogstand denselben eingefrorenen Git-Head samt Patch-/Imagebindung
in einer eigenen rootless WSL2-Umgebung testen und Befehle, Exits, Zeit,
UID, Architektur, Image-ID, Eingabehashes, getrennte OpenCode-Web-Prüfung nach Q5 und Grenzen hier
eintragen. Frist: vor Ubuntu/WSL2-/AMD64-Unterstützungsclaim. Trigger:
Runner verfügbar, neuer Head, Image- oder Compose-Änderung.

## English

**Open/Blocked on 2026-10-31.** No separate Ubuntu/WSL2 rootless Podman
environment is available. No native `linux/amd64` build, runtime or non-root
UID check was run. The
Ubuntu/WSL2 Platform Review must test the same frozen revision independently
and observe OpenCode Web separately under Q5. Record the commands, exits, time, UID, image identity, input hashes and
limits before an Ubuntu/WSL2 or AMD64 support claim. A Windows Podman result
cannot be reused as WSL2 evidence.
