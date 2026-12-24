<!-- intake-authoring:begin -->
## Usability-Quellenabgleich 2026-10-27 / Usability Source Alignment

DE: Der Quellenabgleich in `docs/maintenance/usability-alignment-2026-10-27.md`
ordnet die drei bestehenden Lernendenpfade `docs/fuer-lernende/erste-schritte.md`,
`docs/fuer-lernende/troubleshooting.md` und `docs/fuer-lernende/alltag.md` ein.
Ein gewaehlter Einstieg ohne KI-Konto und sichere Recovery konkretisieren
den bestehenden Umfang. Fail-closed, Rootless/Non-root, Agentenregeln und
menschliche Gates bleiben verbindlich; keine Machine-Loeschung oder
Schutzumgehung als normale Hilfe. Der freiwillige betreute Pilot bleibt
nur geplant und Open. Quellenbindung beweist keine Usability oder Abnahme.
Ein neues unabhaengiges Vollreview ist erforderlich; alte Reviews sind ueberholt.

EN: The linked alignment binds the three existing learner paths for one
selected account-free start and safe recovery within the accepted scope.
Preserve fail-closed operation, rootless/non-root identity, agent rules and
human gates; no machine deletion or safeguard bypass as ordinary help.
The voluntary supervised pilot remains planned and Open. Source bindings
prove neither usability nor acceptance. A new independent full review is
required; previous reviews are superseded.

# Forkbare Selbstbau-Sandbox fuer Lernende / Forkable Self-Build Sandbox for Learners

**Status:** ReadyForReview
**Audience:** Fachinformatiker*innen, IT-System-Elektroniker*innen,
Kaufleute fuer IT-System-Management,
Kaufleute fuer Digitalisierungsmanagement ab dem ersten Ausbildungsjahr sowie
weitere Nutzende der Sandbox / IT specialist apprentices, IT systems
electronics technician apprentices, IT system management
apprentices, digitalization management apprentices from the first training
year, and other sandbox users
**Assumed prior knowledge:** Grundlegende Bedienung eines Computers und eines
Terminals; keine Erfahrung mit Containern, Podman, Forks, Spec Kit oder
Software Bills of Materials wird vorausgesetzt. / Basic computer and terminal
use; no prior experience with containers, Podman, forks, Spec Kit, or software
bills of materials is assumed.
**Profile:** learner-a11y-bilingual

DE: Spec Kit ist ein Werkzeugablauf, der Anforderungen, Spezifikation,
Planung, Aufgaben und Nachweise geordnet verbindet. Ein Intake ist die
Anforderungsdatei vor einem solchen Lauf. Review prueft diese Datei;
Review-Bereitschaft ist keine Ausfuehrungsfreigabe. Ein Smoke-Test ist ein
kleiner Funktionstest, eine Toolchain eine Gruppe von Entwicklungswerkzeugen.
Secrets sind vertrauliche Zugangsdaten; CI bezeichnet automatisierte
Repository-Pruefungen und LSP die Verbindung zwischen Editor und Sprachwerkzeug.

EN: Spec Kit is a workflow connecting requirements, specification, planning,
tasks and evidence in order. An intake is the requirements file before such
a run. Review checks this file; review readiness grants no execution
authority. A smoke test is a small functional check and a toolchain a group
of development tools. Secrets are confidential credentials; CI means
automated repository checks and LSP connects editor and language tools.

## Dokumentations- und Versionsnachtrag 2026-10-25 / Documentation and Version Addendum

DE: Der [Dokumentationsabgleich](../docs/maintenance/documentation-alignment-2026-10-25.md)
und die [Werkzeug-Nachpruefungen](../docs/security/toolchain-followups-2026-10-25.md)
ergaenzen die vorhandene Pruefgrundlage. Sie binden die aktuelle Agent-Guidance,
nicht eine technische Gesamterledigung. AMD64-Abnahme, effektive OpenCode-2-
Kontrollen, sitzungsbezogene Auditabdeckung und Linux-Warnungsreproduktion
bleiben anhand der dort benannten Owner, Follow-ups und Trigger zu pruefen.
Reine Datenbank-Dateimetadaten ersetzen keinen Sitzungsnachweis. Der
[gemeinsame Lernweg](../docs/fuer-lernende/lernwege.md) und die
[A11Y-Pruefgrenzen](../docs/fuer-lernende/barrierefreiheit.md) konkretisieren
bestehende Zielgruppen- und Verstaendlichkeitsanforderungen. Die bisherigen
Kontroll-IDs, Akzeptanzbedingungen, Uebergaben und menschlichen Grenzen bleiben
erhalten; keine neue Freigabe und kein Produktstart.

EN: Documentation alignment and toolchain follow-ups supplement the existing
review basis. They bind current agent guidance, not overall technical
completion. AMD64 acceptance, effective OpenCode 2 controls, session-level
audit coverage and Linux warning reproduction remain subject to the listed
owners, follow-ups and triggers. Database file metadata is not session
evidence. The shared learning path and A11Y review boundaries clarify existing
audience and readability requirements. Preserve control IDs, acceptance
conditions, handoffs and human boundaries; no new approval or product start.

## Maven-Quellenabgleich 2026-10-25 / Maven Source Alignment

DE: Der [gezielte Quellenabgleich](../docs/maintenance/maven-fallback-intake-alignment-2026-10-25.md) bindet den
offiziellen Apache-Archiv-Fallback und die historische Einordnung des
Impact-Registers. Maven-Version und feste SHA-512 bleiben unveraendert.
Isolierte Download-Fixtures sind keine Image- oder Plattformabnahme.
Anforderungen, Kontroll-IDs, Akzeptanzschwellen, Uebergaben und menschliche
Grenzen bleiben erhalten; Quellenpflege erteilt keine Startautoritaet.

EN: The targeted source alignment binds the official Apache archive fallback
and historical impact-register context. Maven version and committed SHA-512
remain unchanged. Isolated download fixtures grant no image or platform
acceptance. Preserve requirements, control IDs, acceptance thresholds,
handoffs and human boundaries; source maintenance grants no execution authority.

## Review-Korrektur 2026-10-25 / Review Correction

DE: Der [aktuelle Statusnachtrag](../docs/maintenance/sandbox-current-state-2026-10-25.md)
ordnet REV-001 bis REV-003 zu: einheitliche Swift-Sollversion, richtige
Lernenden-Versionsangaben und verstaendliche aktuelle Nachweisverweise.
Die spaetere Selbstbau-Vorlage behaelt Fork/upstream, vorhandene Anforderungen,
Akzeptanzschwellen und menschliche Grenzen. Kein fertiges Projekt-Image,
keine Installation durch Registry-Pflege und kein impliziter Produktstart.

EN: The current status addendum maps REV-001 through REV-003: consistent
Swift target version, correct learner version text and clear current evidence
references. The later self-build template retains fork/upstream, existing
requirements, acceptance thresholds and human boundaries. No ready-made
project image, registry-triggered installation or implicit product start.

## Purpose

Das Repository soll als lernorientierte Ausgangsbasis genutzt werden koennen.
Lernende und andere Nutzende holen sich eine eigene, beschreibbare Kopie,
lesen die Dokumentation und bauen das Container-Image selbst. Ein **Fork** ist
eine serverseitige Kopie eines Git-Repositorys, die auf vielen Plattformen die
Beziehung zur gepflegten Referenz beibehaelt.

*The repository should work as a learner-oriented starting point. Learners and
other users obtain their own writable copy, read the documentation, and build
the container image themselves. A **fork** is a server-side copy of a Git
repository that, on many platforms, keeps a relationship to the maintained
reference.*

Der Selbstbau ist ein Lernziel. Deshalb wird kein fertiges Sandbox-Image in der
GitHub Container Registry (GHCR) oder einer anderen Projekt-Registry als
normaler Bezugsweg bereitgestellt. GHCR ist die Container-Registry von GitHub.

*Building the image is a learning objective. Therefore, no ready-made sandbox
image in GitHub Container Registry (GHCR) or another project registry is
provided as the normal distribution path. GHCR is GitHub's container
registry.*

## Current State

- `compose.yml` baut das Image bereits lokal aus dem `Dockerfile`; es
  referenziert kein vorgebautes Projekt-Image.
- Die Einstiegsdokumentation beschreibt Installation, Build, Start,
  Tool-Prüfung, die Zugangsgrenzen von OpenCode Web und sauberes Stoppen.
- Das Level-0-Muster nutzt eine eigene Lernenden-Kopie als `origin` und die
  gepflegte Referenz als `upstream`. `origin` ist das Repository, in das die
  lernende Person schreibt; `upstream` liefert spaetere Aktualisierungen.
- GitHub ist nur ein moegliches Profil. Institutionelle Git-Systeme, GitLab,
  Codeberg und Forgejo muessen weiter unterstuetzt werden.
- Es gibt derzeit keinen Workflow, der das Sandbox-Image nach GHCR
  veroeffentlicht.

*Compose already builds locally. Learner guidance covers OpenCode Web access limits. The Level-0
model distinguishes a writable `origin` from the maintained `upstream`.
GitHub is one supported profile among several Git-capable platforms. No
current workflow publishes the sandbox image to GHCR.*

## Target State

Ein neuer Nutzer kann die gepflegte Referenz forken oder eine von der
Institution bereitgestellte Kopie verwenden, den Checkout ohne private
Voreinstellungen konfigurieren und das Image anhand eines geordneten
Lernpfads selbst bauen. Die Dokumentation erklaert den Unterschied zwischen
Fork und GitHubs optionaler Funktion **Use this template**: Ein
Template-Repository erzeugt ein unabhaengiges neues Repository und besitzt
nicht automatisch die fuer Aktualisierungen wichtige Fork-Beziehung.

*A new user can fork the maintained reference or use an
institution-provided copy, configure the checkout without private defaults,
and build the image through an ordered learning path. The documentation
explains the difference between a fork and GitHub's optional **Use this
template** feature: a template creates an independent repository and does not
automatically keep the fork relationship needed for updates.*

Der primaere Lernweg ist deshalb Fork oder institutionelle Kopie mit
`origin`/`upstream`. Eine GitHub-Template-Einstellung darf nur als optionales
Profil bewertet werden. Ihre Aktivierung bleibt eine menschliche
Plattformentscheidung.

*The primary learning path is therefore a fork or institutional copy with
`origin` and `upstream`. A GitHub template setting may only be evaluated as an
optional profile. Enabling it remains a human platform decision.*

## Zugang ab 23. Dezember 2026 / Access from 23 December 2026

DE: Nach der [Zugangsentscheidung](../docs/architecture/004-container-hardening-followup/context-and-decisions.md) ist OpenCode Web im
lokalen Browser die einzige grafische Oberfläche. Die lokale Podman-CLI
(Kommandozeile) bleibt für Betrieb und Wartung verfügbar. Kein SSH-Login
am Container (Fernanmeldung), kein Verbinden eines Editors wie VS Code
und keine Weitergabe von Host-Anmeldungen, Schlüsselagenten oder
Grafiksitzungen. Der interne Transport von Podman zu seiner virtuellen
Maschine (VM) bleibt getrennt. Bei unerwarteter Weiterleitung anhalten
und die verantwortliche Person informieren. Keine Zugangsdaten protokollieren.

EN: Under the [access decision](../docs/architecture/004-container-hardening-followup/context-and-decisions.md), OpenCode Web in a local
browser is the only graphical interface. The local Podman CLI (command
line) remains available for operations and maintenance. Exclude SSH logins
(remote sign-in) to the container, editor connections such as VS Code
and forwarding host credentials, key agents or display sessions.
Podman’s internal transport to its virtual machine (VM) is separate.
Stop and notify the responsible person if unexpected forwarding occurs.
Do not log credentials.

## Scope

- Eignung des Repositorys als forkbare, lernorientierte Ausgangsbasis pruefen
  und verbleibende Luecken dokumentieren.
- Einen DE-first/EN-second Einstieg fuer Fork, Klonen, `origin`, `upstream`,
  lokale Konfiguration, Build, Start, Smoke-Test und Aktualisierung schaffen.
- Den lokalen Selbstbau mit Podman als verbindlichen Standardweg festhalten.
- Den bewussten Ausschluss eines fertig bereitgestellten Projekt-Images
  dokumentieren und technisch gegen unbeabsichtigte Registry-Publikation
  absichern.
- GitHub, GitLab, Codeberg, Forgejo und institutionelle Git-Systeme als
  unterschiedliche Bezugsprofile beruecksichtigen.
- Die bestehende Sicherheits-, Lieferketten-, A11Y- und
  Agenten-Paritaets-Governance erhalten.

*Scope includes readiness assessment, bilingual fork and build onboarding,
local Podman self-build as the standard path, safeguards against accidental
image publication, multiple Git-hosting profiles, and preservation of existing
governance.*

## Non-Goals

- Kein Build und keine Veroeffentlichung eines fertigen Projekt-Images in
  GHCR, Docker Hub oder einer anderen Projekt-Registry.
- Keine automatische Erstellung persoenlicher oder institutioneller
  Repositories.
- Keine automatische Aktivierung der GitHub-Einstellung `Template repository`.
- Keine Aenderung von Plattform-Rulesets, Branch Protection, Accounts,
  Berechtigungen oder Providerfreigaben.
- Keine Aufnahme echter Zugangsdaten, Tokens, privater Hostpfade oder
  personenspezifischer Standardwerte.
- Keine Vereinfachung durch Entfernen von Sicherheitspruefungen,
  Versions-Pinnings, SBOM-Erzeugung oder Agenten-Isolation.

*Non-goals include publishing a ready-made image, creating remote
repositories, changing GitHub settings or governance, storing personal data or
secrets, and weakening existing security controls.*

## Requirements

- **FR-001:** Die Dokumentation MUSS den primaeren Bezugsweg als persoenlichen
  Fork oder institutionell bereitgestelltes Repository beschreiben.
- **FR-002:** Die Dokumentation MUSS `origin` als beschreibbare Lernenden-Kopie
  und `upstream` als gepflegte Referenz erklaeren und die Befehle zum
  Einrichten, Pruefen und spaeteren Aktualisieren zeigen.
- **FR-003:** GitHub DARF nicht als allgemeine Voraussetzung dargestellt
  werden. Ein GitHub-Konto ist nur fuer den direkten GitHub-Fork oder die
  optionale Anmeldung bei GitHub Copilot erforderlich.
- **FR-004:** Die Begriffe Fork und GitHub-Template MUESSEN beim ersten
  Auftreten erklaert und hinsichtlich Aktualisierbarkeit deutlich
  unterschieden werden.
- **FR-005:** Der normale Startweg MUSS das Image lokal mit
  `podman compose build --pull` bauen und danach mit Compose starten.
- **FR-006:** `compose.yml`, CI-Konfiguration und Einstiegsdokumentation DUERFEN
  kein vorgebautes Projekt-Image aus GHCR oder einer anderen Projekt-Registry
  als Ersatz fuer den Selbstbau referenzieren.
- **FR-007:** Das Repository DARF keinen automatischen Workflow enthalten, der
  das fertige Sandbox-Image in eine Registry pusht. Ein spaeterer
  Registry-Workflow erfordert eine neue, ausdrueckliche Anforderung.
- **FR-008:** Der Einstieg MUSS erklaeren, welche lokalen Dateien aus Vorlagen
  erzeugt werden, warum sie ignoriert bleiben und wo Secrets niemals
  eingetragen werden duerfen.
- **FR-009:** Der Lernpfad MUSS Voraussetzungen, erwarteten Speicher- und
  Zeitbedarf, Build-Fortschritt, typische Fehler und einen erfolgreichen
  Abschluss in geordneter Textform beschreiben.
- **FR-010:** Nach dem Build MUSS eine dokumentierte Pruefung mindestens
  OpenCode, Codex, Claude Code, Antigravity CLI, GitHub Copilot CLI, Syft und
  die sechs Sprach-Toolchains abdecken.
- **FR-011:** Die lokale CycloneDX-SBOM-Erzeugung MUSS als Lern- und
  Lieferkettennachweis erhalten bleiben. Eine SBOM ist eine strukturierte Liste
  der Softwarebestandteile eines Images.
- **FR-012:** Der Aktualisierungsweg MUSS zeigen, wie Lernende Aenderungen aus
  `upstream` pruefen und in ihre eigene Kopie uebernehmen, ohne eigene lokale
  Konfiguration oder Projektarbeit zu ueberschreiben.
- **FR-013:** Eine optionale GitHub-Template-Nutzung MUSS, falls sie empfohlen
  wird, als separates Profil dokumentiert werden und darf den
  Fork-/Upstream-Standard nicht verdraengen.
- **FR-014:** Plattformseitige Einstellungen wie `Template repository` oder
  Branch Protection MUESSEN als menschlich auszufuehrende Schritte markiert
  werden; Agenten duerfen deren Aktivierung nicht als erledigt behaupten.
- **FR-015:** Neue Hilfsskripte MUESSEN bei Bedarf als Bash- und
  PowerShell-7-Variante mit gleichwertigem Verhalten, Hilfe und den im
  Repository verlangten Nachweisen erstellt werden.

**EN: Complete counterparts of the same FR IDs:**

- **FR-001:** Documentation MUST describe a personal fork or an institution-
  provided repository as the primary acquisition route.
- **FR-002:** Documentation MUST explain origin as the writable learner copy
  and upstream as the maintained reference, with setup, verification and
  later update commands.
- **FR-003:** GitHub MUST NOT be a universal prerequisite. A GitHub account
  is required only for the direct GitHub fork or optional GitHub Copilot sign-in.
- **FR-004:** Fork and GitHub template MUST be explained at first use and
  clearly distinguished with respect to receiving updates.
- **FR-005:** The normal startup route MUST build the image locally using
  `podman compose build --pull`, then start it with Compose.
- **FR-006:** Compose, CI configuration and onboarding MUST NOT reference a
  prebuilt project image in GHCR or another project registry as a substitute
  for self-build.
- **FR-007:** The repository MUST NOT include an automatic workflow pushing
  the finished sandbox image to a registry. A later registry workflow needs
  a new explicit requirement.
- **FR-008:** Onboarding MUST explain which local files are created from
  templates, why they stay ignored, and where secrets must never be entered.
- **FR-009:** The learning path MUST describe prerequisites, expected storage
  and time requirements, build progress, common errors and successful
  completion as ordered text.
- **FR-010:** A documented post-build check MUST cover at least OpenCode,
  Codex, Claude Code, Antigravity CLI, GitHub Copilot CLI, Syft and the six
  language toolchains.
- **FR-011:** Local CycloneDX SBOM generation MUST remain a learning and
  supply-chain record. An SBOM is a structured list of image components.
- **FR-012:** Update guidance MUST show how learners review and adopt
  upstream changes without overwriting local configuration or project work.
- **FR-013:** If recommended, optional GitHub template use MUST be a separate
  profile and must not displace the fork/upstream default.
- **FR-014:** Platform settings such as Template repository and branch
  protection MUST be labelled human actions; agents must not claim activation.
- **FR-015:** Any needed new helper scripts MUST have Bash and PowerShell 7
  variants with equivalent behavior, help and repository-required evidence.

## GSDB-Ergaenzung / GSDB Supplement

DE: GSDB ist die generische Secure-Development-Basis. Die Version 3.4.4 und
Assurance 0.1.8 aus dem Preset-Abgleich vom 2026-10-24 (PR #99)
ergaenzen die historische Bestandspruefung;
Assurance ist ein Spec-Kit-Regel-/Werkzeugpaket fuer Kontrollnachweise.
Der [Delta-Abgleich](../docs/maintenance/intake-gsdb344-delta-2026-10-21.md)
ordnet alle 50 geaenderten Kontrolltexte zu. H bedeutet vorgelagertes
Hardening, A unabhaengige technische Abnahme, L diesen Selbstbau-Intake.
Nur die mit L markierten Auswirkungen werden hier umgesetzt; Rechts- und
Providerentscheidungen werden nicht in ein Lernenden-Buildskript verschoben.

EN: GSDB means generic Secure Development Baseline. Version 3.4.4 and
Assurance 0.1.8 from the 2026-10-24 preset alignment (PR #99) supplement
the historical assessment; Assurance
is a Spec Kit rule/tool package for control evidence. The linked alignment
maps all 50 changed texts. H means preceding hardening, A independent
technical acceptance and L this self-build intake. Only L-marked effects
apply here; legal/provider decisions are not moved into learner build scripts.

DE: Der [Quellenabgleich vom 2026-10-25](../docs/maintenance/intake-sources-alignment-2026-10-25.md)
bindet das damalige Vierzehner-Profil und die Leserhilfen, ohne ein Lernenden-
oder Produktprojekt zu starten. Die früheren Versionsangaben im Delta-Bericht
sind historischer Kontext, keine Update-/Downgrade-Anweisung. Paketversionen
und Evidence-Schemata sind nicht dasselbe. Fork/upstream, geordneter Selbstbau,
keine fertigen Projekt-Images und menschliche Entscheidungen bleiben erhalten.

EN: The linked 2026-10-25 source alignment binds the historical fourteen-preset
profile and reader help without starting a learner/product project. Earlier
versions in the delta report are historical context, not update/downgrade
instructions. Package versions and evidence schemas are distinct. Preserve
fork/upstream, ordered self-build, no ready-made project images and human
decisions.

- **L-FR-016:** Lernende MUESSEN Quelle, Version und Pflegeverantwortung von
  Paketen sowie Lizenzhinweise und lokale SBOM nachvollziehen koennen.
  Installierte Agenten sind nicht automatisch eingebettete KI-Modelle;
  unbekannte Rechte bleiben Open mit Owner und Folgeaktion. / Learners MUST
  be able to trace package source, version, maintainer, licence notices and
  local SBOM. Installed agents are not automatically embedded AI models;
  unclear rights stay Open with owner and follow-up.
- **L-FR-017:** Die Anleitung MUSS providerfreien Build und spaetere
  genehmigte KI-Nutzung trennen. Keine Provider-/Modellkonfiguration oder
  echten Zugangsdaten fuer den Selbstbau verlangen; Ignore-Dateien nicht
  als Zugriffssperre und Tarifnamen nicht als Datenschutzbeweis darstellen.
  / Guidance MUST separate provider-free build from later approved AI use.
  Require no provider/model configuration or real credentials for self-build;
  do not present ignore files as access barriers or plan names as privacy proof.
- **L-FR-018:** Der Aktualisierungsweg MUSS den GSDB-/Preset-Quellenstand und
  Profil 15 mit 15 aktiven Presets sichtbar machen. Bei Quellenwechsel
  anlassbezogen pruefen; Quartalsreview und zusaetzliche Jahrespruefung am
  3. Oktober nennen. Assurance prueft exakte aktive Metadaten, nicht nur
  Hashes. Nichts stillschweigend installieren oder ueberschreiben. / Update
  guidance MUST expose GSDB/preset source versions and profile 15 with 15
  active presets. Explain event-driven, quarterly and additional annual
  3 October review; Assurance checks exact active metadata, not hashes alone.
  Silently installing or overwriting content is prohibited.
- **L-FR-019:** Die Anleitung MUSS sichere Projekt-/Dateigrenzen, getrennte
  Audit-Metadaten und Agentenzustaende sowie begrenzte Loeschung erklaeren.
  KI-Kompetenzangebote von tatsaechlicher Teilnahme und lokale Regeln von
  Rechtsentscheidungen unterscheiden. Open nennt Owner, Follow-up und
  Re-Evaluation-Trigger; N/A braucht Grund und Not Assessed. / Guidance MUST
  explain safe project/path boundaries, separate audit metadata and agent
  state, and scoped deletion. Distinguish AI literacy offers from attendance
  and local rules from legal decisions. Open records owner, follow-up and
  re-evaluation trigger; N/A needs a reason and Not Assessed.

DE: Die Umsetzungspruefung dieser vier Anforderungen erfolgt erst nach
erfolgreicher technischer Abnahme A und gesonderter Startautoritaet.
O-344-TECH, O-344-HUMAN und O-344-CLOUD im Delta-Abgleich behalten ihre
Owner/Folgemassnahmen/Trigger. Anwendbarkeit (Applicable, N/A, Open) und
Erfuellung (Fulfilled, Partly Fulfilled, Not Fulfilled, Not Assessed) sind
getrennt. Der aktuelle Quellenrollout ist keine Nutzungsfreigabe und keine
aktuelle Abnahme. Fork/upstream und der Ausschluss fertiger Projekt-Images
bleiben unveraendert.

EN: Implementation checks for these four requirements follow successful
technical acceptance A and separate execution authority. The alignment's
Open handoffs retain their owners, follow-up and triggers. Applicability and
implementation are separate fields with the values above. Source rollout
grants no usage approval or current acceptance. Fork/upstream and the
exclusion of ready-made project images remain unchanged.

## Quality And Governance

- Lern-, Bedien- und Governance-Inhalte stehen auf Deutsch zuerst und Englisch
  danach, verwenden ungefaehr CEFR B2 und erklaeren Fachbegriffe beim ersten
  Auftreten.
- Spec-Kit-Erfahrung wird nicht vorausgesetzt. Abhaengigkeiten, Status,
  Entscheidungen und naechste Schritte bleiben als geordneter Text
  verstaendlich.
- WCAG 2.2 Level AA und `Programmierung #include<everyone>` bilden die
  anwendbare Pruefbasis.
- Getrackte Dateien muessen frei von Secrets, privaten Endpunkten und
  personenspezifischen Hostpfaden bleiben.
- Das digest-gepinnte Basisimage, verifizierte Downloads, Dockerfile-ARG-
  Metadaten, Pin-Register-/Dependabot-Regeln, Agenten-Isolation und lokale SBOM-Erzeugung
  bleiben erhalten.
- Ein erfolgreicher Test auf nur einer Plattform ist lokale Evidenz, keine
  unbelegte Aussage ueber vollstaendige Plattformparitaet.

*Learner and governance content is German-first and English-second at about
CEFR B2, explains terms on first use, assumes no Spec Kit experience, and
keeps all essential relationships in text. WCAG 2.2 AA, secret safety,
supply-chain controls including the pin registry and Dependabot rules, agent isolation, and honest platform evidence remain
binding.*

## Dependencies And Risks

1. Die Umsetzung haengt von einer erreichbaren Git-Referenz, Podman,
   Compose-Unterstuetzung, Netzverbindung fuer Abhaengigkeiten und
   ausreichenden Host-Ressourcen ab.
2. Der vollstaendige Selbstbau dauert laenger und benoetigt mehr Bandbreite als
   das Herunterladen eines fertigen Images. Diese Mehrbelastung ist akzeptiert,
   muss aber vor dem Build transparent erklaert werden.
3. Lernende koennen Fork und GitHub-Template verwechseln. Die Dokumentation
   muss beide Begriffe direkt vergleichen und einen klaren Standardweg nennen.
4. Git-Plattformen unterscheiden sich bei Forks und Template-Funktionen. Die
   Kernanleitung muss Git-neutral bleiben; plattformspezifische Schritte
   duerfen als Profile folgen.
5. Die Aktivierung einer GitHub-Template-Einstellung oder von
   Plattformregeln benoetigt Owner-/Admin-Rechte und bleibt ausserhalb
   agentischer Abschlussbehauptungen.
6. Nicht verfuegbare macOS-, Windows-/WSL2- oder Linux-Testsysteme muessen als
   ausgelassene Plattformpruefung mit Grund dokumentiert werden.

*Dependencies include Git hosting, Podman, network access, and sufficient host
resources. Risks include longer builds, platform differences, terminology
confusion, and unavailable cross-platform test systems. Human-owned platform
settings remain explicit stop boundaries.*

## Expected Artifacts And Evidence

- Eine dokumentierte Entscheidung zum Bezugsmodell: Fork/`upstream` als
  Standard, GitHub `Use this template` hoechstens als optionales Profil.
- Aktualisierte Einstiegs- und Lernenden-Dokumentation mit einem vollstaendigen
  Selbstbau- und Aktualisierungspfad.
- Falls erforderlich, paarige Bash-/PowerShell-Hilfen fuer
  Readiness-Pruefung oder Onboarding samt Dokumentation.
- Repository-seitige Pruefung, dass keine Projekt-Registry als normaler
  Image-Bezugsweg oder Push-Ziel konfiguriert ist.
- Nachweise fuer `podman-compose config`, lokalen Image-Build,
  Toolchain-Smoke-Test, Pre-Commit-/Secret-Scan und lokale
  CycloneDX-SBOM-Erzeugung.
- Plattformmatrix mit `Pass`, `Skipped` oder `Open` und nachvollziehbarer
  Begruendung.
- Aktualisiertes Sitzungsprotokoll und, falls die Umsetzung die
  Statistik-Trigger erfuellt, reproduzierbar aktualisierte Projektstatistik.

*Expected evidence covers the distribution decision, learner onboarding,
optional cross-platform helpers, absence of a project-registry delivery path,
Compose/build/toolchain/secret/SBOM checks, an honest platform matrix, and
required governance records.*

## Acceptance Criteria

- **AC-001:** Ein frischer persoenlicher Fork oder institutioneller Checkout
  kann ohne private Pfade oder Zugangsdaten konfiguriert werden; alle lokalen
  Dateien bleiben korrekt ignoriert.
- **AC-002:** Eine lernende Person kann anhand der Dokumentation `origin` und
  `upstream` einrichten, deren Rollen erklaeren und den Aktualisierungsweg
  ausfuehren oder im sicheren Vorschau-/Pruefmodus nachvollziehen.
- **AC-003:** `podman-compose config` laeuft in einem frischen Checkout ohne
  Fehler, nachdem die dokumentierten lokalen Vorlagendateien angelegt wurden.
- **AC-004:** `podman compose build --pull` baut das Image lokal erfolgreich;
  Start, lokale Shell über Podman und sauberer Stopp funktionieren wie
  dokumentiert. Die Anleitung trennt den Einstieg ohne KI-Konto vom
  freigegebenen lokalen Webzugang mit Anmeldepflicht. Ohne Webfreigabe
  nennt sie die Lernbegleitung als Anlaufstelle.
- **AC-005:** Der dokumentierte Smoke-Test bestaetigt die sechs
  Sprach-Toolchains, OpenCode, vier Required-Agenten und Syft.
- **AC-006:** Eine Repository-Suche und CI-Pruefung bestaetigen, dass kein
  vorgebautes `absdd-image-sandbox`-Projekt-Image aus einer Registry bezogen
  oder automatisch dorthin gepusht wird.
- **AC-007:** Die lokale SBOM-Erzeugung liefert eine valide CycloneDX-JSON-
  Datei; das generierte Artefakt bleibt standardmaessig ungetrackt.
- **AC-008:** Die Dokumentation vergleicht Fork und GitHub-Template direkt und
  nennt Fork/`upstream` eindeutig als Standard fuer den wartbaren Lernweg.
- **AC-009:** GitHub-unabhaengige Nutzende koennen die Kernanleitung mit einer
  institutionellen Git-URL befolgen; GitHub-spezifische Schritte sind als
  eigenes Profil erkennbar.
- **AC-010:** Deutsch steht vor Englisch, Fachbegriffe werden beim ersten
  Auftreten erklaert, und alle Abhaengigkeiten, Entscheidungen, Zustaende und
  naechsten Schritte sind ohne visuelle Darstellung verstaendlich.
- **AC-011:** `pre-commit run --all-files`, `git diff --check` und die
  einschlaegigen Repo-Validatoren laufen ohne unerwartete Funde.
- **AC-012:** Eine eventuelle Aktivierung von `Template repository`, Branch
  Protection oder anderen Plattformregeln bleibt als menschlicher Schritt
  `Open`, bis ein Owner oder Admin sie tatsaechlich ausfuehrt und prueft.

**EN: Complete counterparts of the same AC IDs:**

- **AC-001:** A fresh personal fork or institutional checkout can be
  configured without private paths or credentials; local files stay ignored.
- **AC-002:** A learner can use the guidance to set up origin/upstream,
  explain their roles and perform the update route or follow it through a
  safe preview/check mode.
- **AC-003:** `podman-compose config` succeeds in a fresh checkout after the
  documented local template files have been created.
- **AC-004:** `podman compose build --pull` builds successfully locally;
  startup, a local shell via Podman and clean shutdown work as documented.
  Guidance separates first use without an AI account from approved local
  web access requiring authentication. Without web approval, it directs
  learners to their instructor.
- **AC-005:** The documented smoke test confirms six language toolchains,
  OpenCode, four required agents and Syft.
- **AC-006:** Repository search and CI checks confirm no prebuilt project
  image is fetched from a registry or automatically pushed there.
- **AC-007:** Local SBOM generation produces valid CycloneDX JSON; its
  generated artifact remains untracked by default.
- **AC-008:** Guidance directly compares fork and GitHub template and clearly
  names fork/upstream as the maintainable learning default.
- **AC-009:** Users without GitHub can follow core guidance with an
  institutional Git URL; GitHub steps form a recognizable separate profile.
- **AC-010:** German precedes English, technical terms are explained at first
  use, and dependencies, decisions, states and next steps remain understandable
  without visual rendering.
- **AC-011:** `pre-commit run --all-files`, `git diff --check` and relevant
  repository validators complete without unexpected findings.
- **AC-012:** Possible activation of Template repository, branch protection
  or other platform rules remains a human Open item until an owner/admin
  actually performs and verifies it.

## Delta-Akzeptanzkriterien / Delta Acceptance Criteria

- **L-AC-013:** Ein textorientierter Lernpfad nennt Quellen-/Versions-/
  Lizenzpruefung und lokale SBOM mit erwarteten Ergebnissen; ungeklaerte
  Rechte oder KI-Abhaengigkeiten sind nachvollziehbar Open/N/A, nicht
  pauschal erledigt. / A text-first path describes source/version/licence
  checks and local SBOM with expected results; unclear rights or AI
  dependencies are traceably Open/N/A, not blanket-complete.
- **L-AC-014:** Ein frischer Checkout bleibt ohne Secrets oder
  Provider-/Modellwahl baubar. Build- und Nutzungsanleitung trennen diese
  Schritte und enthalten keine unbelegten Datenschutzversprechen. / A fresh
  checkout builds without secrets or provider/model selection; build and
  use guidance separate these steps and contain no unproved privacy promises.
- **L-AC-015:** Dokumentation nennt GSDB 3.4.4, den historischen Assurance-Stand 0.1.8,
  die Bindung im Abschnitt Prüfwerkzeug, Profil 15 und Reviewanlässe. Ein sicherer Vorschau-/
  Pruefpfad erklaert veraltete Metadaten und stoppt vor unerlaubtem Update;
  spaetere Baselinewechsel brauchen neue bewusste Pruefung. / Documentation
  names GSDB 3.4.4, the historical Assurance 0.1.8 evidence, the binding
  in Verification Tool, profile 15 and review triggers. A safe
  preview/check path explains stale metadata and stops before unauthorized
  updates; later baseline changes need fresh explicit review.
- **L-AC-016:** DE/EN-Anleitung beschreibt Daten-/Dateigrenzen und sichere
  Loeschung mit synthetischen Beispielen; keine realen Agentenzustaende
  werden als Test geloescht. Menschliche Entscheidungen und Schulungsteilnahme
  bleiben echte Nachweise oder Open mit Verantwortlichen. / DE/EN guidance
  explains data/path boundaries and safe deletion using synthetic examples;
  tests delete no real agent state. Human decisions and training attendance
  remain actual evidence or owned Open items.

## Assumptions And Open Questions

- **IAD001 - Answered:** Der primaere Bezugsweg ist ein persoenlicher Fork oder
  ein institutionell bereitgestelltes Repository mit `origin`/`upstream`.
  Evidence: ausdruecklicher Wunsch nach dem Level-0-aehnlichen Fork-Muster und
  bestehende Repository-Guidance.
- **IAD002 - Answered:** Ein fertiges Projekt-Image in GHCR oder einer anderen
  Projekt-Registry ist kein Ziel. Lernende und Nutzende sollen das Image selbst
  bauen und dabei die Dokumentation lesen.
- **IAD003 - Answered:** Die Intake-Erstellung erteilt nur lokale
  Authoring-Berechtigung. Review, Implementierung, Commit, Push,
  Pull-Request, Merge und Plattformaenderungen starten nicht automatisch.
- Es bestehen keine offenen materiellen Entscheidungen fuer die
  Intake-Erstellung. Das spaetere Intake Review darf neue fachliche Fragen
  markieren.

*The primary path, self-build-only decision, and local authoring authority are
resolved. No material authoring questions remain; Intake Review may identify
new feature questions.*

## Optionales Template-Profil 2026-10-25 / Optional Template Profile

DE: Der [Tagesabschluss-Rechteabgleich](../docs/maintenance/closeout-rights-alignment-2026-10-25.md)
grenzt die menschliche Ownerbestätigung auf die benannte neue Workshop-/
Lernmaterial-Lieferung ab. L-FR-020 und L-AC-017 bleiben unverändert verbindlich:
LIC-01 und andere LIC-02-Betroffenheiten bleiben Open, fremde Rechte erhalten
und Template-Aktivierung sowie persönliche Abnahmen separat zu entscheiden.
Der heutige Lieferauftrag erlaubt keinen Start dieses blockierten Intakes.

EN: The linked closeout rights alignment limits human owner confirmation to
the named new workshop/learning delivery. L-FR-020 and L-AC-017 remain binding:
LIC-01 and other LIC-02 concerns stay Open, preserve third-party rights and
decide template activation and personal acceptance separately. Today's source
delivery authority does not start this blocked intake.

**DE:** [Abgleich](../docs/maintenance/template-profile-alignment-2026-10-25.md),
[Profil](../docs/fuer-lernende/template-profil.md) und
[Lizenzabgrenzung](../docs/licensing.md) konkretisieren FR-013. Fork bleibt
Standard; Aktivierung ist eine spätere gesonderte Ownerentscheidung nach den
bestehenden Vorgängerabnahmen. Dieser Intake bleibt Blocked in der Reihe.

- **L-FR-020:** MIT nur für nachweislich eigene Inhalte anwenden; fremde
  Lizenzen/Attribution erhalten und LIC-01/02 vor Template-Aktivierung klären.
- **L-FR-021:** Fork, Template und Clone sowie getrennte Historien erklären;
  keine pauschalen Upstream-/Unrelated-History-Merges empfehlen. Persönliche
  Änderungen gegen origin reviewen; Referenzbeiträge aus geeignetem Fork.
- **L-FR-022:** Persönliche Erstübernahme muss Owner/CODEOWNERS, CI-Gates,
  Statistikbasis und Governance-Evidenz getrennt zuordnen. Kopierte Zustände
  und Freigaben sind Referenzkontext; keine automatischen Resets oder Resume-Läufe.
- **L-FR-023:** Template nur main, bewusst gewählte private Ausgangssichtbarkeit,
  persönliche Konfiguration und lokalen Selbstbau beschreiben. Sandbox, Level-0
  und leere Produktrepos trennen. Keine vorgezogene Aktivierung/Remote-Erstellung.
- **L-AC-017:** Rechte-/Attributionsmatrix verlinkt die Root-Lizenz und fremde
  Hinweise; ungeklärte Gruppen mit Owner/Follow-up/Trigger blockieren Aktivierung.
- **L-AC-018:** Isolierte Git-Fixtures zeigen verwandte Fork-Historie und
  unabhängige Template-Historie. Blindes Fast-forward scheitert bei letzterer;
  dokumentierter Versionsvergleich schützt persönliche Dateien und Daten.
- **L-AC-019:** Übernahme-Checkliste und CI-Vertrag lassen allgemeine Sicherheits-
  und Regressionstests aktiv; historische Proofs werden nicht zu persönlichen
  Erfolgen. Eigene Reviewer/Gates/Statistiken sind gesondert nachgewiesen oder Open.
- **L-AC-020:** Anleitung und Materialien DE/EN erklären main-only, Origin,
  Rechte, Selbstbau und Repo-Trennung. Bestehende Reihe bleibt unverändert;
  kein Template-Flag oder Testrepo ohne späteren ausdrücklichen Auftrag.

**EN:** The linked alignment/profile/license boundaries refine existing FR-013.
Fork stays default; activation is a later owner decision after predecessor
acceptance. This intake remains Blocked in its series.

- **L-FR-020:** Apply MIT only to demonstrably original work; preserve third-party
  rights/attribution and resolve LIC-01/02 before template activation.
- **L-FR-021:** Explain fork/template/clone and independent history; no blind
  upstream/unrelated-history merges. Personal PRs target origin, reference
  contributions use a suitable fork.
- **L-FR-022:** Personal handover must assign owners/CODEOWNERS, CI gates,
  statistics and evidence separately. Copied states/approvals are source context;
  no automatic reset or source-run resume.
- **L-FR-023:** Explain default-main-only template use, deliberate private
  starting visibility, personal config and local self-build. Separate sandbox,
  Level-0 and empty product repos. No premature activation/remote creation.
- **L-AC-017:** Rights matrix links root and third-party notices; unresolved
  groups have owner/follow-up/trigger and block activation.
- **L-AC-018:** Isolated Git fixtures demonstrate fork ancestry and unrelated
  template history; blind fast-forward fails for the latter. Documented
  comparison preserves personal files and data.
- **L-AC-019:** Handover/CI keep general security and regressions active;
  historical proofs grant no personal success. Personal owners/gates/statistics
  have distinct evidence or remain Open.
- **L-AC-020:** Equivalent DE/EN materials explain main-only, origin, rights,
  self-build and repo separation. Preserve lifecycle; no flag/test repo without
  a later explicit request.

## Quellenstand nach IR901–IR903 / Source State after IR901–IR903 — 2026-11-08

DE: Maßgeblich ist der [begrenzte Quellenabgleich](../docs/maintenance/intake-ir901-ir903-repair-2026-11-08.md).
Vorhandene Resolute-/Web-/Profilfunktionen sind zuerst zu bewerten, nicht
erneut einzuführen. Frühere Ausgangslagen und Statusangaben sind datierter
Authoring-Kontext. Assurance 0.1.8 bezeichnet den historischen Werkzeugstand;
am 8. November 2026 war 0.1.9 mit denselben Kontrollprüfzielen und strengeren
Risikometadaten. GSDB 3.4.4, Anforderungen, Grenzwerte, Plattformnachweise,
Unabhängigkeit und menschliche Entscheidungen bleiben verbindlich.
Dieser Abgleich übernimmt keine vollständige technische Abnahme, verändert
keinen Lifecycle und erteilt keine Implementierungs- oder Lieferfreigabe.

EN: The [bounded source alignment](../docs/maintenance/intake-ir901-ir903-repair-2026-11-08.md) governs current context.
Assess existing Resolute/Web/profile functionality before later work;
earlier current-state/status statements are dated authoring context.
Assurance 0.1.8 denotes the historical tool baseline; on 8 November 2026, 0.1.9 retained
control-check goals with stricter risk metadata. Preserve GSDB 3.4.4,
requirements, thresholds, platform evidence, independence and human decisions.
This alignment grants no complete technical acceptance, lifecycle change,
implementation or delivery authority.

## Prüfwerkzeug / Verification Tool — 2026-12-19

DE: Seit dem Profilabgleich gilt `constitution-fifteen-governance-presets` mit 15 Presets. Die früheren Angaben zu 14 Presets und Assurance 0.1.10 dokumentieren den Verlauf. Der Owner prüft das Profil zum Quartalsbeginn, jährlich am 3. Oktober und bei Profil- oder Quelländerungen. Ein Prüftermin löst keine Installation aus.

EN: The assigned profile is now `constitution-fifteen-governance-presets` with 15 presets. Earlier references to 14 presets and Assurance 0.1.10 document the history. The owner reviews the profile at the start of each quarter, every 3 October and whenever the profile or its sources change. Reviews do not trigger installation.

DE: Für einen später beauftragten Nachweis gilt das im [Preset-Manifest](../.specify/presets/secure-development-assurance-governance/preset.yml) gebundene Secure-Development-Assurance-Preset. Im hier geprüften Quellstand ist das Version 0.1.11. Die Stände 0.1.8 und 0.1.9 bleiben Teil der historischen Nachweiskette. Bei Versionswechsel die Nachweisbindung erneut prüfen. Kontroll-IDs, Schwellenwerte und menschliche Entscheidungen gelten weiter.

EN: A separately authorized verification uses the Secure Development Assurance preset pinned in the [preset manifest](../.specify/presets/secure-development-assurance-governance/preset.yml). The reviewed source pins version 0.1.11. Versions 0.1.8 and 0.1.9 remain part of the historical evidence. Recheck evidence bindings after a version change. Control IDs, thresholds and human decisions still apply.

<!-- intake-authoring:prompts -->
## Copy-Ready Spec Kit Prompts

<!-- spec-kit-command-id: speckit.specify -->
### Specify

```text
$speckit-specify Erstelle eine Spezifikation auf Grundlage von intakes/learner-fork-self-build-sandbox.md und den L-markierten Auswirkungen in docs/maintenance/intake-gsdb344-delta-2026-10-21.md. Beruecksichtige L-FR-016 bis L-FR-019 und L-AC-013 bis L-AC-016 sowie die aktualisierte GSDB-/Assurance-Baseline. Bewahre Fork/upstream, den Ausschluss fertiger Projekt-Images, die DE-first/EN-second-Lernendenbasis, WCAG 2.2 AA, Plattformneutralitaet und menschliche Stop-Grenzen. Beginne keine Implementierung und fuehre keine Commits, Pushes, Pull Requests, Merges oder Plattformaenderungen aus. Beruecksichtige den Dokumentations- und Versionsnachtrag vom 2026-10-25 sowie docs/maintenance/documentation-alignment-2026-10-25.md und docs/security/toolchain-followups-2026-10-25.md; offene Nachweise nicht als erledigt behandeln. Aktuellen Statusnachtrag docs/maintenance/sandbox-current-state-2026-10-25.md mit REV-001 bis REV-003 beruecksichtigen; technische und menschliche Nachweise nicht vorwegnehmen. Beruecksichtige docs/maintenance/maven-fallback-intake-alignment-2026-10-25.md; isolierte Downloadtests sind kein Image-Build oder neue Abnahme. Beruecksichtige docs/maintenance/template-profile-alignment-2026-10-25.md und die neuen Rechte-/Historiengrenzen; Fork bleibt Standard, Template ist nicht aktiviert, bestehende Lifecycle- und Startgates bleiben erhalten. Beruecksichtige docs/maintenance/closeout-rights-alignment-2026-10-25.md: Ownerrechte nur fuer die benannte Lernmaterial-Lieferung bestaetigt; LIC-01 und andere LIC-02-Betroffenheiten sowie saemtliche Startgates bleiben offen. Beruecksichtige docs/maintenance/closeout-review-remediation-2026-10-25.md: IR201/IR202 nur als nachreviewte Quellenkorrektur behandeln; Lifecycle und Startautoritaet bleiben unveraendert. Beruecksichtige docs/maintenance/usability-alignment-2026-10-27.md und die dort benannten drei Lernendenpfade: begrenzte Usability-Konkretisierung ohne Scope-Ausweitung, Schutzlockerung, Pilot-Ausfuehrung oder neue Startautoritaet; unabhaengiges Vollreview erforderlich.
Berücksichtige docs/maintenance/intake-ir901-ir903-repair-2026-11-08.md: vorhandene Umsetzung bewerten, die aktuelle Pin-Governance und das im Abschnitt Prüfwerkzeug gebundene Assurance-Preset (hier 0.1.11) berücksichtigen; Kontroll-IDs, Schwellen und menschliche Gates erhalten. Keine neue Start- oder Lieferautorität.
```

<!-- spec-kit-command-id: speckit.autonomous -->
### Autonomous

```text
$speckit-autonomous Fuehre erst nach erfolgreicher unabhaengiger Sandbox-Abnahme, aktuellem Review und gesonderter Startautoritaet den vollstaendigen Spec-Kit-Lauf fuer intakes/learner-fork-self-build-sandbox.md mit Delivery Authority LocalImplementation aus. Bewahre den L-bezogenen GSDB-3.4.4-Delta-Abgleich, den historischen Assurance-Nachweis zu 0.1.8, Fork/upstream und den Ausschluss fertiger Projekt-Images. Implementiere nur lokal, pruefe Lernenden-, A11Y-, Sicherheits-, Lieferketten- und Plattformanforderungen und stoppe vor Commit, Push, Pull Request, Merge oder Hosting-Aenderungen. Beruecksichtige den Dokumentations- und Versionsnachtrag vom 2026-10-25 sowie docs/maintenance/documentation-alignment-2026-10-25.md und docs/security/toolchain-followups-2026-10-25.md; offene Nachweise nicht als erledigt behandeln. Aktuellen Statusnachtrag docs/maintenance/sandbox-current-state-2026-10-25.md mit REV-001 bis REV-003 beruecksichtigen; technische und menschliche Nachweise nicht vorwegnehmen. Beruecksichtige docs/maintenance/maven-fallback-intake-alignment-2026-10-25.md; isolierte Downloadtests sind kein Image-Build oder neue Abnahme. Beruecksichtige docs/maintenance/template-profile-alignment-2026-10-25.md und die neuen Rechte-/Historiengrenzen; Fork bleibt Standard, Template ist nicht aktiviert, bestehende Lifecycle- und Startgates bleiben erhalten. Beruecksichtige docs/maintenance/closeout-rights-alignment-2026-10-25.md: Ownerrechte nur fuer die benannte Lernmaterial-Lieferung bestaetigt; LIC-01 und andere LIC-02-Betroffenheiten sowie saemtliche Startgates bleiben offen. Beruecksichtige docs/maintenance/closeout-review-remediation-2026-10-25.md: IR201/IR202 nur als nachreviewte Quellenkorrektur behandeln; Lifecycle und Startautoritaet bleiben unveraendert. Beruecksichtige docs/maintenance/usability-alignment-2026-10-27.md und die dort benannten drei Lernendenpfade: begrenzte Usability-Konkretisierung ohne Scope-Ausweitung, Schutzlockerung, Pilot-Ausfuehrung oder neue Startautoritaet; unabhaengiges Vollreview erforderlich.
Berücksichtige docs/maintenance/intake-ir901-ir903-repair-2026-11-08.md: vorhandene Umsetzung bewerten, die aktuelle Pin-Governance und das im Abschnitt Prüfwerkzeug gebundene Assurance-Preset (hier 0.1.11) berücksichtigen; Kontroll-IDs, Schwellen und menschliche Gates erhalten. Keine neue Start- oder Lieferautorität.
```

<!-- intake-authoring:end -->
