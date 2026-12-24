# Zugriffsgrenzen / Zero Trust applicability

T009 · 2026-12-23 · Git `6e25a85` · FR-002/005/006 · CL-01-06 · Applicable

## Deutsch

Zero Trust nach NIST SP 800-207 verlangt, jeden Zugriff auf eine Ressource
zu begründen. Ein lokaler Rechner oder ein bekanntes Netzwerk allein gewährt
keine Berechtigung. Der Quellabgleich folgt den sechs Grenzen des
[Bedrohungsmodells](threat-model.md). Die Laufzeitprüfung bleibt offen.

1. **Host, virtuelle Maschine und Container (TB1).** Der Betreiber wählt die
   Projektpfade. [Compose](../../../../compose.yml) bindet auch das Repository
   schreibbar ein. Vor jedem Test nur eigene Pfade und Volumes zulassen.
   `adedev`, entzogene Linux-Sonderrechte und `no-new-privileges` begrenzen den
   Prozess. Das [schreibgeschützte Profil](../../../../compose.read-only.yml)
   lässt Mounts und fünf zusätzliche Zustandsvolumes beschreibbar. T059–T061
   müssen die tatsächliche Identität und erlaubte wie verweigerte Zugriffe zeigen.
2. **Build (TB2).** Der Build verarbeitet fremde Pakete mit Root-Rechten.
   Version, Prüfsumme und bei Swift den Signierer vor Verwendung prüfen.
   Eine Prüfsumme vom selben Anbieter hat begrenzte Aussagekraft.
   [Lieferkette](dependency-audit.md) und T063 an dasselbe Image binden.
3. **Projekt und Agent (TB3).** Ein Checkout kann Regeln und Befehle enthalten.
   Projektquelle und wirksame Berechtigung je Aufruf prüfen. Die Vorschau darf
   keine fremde Wartung starten. Überschreibungen im [Agentenreview](agent-security-review.md)
   bleiben bis zum Versionsnachweis offen.
4. **Zustand und Audit (TB4).** Vor dem Stopp Zielpfad und Tagesexport prüfen.
   Bei Fehler abbrechen und Volumes erhalten. Nur Metadaten verarbeiten.
   `session_coverage=not-exported` gilt für OpenCode 2.
5. **Netz (TB5).** Loopback begrenzt die Veröffentlichung am Host. Den
   [OpenCode-Zugang](asvs-verification.md) getrennt prüfen. Ausgehender Verkehr
   bleibt möglich. Betreiber prüfen Ziel, Konto und Datenfreigabe vor jeder
   Providernutzung. Eine technische Zielliste bleibt [offen](../../network-decision.md).
6. **Übergabe (TB6).** Quellhash, Plattform, Ergebnis und offene Entscheidungen
   je Nachweis zuordnen. T068 verlangt unabhängige Prüfung.

**Open.** Maintainer und Architecture/Security Review prüfen vor Nutzung und
bei jeder Änderung von Identität, Mounts, Agenten oder Netz die betroffenen
Grenzen erneut. Dynamische Geräteprüfung und durchgängige Protokollierung
jeder Zugriffsentscheidung sind nicht nachgewiesen. Keine Betriebsfreigabe.

## English

Zero Trust under NIST SP 800-207 requires a reason for each resource access.
Local or network location alone grants no permission. This source review follows
the six [threat model](threat-model.md) boundaries. Runtime checks remain open.

1. **Host, virtual machine and container (TB1).** The operator selects projects.
   [Compose](../../../../compose.yml) also mounts the repository for writing.
   Use only owned paths and volumes for each test. The `adedev` user, dropped
   Linux capabilities and `no-new-privileges` limit the process. The
   [read-only profile](../../../../compose.read-only.yml) leaves writable mounts
   and five extra state volumes. T059–T061 must show actual identity, allowed
   access and rejected access.
2. **Build (TB2).** The build handles external packages as root. Verify versions,
   hashes and the Swift signer before use. A same-provider hash offers limited
   assurance. Bind [dependencies](dependency-audit.md) and T063 to the same image.
3. **Project and agent (TB3).** Check the checkout and effective permissions
   for each call. Preview must never start external maintenance. Overrides
   in the [agent review](agent-security-review.md) await version-specific proof.
4. **State and audit (TB4).** Check the target and daily export before shutdown.
   Stop on failure and preserve volumes. Process metadata only. OpenCode 2
   retains `session_coverage=not-exported`.
5. **Network (TB5).** Loopback limits host exposure. Check [OpenCode access](asvs-verification.md)
   separately. Outbound access remains possible. Operators check the destination,
   account and data permissions before each provider use. An enforced destination
   list remains [open](../../network-decision.md).
6. **Handoff (TB6).** Record source hash, platform, result and open decisions for
   each item. T068 requires independent review.

**Open.** The maintainer and Architecture/Security Review reassess the affected
boundaries before use and whenever identities, mounts, agents or networks change.
Dynamic device checks and logs of every access decision remain unproven.
No operational approval follows.

## Sieben Prinzipien / Seven tenets

Vertiefung nach [CL-01-06](../../../secure-development/checklisten/CL_01_Standards-Anwendbarkeit.md).
Jede Zeile benennt den Prüfpunkt und die fehlende Beobachtung.
Advanced review of each control and the evidence still needed.

| Prinzip / Tenet | Projektbezug und Grenze / Application and gap |
|---|---|
| Ressourcen / Resources | TB1–TB4. Compose und das Agenteninventar benennen Pfade und Dienste. Effektive Mounts je Host prüfen. / Compose and the agent inventory identify paths and services. Verify effective mounts on each host. |
| Geschützte Kommunikation / Protected communication | TB2, TB5. HTTPS für Downloads, lokales HTTP für OpenCode. Netzgrenze und Authentifizierung separat testen. / HTTPS downloads and local HTTP for OpenCode. Test network isolation and authentication separately. |
| Zugriff je Sitzung / Per-session access | TB3–TB5. Der Webstarter prüft das Passwortformat. Ablauf und Widerruf von Sitzungen sind offen. / The launcher checks password format. Session expiry and revocation remain open. |
| Dynamische Regeln / Dynamic policy | TB3. OpenCode-Regeln berücksichtigen Aktionen und Pfade. Kein Nachweis einer Gerätebewertung. / OpenCode rules match actions and paths. Device posture evaluation is unproven. |
| Integrität / Asset integrity | TB2, TB6. Dockerfile und T047 binden Prüfsummen. Erneute Prüfung nach Änderungen, keine belegte kontinuierliche Überwachung. / Dockerfile and T047 bind hashes. Recheck changes. Continuous monitoring is unproven. |
| Identität und Rechte / Authentication and authorisation | TB1, TB5. Podman-Prozessrechte und OpenCode-Anmeldung getrennt prüfen. Zugriff über denselben Nutzer bleibt eine Grenze. / Check Podman process rights and OpenCode sign-in separately. Clients still share a user. |
| Rückmeldung / Feedback | TB4, TB6. Audit-Metadaten und Prüfregister führen zu erneuten Tests. Vollständige Ereignisabdeckung bleibt offen. / Audit metadata and checkpoints inform retesting. Full event coverage remains open. |
