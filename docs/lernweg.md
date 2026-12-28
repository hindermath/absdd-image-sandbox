# Podman-Sandbox – Host und Container

[English](lernweg.en.md) · [Projektübersicht](../README.md)

Der Host ist dein Rechner. Der Container ist eine getrennte Arbeitsumgebung auf diesem Rechner. Prüfe, welche Umgebung deinen Befehl ausführt. Verwende den laufenden Standarddienst `ade` aus diesem Projekt.

## Wo fange ich an?

Öffne deine lokale Kopie von `absdd-image-sandbox`. Gib `git rev-parse --show-toplevel` ein.
Öffne den angezeigten Ordner im Terminal. Er enthält `compose.yml`.

Du brauchst Podman mit Compose. Falls die Umgebung noch fehlt, beginne mit dem [Baupfad für Lernende](../README.md#baupfad-für-lernende--build-path-for-learners). Bleibe auf dem Host.

## Ausprobieren

PowerShell 7 und Bash verwenden hier denselben Befehlssatz.

```powershell
podman compose ps
podman compose exec ade id -un
podman compose exec ade pwd
```

## Ergebnis prüfen

Die Liste zeigt den laufenden Dienst `ade`. Die letzten zwei Befehle laufen darin. Erwartet werden `adedev` und `/rider-projects`. Dein Terminal bleibt auf dem Host.

Fehlt der Dienst, prüfe den Ordner mit `compose.yml` und die [Installationsanleitung](fuer-lernende/installation.md). Bei einem anderen Profil kläre die erwarteten Pfade mit der Lehrkraft. Lösche keine Daten.

## Beobachtung erklären

Öffne mit `podman compose exec ade bash` eine Sitzung. Prüfe `pwd` und kehre mit `exit` zurück. Prüfe den Host-Ordner erneut. Der laufende Dienst und die Netzwerkverbindung sind zwei getrennte Fragen. Die Übung belegt keinen Internetzugang.

[Quelle der Übung lesen](../compose.yml) · [Erster Tag im Container](../docs/fuer-lernende/erste-schritte.md)
