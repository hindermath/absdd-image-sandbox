# Unabhängige Prüfung der Sandbox-Reihe / Independent sandbox series review

**Ready · Series · learner-a11y-bilingual-series · 2026-12-23T22:59:20Z**

## Entscheidung und Halt / Decision and stop

DE: Alle fünf Lastenhefte sind als Reihe inhaltlich bereit. Geprüft hat
eine separate Codex-Prüfinstanz ohne Anteil an der Erstellung der vorgelegten
Fassung. Es gibt keine Befunde (Critical 0, High 0, Medium 0, Low 0), keine
offenen Rückfragen und keine angenommenen Risiken. Der Auftrag endet hier.
Alle Folgearbeiten erfordern eine neue ausdrückliche Entscheidung.

EN: All five requirements documents are ready as a series. A separate Codex
reviewer who did not author this revision performed the review. There are
no findings (Critical 0, High 0, Medium 0, Low 0), no outstanding questions
and no accepted risks. Stop here. Any further work requires a new explicit
decision.

- [Auftrag / Request](../intake-review-requests/sandbox-development-lifecycle.json)
  `b06c4979-63cd-40ce-8b9e-8ebe618ea4d5`
- [Ergebnis / Result](../intake-review-results/sandbox-development-lifecycle.json)
  · Schema 1.1 · Intake Review 0.2.9 · 5 Ziele / targets · 0 Workers
- Basisstand / Base commit `1aec1005568697fa720a5a505218f6446b1b589b`
- SHA-256 [Auftrag / request](../intake-review-requests/sandbox-development-lifecycle.json)
  `6456675ba02412bb9b2e78f8e4631a9be4b7f3853a33b90dd793412e4a6c388a`

DE: Dieses Vollreview ersetzt das [archivierte Ergebnis](../intake-review-archive/5b82cdb3-237f-5d68-8a1c-7f5e70207f8e/318fda04-fa67-46eb-af99-b495d861f8d6/result.json)
`5b82cdb3-237f-5d68-8a1c-7f5e70207f8e`. Ausschlaggebend sind die
eingefrorenen Dateien mit den folgenden Prüfsummen. Der Basisstand allein
beschreibt die lokalen Änderungen nicht vollständig.

EN: This full review supersedes the [archived result](../intake-review-archive/5b82cdb3-237f-5d68-8a1c-7f5e70207f8e/318fda04-fa67-46eb-af99-b495d861f8d6/result.json)
identified above. The following hashes identify the frozen files including
local changes beyond the base commit.

| Ziel / Target | Status | SHA-256 nach Normalisierung / Normalized SHA-256 |
|---|---|---|
| [Bestandsprüfung / Assessment](../../specs/intake-authoring-archive/ec50344b-6a7b-45bf-b67c-a67f24f56c01/9d9fce68-15cc-490c-afe0-16b98eda8a54/Lastenheft_GSDB-Spec-Kit-Intensivpruefung.md) | Completed | `9b1963a5cc1e4f074e8fc918455f0285a0e1138334451523bd957ff21e72026a` |
| [Härtung / Hardening](../../Lastenheft_Secure-Development-Container-Hardening.md) | Eligible | `54e2b19230e464e61055d114b5bca07a72e9fd240745448af6fd5e6eef35ed27` |
| [Update](../../Lastenheft_Sandbox-Feature-Update-Ubuntu2604-OpenCode-Web-MSL.md) | Blocked | `af97a5d8ddeeb36b39d9c95d900b3075cb4b77ee88a0869dc356a0e39971e4ac` |
| [Abnahme / Acceptance](../../Lastenheft_Sandbox-Secure-Development-Selbstpruefung.md) | Blocked | `59077e362cf3db9e3f6284fd1e1acd98c2260649f0e2d7ddaf17476d46980ca7` |
| [Selbstbau / Self-build](../../intakes/learner-fork-self-build-sandbox.md) | Blocked | `154e27ca0e2d5742aae87bf82f6fbaaa002380a672ebd93ac29cb1533d500f77` |

## Übergaben und Prüfbarkeit / Handoffs and testability

### Deutsch

1. **Bestandsprüfung.** Die archivierte Wurzel behandelt zwölf Checklisten
   der generischen Secure-Development-Basis (GSDB). Die [Entscheidung vom
   30. August](../../docs/security/secure-development/2026-08-30-gsdb-baseline-assessment/acceptance-decision.md)
   bindet die priorisierte Lückenliste für die Härtung. Die alten
   Starttexte und der damalige Sprachumfang sind historische Quellen.
   Die Entscheidung schließt keine Lücke und erlaubt keine Wiederaufnahme.
2. **Härtung.** Nur die Härtung ist nächster Kandidat (`Eligible`).
   H-344-01 bis -10 verbinden die [50 Änderungen](../../docs/maintenance/intake-gsdb344-delta-2026-10-21.md)
   der GSDB 3.4.4 mit zehn Gruppen und messbaren Kriterien. Bei 157
   Kontroll-IDs bleiben 107 außerhalb dieses Deltas. Die Abdeckung von
   85 % der sicherheitskritischen Zweige und 80 % der dokumentierten
   öffentlichen Schnittstellen und kritischen Bedienabläufe ist zu belegen.
   Herkunft, Komponentenliste (SBOM), Rechte, Vertrauensgrenzen,
   Datenschutz und offene Fachentscheidungen haben getrennte Nachweise.
3. **Update.** Die Härtung ist Voraussetzung. #101 liefert die Basis
   Ubuntu 26.04, #102 den geschützten Webdienst und #104 sieben
   Werkzeugprofile. FU-001 bis -023 und FA-001 bis -012 verlangen eine
   gemeinsame Endprüfung. Das einzige SDK ist .NET 11, die gemeinsamen
   Laufzeiten haben die Hauptversionen 10 und 11. Die sechs Sprachen
   gelten für `all`. In Einzelprofilen ist die Werkzeugauswahl auch
   negativ zu prüfen. Die vier Pflichtagenten und das zusätzlich
   installierte Gemini bleiben unterscheidbar. Bestehende Funktionen
   und frühere Berichte geben keine neue Abnahme vor.
4. **Unabhängige Abnahme.** Härtung und Update sind beide direkte
   Vorgänger. A-344 und A-FU verlangen dieselbe finale Quellrevision
   und je Profil und Architektur die passende Image-ID. Prüfende dürfen
   den geprüften Teil nicht selbst umgesetzt haben. Übernommene Belege
   brauchen Herkunft und Begründung. Wiederholungen weisen Soll, Ist und
   Befehl aus. Offene oder fehlgeschlagene anwendbare Prüfungen sperren
   den Abschluss. Befunde gehen zurück an die Härtung.
5. **Selbstbau.** Erst die erfolgreiche Abnahme erfüllt die letzte
   Voraussetzung. FR-001 bis -015 und L-FR-016 bis -023 führen vom
   eigenen Fork oder der institutionellen Kopie zum lokalen Bau, zur
   Werkzeugprüfung, SBOM und sicheren Aktualisierung. Die Lernenden
   schreiben nach `origin` und prüfen Änderungen aus `upstream`.
   Kein allgemeiner GitHub-Zwang und kein fertiges Projekt-Image.
   Das optionale Template bleibt getrennt und inaktiv. Rechte,
   eigene Historie und persönliche Freigaben sind erneut zu prüfen.

### English

1. **Assessment.** The archived root covers twelve Generic Secure
   Development Baseline (GSDB) checklists. The [30 August decision](../../docs/security/secure-development/2026-08-30-gsdb-baseline-assessment/acceptance-decision.md)
   makes the prioritized gap list binding for hardening. The earlier
   prompts and language coverage are historical. The decision closes
   no gap and grants no permission to resume.
2. **Hardening.** Only hardening is the next candidate (`Eligible`).
   H-344-01 through -10 map the [50 changes](../../docs/maintenance/intake-gsdb344-delta-2026-10-21.md)
   in GSDB 3.4.4 to ten groups and measurable checks. Of 157 control IDs,
   107 are outside this delta. Evidence must cover 85% of critical
   branches and 80% of documented public interfaces and critical user
   flows. Provenance, software bill of materials (SBOM), rights, trust
   boundaries, privacy and outstanding human decisions need distinct records.
3. **Update.** Hardening comes first. #101 provides Ubuntu 26.04, #102
   the protected web service and #104 seven tool profiles. FU-001 through
   -023 and FA-001 through -012 require joint final verification.
   .NET 11 is the sole SDK with shared runtimes at majors 10 and 11.
   The six languages apply to `all`. Focused profiles also need negative
   tool checks. The four required agents remain distinct from the additional
   Gemini installation. Existing functions and earlier reports grant no
   fresh acceptance.
4. **Independent acceptance.** Both hardening and update are direct
   predecessors. A-344 and A-FU require the same final source revision
   and matching image ID for each profile and architecture. Reviewers
   cannot accept their own implementation. Reuse requires provenance
   and justification. Repeated checks record expected and observed results
   and commands. Open or failed applicable checks block closure. Return
   defects to hardening.
5. **Self-build.** Successful acceptance is the final prerequisite.
   FR-001 through -015 and L-FR-016 through -023 take learners from a
   fork or institutional copy through local build, tool checks, SBOM
   and safe updates. Learners write to `origin` and review updates from
   `upstream`. No universal GitHub requirement or ready-made project image.
   The optional template stays separate and inactive. Recheck rights,
   independent history and personal approvals.

## Zugangsentscheidung und Nachweise / Access decision and evidence

DE: Die [Entscheidung vom 23. Dezember](../../docs/architecture/004-container-hardening-followup/context-and-decisions.md)
gilt in Härtung, Abnahme und Selbstbau. OpenCode Web im lokalen Browser
ist der einzige grafische Zugang. Die lokale Podman-Kommandozeile dient
Betrieb und Wartung. Die textbasierten Clients aus FU-010 und der interne
Transport zur virtuellen Maschine bleiben getrennt. Weder SSH-Anmeldung
am Container noch Editorverbindung oder Weitergabe von Host-Anmeldungen,
Schlüsselagenten oder Grafiksitzungen sind zulässig. Die Trennung muss
vor Zugriff greifen. Bei unerwarteter Weiterleitung anhalten und melden.

[Q5](../004-container-hardening-followup/quickstart.md) trennt die Verwaltung
ohne veröffentlichte Hostports vom gesondert freizugebenden Browsertest.
Pro Plattform und Profil sind Bindung an Host und gegebenenfalls VM,
Anmeldepflicht und eine beobachtete Aktion mit Testdaten erforderlich.
FU-007 bis -011 und FA-005/006 ergänzen lokale Bindung an
`127.0.0.1:5199`, Fehlanmeldung, zeitlich begrenzte Wiederholungen und
Projektzuordnung. Ein interner Diensttest genügt nicht. Nur erlaubte
Metadaten exportieren, `session_coverage=not-exported` bewahren.
Keine Datenbankinhalte oder Zugangsdaten protokollieren. AC-004 trennt
den Einstieg ohne KI-Konto vom genehmigten Webzugang und verweist bei
fehlender Freigabe an die Lernbegleitung.

EN: The [23 December decision](../../docs/architecture/004-container-hardening-followup/context-and-decisions.md)
applies to hardening, acceptance and self-build. OpenCode Web in the
local browser is the sole graphical interface. The local Podman command
line supports operations and maintenance. FU-010 text clients and internal
virtual machine transport are distinct. Exclude container SSH logins,
editor attachment and forwarding of host credentials, key agents or display
sessions. Isolation must hold before access. Stop and report unexpected
forwarding.

[Q5](../004-container-hardening-followup/quickstart.md) separates management
without published host ports from a separately authorized browser test.
Each platform and profile needs host and applicable VM binding checks,
mandatory authentication and an observed action using test data.
FU-007 through -011 and FA-005/006 add local binding to
`127.0.0.1:5199`, invalid login checks, bounded retries and project mapping.
An internal service check alone is insufficient. Export only permitted
metadata and retain `session_coverage=not-exported`. Never log database
contents or credentials. AC-004 separates first use without an AI account from
approved web access and refers learners to their instructor if approval
is missing.

## Prüfumfang und Grenzen / Scope and limits

DE: [Konfiguration](../../requirements/intake-governance-config.json) 2.0,
[Index](../../Pflichtenheft.md), [Reihenfolge](../../Lastenheft_Abarbeitungsreihenfolge.md)
und [Manifest](../intake-series/sandbox-development-lifecycle/manifest.json)
stimmen überein. Vier Rollen, sechs Sammlungen, `de-DE`, Profil `de` und
ein begrenzter Altpfad für den Selbstbau sind zugeordnet. Von sechs aktiven
Dateien gehören vier zur Reihe. Die archivierte Wurzel ergänzt sie.
Alle fünf Abhängigkeiten zeigen vorwärts. Die Textfolge erklärt auch ohne
Diagramm alle Zustände und Entscheidungen.

Die aktiven Anforderungen sprechen die vier IT-Ausbildungsberufe ab dem
ersten Jahr an. Begriffshilfen und deutsche sowie englische Anforderungen
führen ohne Spec-Kit-Vorkenntnisse zu überprüfbaren Lernzielen.
Die vorbereiteten Aufträge wahren die Stufengrenzen. `LocalImplementation`
begrenzt spätere Arbeit auf lokale Umsetzung. Kein automatischer Start,
Commit, Push, Merge, Rollout oder Wechsel von Plattformregeln.

Geprüft wurden alle fünf Herkunftsnachweise, der [Seriennachweis](../intake-series/sandbox-development-lifecycle/receipt.json),
316 lokale Quellenbindungen, drei historische Textauszüge und 54 lokale
Linkziele. Die 15 Presets enthalten Assurance 0.1.11. Frühere Versionen
und der [dokumentierte Feldunterschied im Vorgänger](../intake-authoring-operations/318fda04-fa67-46eb-af99-b495d861f8d6/proposal.json)
bleiben historische Angaben. Im neuen Vorschlag stimmen beide Prüffelder
überein. Keine offensichtlichen Geheimnisse oder unnötigen persönlichen
Angaben in den fünf Texten. Keine Netz-, Laufzeit- oder Browserprüfung.
Native AMD64- und ARM64-Nachweise, Windows, WSL2, macOS, Barrierefreiheit
nach WCAG 2.2 AA und menschliche Entscheidungen bleiben gesondert zu prüfen.

EN: [Configuration](../../requirements/intake-governance-config.json) 2.0,
[index](../../Pflichtenheft.md), [order](../../Lastenheft_Abarbeitungsreihenfolge.md)
and [manifest](../intake-series/sandbox-development-lifecycle/manifest.json)
agree. Four roles, six collections, `de-DE`, profile `de` and one bounded
legacy self-build path are mapped. Four of six active files belong to the
series alongside the archived root. All five dependencies point forward.
Text explains the states and decisions independently of the diagram.

Active requirements cover all four IT occupations from year one.
Glossaries and German and English requirements guide learners toward
testable objectives without prior Spec Kit knowledge. Prepared prompts
respect stage boundaries. `LocalImplementation` limits future work to
local changes. No automatic start, commit, push, merge, rollout or change
to platform rules.

Checks covered five authoring receipts, the [series receipt](../intake-series/sandbox-development-lifecycle/receipt.json),
316 local source bindings, three historical text snapshots and 54 local link
targets. The 15 presets include Assurance 0.1.11. Earlier versions and the
[documented predecessor field difference](../intake-authoring-operations/318fda04-fa67-46eb-af99-b495d861f8d6/proposal.json)
remain historical. Both hash fields in the new proposal agree. No apparent
secrets or unnecessary personal data in the five documents. No network,
runtime or browser tests. Native AMD64 and ARM64 evidence, Windows, WSL2,
macOS, WCAG 2.2 AA accessibility and human decisions require separate review.
