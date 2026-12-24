# Prüfung eigener Webdienste / First-party web service verification

T011 · 2026-12-23 · Git `6e25a85` · CL-01-02 · FR-003/005 · SC-003/004

## Deutsch

Der OWASP Application Security Verification Standard (ASVS) beschreibt
Prüfanforderungen für Anwendungen. Laut [Feature-Vertrag](../../../../specs/004-container-hardening-followup/spec.md#erwartete-sicherheitsnachweise--security-evidence-expectations)
ist ein **neuer eigener Web-, API- oder Anmeldedienst** hier `N/A`.
Das Projekt startet ein fremdes Programm und prüft dessen Erreichbarkeit.
Es implementiert keinen eigenen Anmeldedienst. Daher werden für diesen
engen Umfang weder eine Prüfstufe noch erfüllte ASVS-IDs ausgewiesen.

**Weiterhin anwendbar und offen** sind die Integrationsgrenzen.

- [Webstart](../../../../scripts/opencode-web.sh) weist kurze, leere und
  bekannte Platzhalter zurück. Der Server lauscht im Container auf allen
  IPv4-Schnittstellen. [Compose](../../../../compose.yml) veröffentlicht 5199
  auf dem Host an Loopback. Das belegt keine Zugriffskontrolle im Container-Netz.
- [Zustandsprüfung](../../../../scripts/healthcheck-opencode-web.py) und
  [lokaler Zugriffstest](../../../../scripts/test-opencode-local-web.py)
  getrennt von der Anmeldung bewerten. T044 und T059–T061 müssen für die
  konkrete Version erlaubte und abgewiesene Zugriffe sowie die Grenzen
  der veröffentlichten Ports prüfen. Nur synthetische Zugangsdaten nutzen.
- Vor einem eigenen Endpunkt, einer eigenen Anmeldung, einer Weiterleitung
  nach außen oder geänderter Authentifizierung prüfen Maintainer und Security
  Review den Umfang neu. Bei Anwendbarkeit vor Lieferung eine Stufe begründen
  und versionierte Prüf-IDs, Ergebnisse und Lücken zuordnen.

## English

The OWASP Application Security Verification Standard (ASVS) defines application
checks. The [feature contract](../../../../specs/004-container-hardening-followup/spec.md#erwartete-sicherheitsnachweise--security-evidence-expectations)
marks a **new first-party web, API or login service** as `N/A`. The project
starts a third-party program and checks reachability. It implements no login
service of its own. This narrow scope has no claimed level or passed ASVS IDs.

**Applicable and open** integration checks remain.

- The [web launcher](../../../../scripts/opencode-web.sh) rejects short, empty
  and known placeholder values. The server listens on all container IPv4
  interfaces. [Compose](../../../../compose.yml) publishes 5199 on host loopback.
  This does not establish access control within the container network.
- Assess the [health check](../../../../scripts/healthcheck-opencode-web.py)
  and [local access test](../../../../scripts/test-opencode-local-web.py)
  separately from authentication. T044 and T059–T061 must check accepted and
  rejected access and published port boundaries on the specific version.
  Use synthetic credentials only.
- Before adding a first-party endpoint or login, external forwarding or changed
  authentication, the maintainer and Security Review reassess scope. If applicable,
  justify a level and map versioned check IDs, results and gaps before delivery.
