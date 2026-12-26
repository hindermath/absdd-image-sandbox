# Kontrollmatrix Feature 004 / Feature 004 control matrix

## 26.12.2026 · T053 · Mac C

DE: 50 eindeutige CL-IDs. G01 bis G10 haben der Reihe nach 3, 6, 3, 5, 7,
16, 5, 1, 2 und 2 Zuordnungen. Jede Zeile behält das gleich nummerierte
H-344- und AC-H-344-Paar. [Übergabe](handoff.md) und
[Prüfregister](checkpoints.md) unterscheiden Prüfstand und formale Abnahme.
Keine Zeile wird durch bloßes Vorhandensein einer Datei erfüllt.

EN: The 50 distinct CL IDs map to G01 through G10 in groups of 3, 6, 3, 5,
7, 16, 5, 1, 2 and 2. Each row keeps the matching H-344 and AC-H-344 pair.
The handoff and checkpoints distinguish observations from formal acceptance.
A file alone cannot close a control.

## Mac C · LP1–LP6 · 2026-12-23

DE: Die Zuordnung der 50 Kontroll-IDs zu G01–G10, H-344 und AC-H-344
bleibt bestehen. Die [Quellenprüfung](dependency-audit.md) hält die
Abweichung von FR-005 offen. Der Owner muss die geforderte Renovate-Nutzung
und den vorhandenen Update-Prozess abgleichen. Die [Agentenprüfung](agent-security-review.md)
belegt den Sollstand. Effektive Versionen, Rechte und Lizenzen bleiben offen.
Für G02–G05 und G10 ergänzt die [lokale Messung](secure-coding-review.md)
Prozess-, Datei-, Fehler- und Tastaturfälle. Für G07 stimmen alle neun
[Quellhashes](crypto-tls-inventory.md). Die Termine für G08 gelten weiter.
G01, G06 und G09 erhalten keine neue Freigabe. Die [Plattformübergabe](coverage-platform-handoff.md)
trennt die offenen technischen Prüfungen von Rollenentscheidungen.

EN: All 50 control IDs retain their G01–G10, H-344 and AC-H-344 mappings.
The source audit keeps the FR-005 discrepancy open. The owner must reconcile
the Renovate requirement with the current update process. The agent review
records intended versions. Effective versions, permissions and licences
remain open. Local process, file, failure and keyboard cases add evidence
for G02–G05 and G10. All nine G07 hashes match. G08 review dates remain
in force. No new approval applies to G01, G06 or G09. The handoff separates
pending technical checks from decisions by responsible roles.

## Mac C · T053 · 2026-12-20

DE: Die [Schlussmessung](secure-coding-review.md) ergänzt G02, G03, G04,
G05 und G10 um Prozess-, Pfad-, Abbruch- und Tastaturtests. Die neun
G07-Quellen stimmen. Die 50 Kontroll-IDs und ihre Zuordnung zu G01–G10,
H-344 und AC-H-344 bleiben unverändert. Die Prüftermine für G08 bleiben
bestehen. Kein Statuswechsel für G01, G06 oder G09. Die technischen
Belege bewirken keine Freigabe durch eine zuständige Rolle.

EN: The measurement adds process, path, cancellation and keyboard tests
for G02, G03, G04, G05 and G10. The nine G07 sources match. All 50 control
IDs retain their G01–G10, H-344 and AC-H-344 assignments. G08 review dates
stand. G01, G06 and G09 retain their status. No role approval is implied.

## Deutsch

**Stand:** 2026-10-31; Git-Ausgangsrevision `51757c98f6a872419be6b9ae4d33685fe0782b67`. Historische Quelle: [prioritized-gap-list.md](../2026-08-30-gsdb-baseline-assessment/prioritized-gap-list.md), 157 offene GAP-Einträge. Aktueller Delta-Umfang: [intake-gsdb344-delta-2026-10-21.md](../../../maintenance/intake-gsdb344-delta-2026-10-21.md), exakt 50 eindeutige CL-IDs. Die zugehörigen Anforderungen sind `H-344-NN` und `AC-H-344-NN` mit gleichem `NN` wie die Gruppe `GNN`. Die aktuelle Quellen- und Review-Autorität steht in [input-bindings.md](input-bindings.md).

Die historische Liste ist ein offener Ausgangsbefund, kein heutiger Wirksamkeitsnachweis. Die Delta-Disposition `UpdateRequired` oder `AlreadyCovered` beschreibt Anforderungen, nicht deren technische Erfüllung. Beide `N/A`-Zeilen bleiben `Not Assessed` und haben einen konkreten Neubewertungstrigger. Die übrigen 107 historischen GAPs sind außerhalb des 50-ID-Änderungsumfangs, bleiben offen und werden hier nicht neu bewertet.

| Gruppe | Aktuelle Beobachtung und Folge |
| --- | --- |
| G01 | Standardsbasis auf GSDB 3.4.4 aktualisiert; konkrete Kontrollwirksamkeit noch nicht bewertet. / Standards baseline updated; effectiveness not yet assessed. |
| G02 | [Q2/Q4](secure-coding-review.md) belegt 14 Python-Dateien. Shell-, UI- und Plattformabdeckung bleiben offen. / Python file targets met. Shell, UI and platform evidence is incomplete. |
| G03 | [Agentenreview](agent-security-review.md) bindet sechs Sollversionen und neue Update-Schalter; effektive Overrides, `UPD-V2-LOOP` und native Wirkung bleiben offen. / Six intended client versions and update controls are mapped; effective overrides, loops and native behavior remain open. |
| G04 | [Dependency Audit](dependency-audit.md) bindet Herkunft, Versionen, Installer und Prüfsummen; Syft/uv nutzen feste Digests. Paketlizenzen, OpenSSF Scorecard und finales Image bleiben offen. H-344-04/AC-H-344-04 ist nicht pauschal erfüllt. / Provenance and fixed digests are mapped; rights, Scorecards and final image remain open. |
| G05 | Audit-Stopps und Retention sind synthetisch geprüft. Der Laufzeitnachweis fehlt. / Audit stops and retention have synthetic tests. Runtime proof is pending. |
| G06 | Produkt-, Rollen- und Rechtsanwendbarkeit benötigt qualifizierten menschlichen Review. / Product, role and legal applicability need qualified human review. |
| G07 | `gpg --assert-signer` bindet den Swift-Fingerprint im Quellstand; [Krypto-/TLS-Inventar](crypto-tls-inventory.md) dokumentiert Transport, Restgrenzen und Reviewfragen. Native Wirkung und H-344-07/AC-H-344-07 bleiben offen. / Swift's signer is source-bound; transport, residuals and review remain open. |
| G08 | [Alle 15 Presets](preset-assurance-review.md) und vier Vorlagenketten sind geprüft. G004-11 bleibt bis zur fachlichen Prüfung offen. / All 15 presets and four template chains were checked. G004-11 awaits context-specific review. |
| G09 | Cloud-/Registry-Anwendbarkeit und C3A/C5-Entscheidung offen. / Cloud/registry applicability and C3A/C5 decision open. |
| G10 | [SAMM v2](samm-assessment.md) dokumentiert Verbesserungen und Schulungsangebot. T065/T066 und Dokumentationsprüfung offen. / Bounded improvements and training offer recorded. T065/T066 and documentation review remain open. |

Der Codex-Security-Scan prüfte Quellcode nur teilweise und ist kein Abschlussbeleg. Seine Scan-ID ist `4af7bffe-c319-4f8a-86b1-3a3623e50c5e`; der Bericht liegt in der lokalen Codex-Security-Ablage. Vor einer positiven Disposition je Kontrolle sind aktuelle Tests, Versions-/Plattformgrenzen und erforderliche menschliche Entscheidungen einzeln zu prüfen.

### T053 · 2026-12-19

DE: Für jede Gruppe G01 bis G10 gilt die gleiche Endnummer für H-344 und
AC-H-344. Die Tabelle darunter bindet die einzelnen Kontroll-IDs. G01, G02,
G03, G04, G05, G07 und G08 haben technische Teilnachweise. G06 und G09
brauchen eine qualifizierte Entscheidung. Bei G10 fehlen Nutzertests.
Der Maintainer legt die offenen Nachweise vor der jeweiligen Abnahme dem
unabhängigen Review vor. Keine Sammelfreigabe.

EN: Each group G01 through G10 shares its numeric suffix with H-344 and
AC-H-344. The table below maps individual controls. G01, G02, G03, G04,
G05, G07 and G08 have partial technical evidence. G06 and G09 require
qualified decisions. G10 lacks user tests. The maintainer submits remaining
evidence for independent review before each acceptance. No blanket approval.

## 50 Delta-Kontrollen / Fifty delta controls

| CL-ID | Historischer GAP / Priorität | Gruppe / H / AC-H | Delta-Disposition | Aktuelle Umsetzung | Historischer Owner / menschliche Rolle | Delta-Begründung / Rationale |
| --- | --- | --- | --- | --- | --- | --- |
| CL-01-08 | GAP-008 / P1 | G10; H-344-10 / AC-H-344-10 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | [SAMM v2](samm-assessment.md) beschreibt Iststand, Ziele und Schulungsangebot. Bewertung und Teilnahme offen. / Current practice, targets and training offer recorded. Assessment and attendance remain open. |
| CL-07-03 | GAP-077 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Annex-IV-Screening an zustaendige Rollenentscheidung binden, keine Zertifizierung erfinden. / Bind Annex IV screening to responsible role decisions, no invented certification. |
| CL-07-12 | GAP-086 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Rechtsbezogenes N/A braucht Scope und Gegenpruefung. / Legal N/A needs scope and counter-review. |
| CL-08-12 | GAP-098 / P1 | G02; H-344-02 / AC-H-344-02 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Sicherheitskritische Skripte und CLI-Schnittstellen brauchen positive/negative Tests und messbare Abdeckung. / Critical scripts and CLI interfaces need positive/negative tests and measurable coverage. |
| CL-08-10 | GAP-096 / P1 | G02; H-344-02 / AC-H-344-02 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Mount-/Dateigrenzen, Links und Netzwerkziele konkret pruefen. / Check mount/path boundaries, links and network destinations. |
| CL-08-13 | GAP-099 / P1 | G02; H-344-02 / AC-H-344-02 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Speichersichere Sprachen ersetzen kein sprachbezogenes Review. / Memory-safe languages do not replace language-specific review. |
| CL-08-02 | GAP-088 / P1 | G02; H-344-02 / AC-H-344-02 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Prozessargumente strukturiert behandeln; keine neue SQL-/Webanwendung. / Use structured process arguments; no new SQL/web application. |
| CL-08-06 | GAP-092 / P1 | G07; H-344-07 / AC-H-344-07 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Vorhandene Kryptonutzung und abweichende Rotationsaussagen explizit einordnen. / Classify existing crypto use and conflicting rotation statements explicitly. |
| CL-08-03 | GAP-089 / P1 | G02; H-344-02 / AC-H-344-02 | N/A | N/A; Not Assessed | Repository Maintainer | Keine eigene Authentifizierungsimplementierung im Sandbox-Produkt; installierte CLI-Anmeldung bleibt G03. Bei eigenem Login neu bewerten. / No first-party sandbox authentication implementation; installed CLI sign-in remains G03. Reassess if a login is added. |
| CL-09-12 | GAP-111 / P1 | G10; H-344-10 / AC-H-344-10 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | KI-Kompetenz und lokale Schulungsregeln ohne erfundene HR-/Teilnahmenachweise einordnen. / Classify AI literacy and local training rules without invented HR/attendance evidence. |
| CL-09-01 | GAP-100 / P1 | G03; H-344-03 / AC-H-344-03 | UpdateRequired | Applicable; Not Assessed | CISO/ISB/KIB | Tarifnamen belegen keinen Trainingsausschluss oder Null-Aufbewahrung. / Plan names do not prove training exclusion or zero retention. |
| CL-09-11 | GAP-110 / P1 | G03; H-344-03 / AC-H-344-03 | UpdateRequired | Applicable; Not Assessed | CISO/ISB/KIB | Ignore-Dateien sind keine allgemeine Zugriffssperre. / Ignore files are not a general access barrier. |
| CL-09-06 | GAP-105 / P1 | G04; H-344-04 / AC-H-344-04 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | KI-Vorschlaege nach Herkunft und Rechten pruefen; unklare Rechte eskalieren. / Review AI suggestions for provenance and rights; escalate unclear rights. |
| CL-09-05 | GAP-104 / P1 | G04; H-344-04 / AC-H-344-04 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Registry, Maintainer, Version und Installationsskripte nachvollziehen. / Trace registry, maintainer, version and install scripts. |
| CL-09-16 | GAP-115 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Reine Werkzeugnutzung ist kein pauschales regulatorisches N/A. / Tool-only use is not blanket regulatory N/A. |
| CL-09-13 | GAP-112 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Datenbezogene Aufbewahrung statt pauschaler Agentenlog-Frist. / Data-specific retention instead of a blanket agent-log period. |
| CL-10-12 | GAP-128 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Platform Owner/Admin | Dieselbe Audit-Anforderung gemeinsam nachweisen, nicht doppelt schliessen. / Share the same audit evidence without duplicate closure claims. |
| CL-11-06 | GAP-139 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | DSB-Stellungnahme nur soweit benannt/anwendbar; menschliche Entscheidung offen halten. / DPO opinion where designated/applicable; retain human decision boundary. |
| CL-11-07 | GAP-140 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | Konsultation und zusaetzliche lokale Freigaberegel nicht verwechseln. / Distinguish consultation from an additional local approval rule. |
| CL-11-11 | GAP-144 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | Metadaten und Agentenzustand brauchen datenbezogenen Rechteprozess, kein neues Portal. / Metadata and agent state need a scoped rights process, not a new portal. |
| CL-11-12 | GAP-145 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | Jaehrliche Review-Regel als lokal markieren, Anlassreview erhalten. / Mark annual review as local and retain event-driven review. |
| CL-11-08 | GAP-141 / P1 | G05; H-344-05 / AC-H-344-05 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | RoPA-Rollen/Ausnahmen pruefen; externe Registereintraege bleiben menschlich. / Review RoPA roles/exceptions; external register entries remain human-owned. |
| CL-07-06 | GAP-080 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Konformitaetspfad erst nach Produkt-/Rollenentscheidung. / Conformity route follows product/role determination. |
| CL-07-01 | GAP-075 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | FOSS, Marktbereitstellung und Bestandsprodukt separat screenen. / Screen FOSS, market availability and existing products separately. |
| CL-07-07 | GAP-081 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | CE-/Erklaerungspflicht nicht aus oeffentlichem Repository ableiten. / Do not infer CE/declaration duties from a public repository. |
| CL-07-11 | GAP-085 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Lieferantenrollen und lokale Vertragsklauseln getrennt behandeln. / Separate supplier roles and local contractual rules. |
| CL-01-03 | GAP-003 / P1 | G04; H-344-04 / AC-H-344-04 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | SBOM erhalten; Quell-Selbstbau statt Registry-Publikation als begrenzten Lieferweg bewerten. / Preserve SBOM; assess source self-build instead of registry publication as the bounded distribution route. |
| CL-01-01 | GAP-001 / P1 | G01; H-344-01 / AC-H-344-01 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Veroeffentlichte SSDF-Fassung von Entwurf unterscheiden und Pruefzuordnung korrigieren. / Distinguish published SSDF from draft and correct check mapping. |
| CL-01-12 | GAP-012 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Produkt, Werkzeugbetrieb und Organisation mit Datum/Rolle getrennt bewerten. / Separate product, tool operation and organisation by date/role. |
| CL-01-10 | GAP-010 / P1 | G01; H-344-01 / AC-H-344-01 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | OWASP-Ausgaben und Kontrollnamen statt vermischter Nummern binden. / Bind OWASP editions and control names, not mixed numbering. |
| CL-01-11 | GAP-011 / P1 | G01; H-344-01 / AC-H-344-01 | UpdateRequired | Applicable; Not Assessed | Privacy/Legal Review | Anwendbarkeit und Erfuellung als zwei unabhaengige Felder fuehren. / Track applicability and fulfillment as independent fields. |
| CL-02-02 | GAP-014 / P1 | G02; H-344-02 / AC-H-344-02 | AlreadyCovered | Applicable; Not Assessed | Repository Maintainer | Mehrschichtige Haertung in H-Scope und minimalen Rechten bereits gefordert; Beispiele sind kein neuer Kubernetes-/Cloud-Auftrag. / Layered hardening and minimal privileges already required; examples do not mandate Kubernetes/cloud additions. |
| CL-02-13 | GAP-025 / P1 | G09; H-344-09 / AC-H-344-09 | UpdateRequired | Open; Not Assessed | Repository Maintainer | Cloud-Nutzung auf C5-Scope screenen, kein Testat behaupten. / Screen cloud use for C5 scope; claim no attestation. |
| CL-02-12 | GAP-024 / P1 | G09; H-344-09 / AC-H-344-09 | UpdateRequired | Open; Not Assessed | Repository Maintainer | Registry-/Hosting-Abhaengigkeiten und Toolchain-Ausnahme begruenden. / Explain registry/hosting dependencies and toolchain exemption. |
| CL-03-10 | GAP-035 / P1 | G07; H-344-07 / AC-H-344-07 | UpdateRequired | Applicable; Not Assessed | Platform Owner/Admin | Schluesseltypen und oeffentliche TLS-Zertifikate getrennt einordnen; keine Rotation ausfuehren. / Separate key types and public TLS certificates; do not rotate. |
| CL-03-02 | GAP-027 / P1 | G07; H-344-07 / AC-H-344-07 | N/A | N/A; Not Assessed | Repository Maintainer | Keine eigene RSA-/ECDH-Implementierung oder Schluesselerzeugung; vorhandene TLS-/Signaturabhaengigkeiten bleiben G07. Bei eigener Kryptofunktion neu bewerten. / No first-party RSA/ECDH implementation or key generation; existing TLS/signature dependencies remain G07. Reassess if first-party crypto is added. |
| CL-12-12 | GAP-157 / P1 | G08; H-344-08 / AC-H-344-08 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Profil 14 und quartals-/anlassbezogene Gesamtpruefung explizit aufnehmen. / Explicitly require profile 14 and quarterly/event-driven complete review. |
| CL-03-07 | GAP-032 / P1 | G07; H-344-07 / AC-H-344-07 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Vorhandene ausgehende TLS-Nutzung pruefen; kein oeffentlicher Sandbox-Webdienst vorausgesetzt. / Review existing outbound TLS use; do not assume a public sandbox web service. |
| CL-05-13 | GAP-063 / P1 | G04; H-344-04 / AC-H-344-04 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Eingebettetes Modell/Dienst von installiertem Agentenwerkzeug unterscheiden; bedingtes SBOM-Mapping. / Distinguish embedded model/service from installed agent tooling; conditional SBOM mapping. |
| CL-05-11 | GAP-061 / P1 | G04; H-344-04 / AC-H-344-04 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Lizenzfassung und konkrete Weitergabe statt pauschaler Copyleft-Verbote. / Exact licence and distribution instead of blanket copyleft bans. |
| CL-06-07 | GAP-070 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Anwendbare Meldeketten getrennt vorbereiten, keine Meldung ausloesen. / Prepare separate applicable reporting chains; submit no report. |
| CL-06-09 | GAP-072 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Repository Maintainer | Support-/Updateanforderungen nach Rolle bewerten; keine erfundene LTS-Zusage. / Assess support/update duties by role; invent no LTS promise. |
| CL-07-02 | GAP-076 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Produktklassen nicht aus Beispieltabellen ableiten. / Do not infer product class from example tables. |
| CL-07-10 | GAP-084 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Support, Updateverfuegbarkeit und Aufbewahrung getrennt behandeln. / Separate support, update availability and retention. |
| CL-07-04 | GAP-078 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Risikobasiertes Anhang-I-Mapping benoetigt eigene Evidenz, nicht nur Scan. / Risk-based Annex I mapping requires evidence, not just a scan. |
| CL-07-05 | GAP-079 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Schwachstellenbehandlung und lokale Werkzeugregeln von Rechtsanforderung trennen. / Separate vulnerability handling and local tools from legal requirements. |
| CL-07-08 | GAP-082 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Technische Dokumentation ist nicht mit persoenlichen Agentenlogs gleichzusetzen. / Technical documentation is not personal agent logs. |
| CL-07-09 | GAP-083 / P1 | G06; H-344-06 / AC-H-344-06 | UpdateRequired | Open; Not Assessed | Privacy/Legal Review | Rollen, Meldeausloeser und Fristen nur nach zustaendiger Anwendbarkeitspruefung. / Reporting roles, triggers and periods follow responsible applicability review. |
| CL-03-14 | GAP-039 / P1 | G07; H-344-07 / AC-H-344-07 | UpdateRequired | Applicable; Not Assessed | Repository Maintainer | Krypto-Abhaengigkeiten und Migrationsbedarf dokumentieren, keine neue Krypto bauen. / Record crypto dependencies and migration needs; build no new crypto. |
| CL-12-05 | GAP-150 / P1 | G03; H-344-03 / AC-H-344-03 | UpdateRequired | Applicable; Not Assessed | CISO/ISB/KIB | Inventar, Auto-Update und genehmigte Nutzung von providerfreiem Image trennen. / Separate inventory, auto-update and approved use from a provider-free image. |

## Weitere 107 GAPs / Other 107 gaps

DE: Diese historischen Einträge bleiben in der verlinkten priorisierten Liste unverändert `Open`. Feature 004 zieht daraus keine neue technische Bewertung oder pauschale Schließung. Ihre CL-IDs sind nicht Teil der obigen 50er-Partition. Eine spätere Selbstprüfung kann sie nur mit neuem, gebundenem Nachweis und zuständiger Entscheidung bewerten.

EN: The other 107 historical entries remain `Open` in the linked source. Feature 004 does not reassess or close them. Their control IDs are outside this 50-row delta partition. A later self-review needs current bound evidence and the responsible decision for each.

## Status- und Reviewgrenze / Status and review boundary

DE: Für jede Zeile gelten Anwendbarkeit (`Applicable`, `N/A`, `Open`) und Umsetzung (`Fulfilled`, `Partly Fulfilled`, `Not Fulfilled`, `Not Assessed`) getrennt. Hier ist keine technische Kontrolle als erfüllt bewertet. G06/G09 und historische Human-only-Rollen bleiben bei zuständigem Review offen. Eigentümer der technischen Folgearbeit ist der Repository Maintainer; unabhängiger Security Review prüft die abschließende Zuordnung. Bei Quell-, Code-, Image- oder Rollenänderung aktualisieren die zugehörigen Feature-Nachweise diese Matrix, ohne historische GAP-Quellen umzuschreiben.

EN: Applicability and implementation are separate fields. This initial matrix claims no fulfilled technical control. G06/G09 and historical human-only roles remain open for responsible review. The Repository Maintainer owns technical follow-up; independent Security Review assesses the final mapping. Source, code, image or role changes require refreshed feature evidence, without rewriting the historical gaps.
