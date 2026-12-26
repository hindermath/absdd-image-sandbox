# Sicherer Zugang zur Sandbox / Accessing the sandbox safely

**26.12.2026 · Mac C** — Ein Offline-Test prüft die Werkzeuge ohne Netzwerk.
Er erlaubt dir noch keinen Webzugang. Wenn du die Sandbox nicht erreichst,
frage die Lernbegleitung und lasse die Einstellungen unverändert.
[Prüfstand und Hilfen](../security/secure-development/004-container-hardening-followup/documentation-review.md)

**26 December 2026 · Mac C** — An offline test checks tools without network
access. Web access still needs approval. If you cannot reach the sandbox,
ask your instructor and leave the settings unchanged.
[Test status and help](../security/secure-development/004-container-hardening-followup/documentation-review.md)

## Deutsch

Für Feature 004 ist OpenCode Web die einzige vorgesehene grafische Oberfläche.
Der bisherige Link zu dieser Seite bleibt erhalten. Die frühere Anleitung
zum Verbinden von VS Code gilt seit dem 23. Dezember 2026 nicht mehr.

1. Prüfe mit der Lernbegleitung, ob der lokale Webzugang für deine Umgebung
   freigegeben ist. Nur bei bestätigter lokaler Bindung und eingerichteter
   Anmeldung öffnest du OpenCode Web im Browser auf demselben Rechner.
2. Nutze nur die vorgesehene Sandbox-Anmeldung. Gib keine persönlichen
   Host-Anmeldungen, Schlüssel oder Sitzungsdaten an den Container weiter.
   Bei fehlender Anmeldepflicht oder unerwartetem Zugriff halte an und
   informiere die Lernbegleitung. Teile dabei keine Zugangsdaten.
3. Das LP7-Prüfprofil ohne veröffentlichte Ports ist im Browser nicht
   erreichbar. Die Web-Abnahme steht aus. Öffne keinen Port selbst.
   Für Betrieb und Wartung bleibt die lokale Podman-Kommandozeile verfügbar.

Ein verbundener Editor kann Dienste des Host-Rechners an den Container
weiterreichen. Das geschah beim Test auch bei leerer Portanzeige.
Verbinde deshalb weder VS Code Dev Containers noch Remote SSH oder Remote
WSL mit der Sandbox. Melde dich nicht per SSH am Container an. Lokales Lesen
und Prüfen im Editor ohne Verbindung zur Sandbox bleibt möglich.

[Erste Schritte](erste-schritte.md) · [Sandbox-Profil](sandbox-profil.md) ·
[Zugangsentscheidung](../architecture/004-container-hardening-followup/context-and-decisions.md)

## English

OpenCode Web is the only planned graphical interface for Feature 004.
The existing link to this page remains valid. The previous VS Code
connection instructions were retired on 23 December 2026.

1. Ask your instructor whether local web access is approved for your
   environment. Open OpenCode Web in a browser on the same computer only
   after local binding and authentication are confirmed.
2. Use only the designated sandbox login. Never forward personal host
   credentials, keys or session data. If authentication is missing or
   access is unexpected, stop and tell your instructor. Do not share secrets.
3. The LP7 test profile without published ports is unreachable from the
   browser. Web acceptance is pending. Do not open a port yourself.
   The local Podman command line remains available for operations and maintenance.

A connected editor can forward host services to the container. This happened
in testing even with an empty Ports view. Do not use VS Code Dev Containers,
Remote SSH or Remote WSL to connect to the sandbox. Do not log in to the
container over SSH. You can still read and review files locally in an editor
without connecting it to the sandbox.

[First steps](erste-schritte.md) · [Sandbox profile](sandbox-profil.md) ·
[Access decision](../architecture/004-container-hardening-followup/context-and-decisions.md)
