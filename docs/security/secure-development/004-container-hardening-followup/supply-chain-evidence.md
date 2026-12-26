# Lieferkettennachweise und Rechte / Supply-chain evidence and rights

## 26.12.2026 · T063/T064 · Open

DE: Für den neuen Prüfaufbau sind keine weiteren Scans beauftragt.
Es gibt keine neue Software-Stückliste (SBOM) und keine aktuelle Bewertung
der Critical-/High-Einträge für einen neuen Kandidaten. Das frühere Image
`6f27f5b52468` und seine 357 gruppierten Treffer sind historisch.
Eine geänderte Paketversion allein belegt keine Behebung im neuen Image.
Vor Freigabe müssen Maintainer und Security Review die Nachweise genau
an die [Image- und Eingabeidentität](platform-macos.md) binden.
Bis dahin ist die Zahl kritischer Treffer unbekannt.

EN: No additional scans are authorised for this run. There is no new
software bill of materials (SBOM) or current Critical/High disposition
for a new candidate. Image `6f27f5b52468` and its 357 grouped matches are
historical. A version change alone cannot establish remediation in another
image. Before release, maintainers and Security Review must bind evidence
to the exact image and input identity. The critical count is unknown.

## LP7 · Abhängigkeiten nach der Korrektur / Dependency changes · 24.12.2026

DE: Die [Gruppenzuordnung](lp7-dependency-groups.json) ordnet alle 357 Einträge
des [bisherigen Registers](lp7-candidate-vulnerabilities.json) genau einmal zu.
Die Spalten C und H zählen Critical- und High-Treffer des alten Linux/ARM64-Images
`6f27f5b52468`. Sie geben keine Zahl ausnutzbarer Fehler an. Das
[Dockerfile](../../../../Dockerfile) beschreibt den nächsten Build. Es gibt
kein neues Gesamtimage, keine neue Prüfung auf Schwachstellen und keine
Risikoannahme. Die alten Ergebnisse gelten weiter für das alte Image.

EN: The group map assigns each of the 357 original entries exactly once.
C and H count Critical and High matches for the old Linux/ARM64 image
`6f27f5b52468`. They do not measure exploitability. The Dockerfile describes
the next build. No new full image, vulnerability scan or risk acceptance.
Previous results stay bound to the previous image.

| Gruppe / Group | C | H | Entscheidung / Decision |
|---|---:|---:|---|
| tools | 5 | 100 | direnv 2.38.2, shfmt 3.15.0 und actionlint 1.7.12 mit Go 1.27.5 neu bauen. Alte Binärpakete entfallen. / Rebuild all three with Go 1.27.5 and omit old prebuilt packages. |
| compiler | 0 | 68 | Go 1.27.5 für Compiler, Werkzeuge und vier Go-Helfer. Automatischer Compilerwechsel aus. / Pin the compiler and rebuild four Go helpers with automatic switching disabled. |
| syft | 2 | 17 | Syft 1.58.0 für ARM64 enthält Go 1.27.5, Brotli 1.2.8, compress 1.20.5, containerd 2.4.3, go-jose 4.1.7 und x/net 0.63.0. blakesmith/ar fehlt in den Builddaten. / Verified these versions in ARM64 build metadata. The previous ar module is absent. |
| syft-net | 0 | 2 | GO-2026-7051 und -7052 erfordern laut Register x/net 0.64.0. In Syft weiterhin offen. / The register requires 0.64.0 for these two entries. Await a compatible vendor build. |
| cache | 4 | 50 | Go-Modulcache nach Installation in derselben Schicht entfernen. Enthält eine fremde Workflow-Datei. / Clear build-only module cache in the installation layer, including one third-party workflow. |
| go-source | 1 | 40 | 22 Treffer in Generator-Modulen, 19 in Go-Quellmanifesten. GO-2026-6612 betrifft hier den x/net-Eintrag in src/go.mod. Die Standardbibliothek wurde aktualisiert. Der zurückportierte Quellstand bleibt gesondert zu bewerten. / 22 generator and 19 toolchain source matches. A patched standard library alone cannot settle the x/net source revision. Preserve vendor sources. |
| windows | 4 | 0 | GO-2026-6604 gilt laut Go nur für Windows. Für dieses Linux-Ziel technisch nicht anwendbar. / Windows only according to Go. No Linux-specific fix or formal waiver. |
| runtime | 0 | 20 | SDK 11.0.101 mit Runtime 11.0.1 und zusätzliche ASP.NET-Core-Runtime 10.0.16 über feste MCR-Digests. / Updated both manifest digests, including runtime and reference packs. |
| sdk-tools | 0 | 4 | Neuer SDK-Stand, eingebettete net472-Hilfsbibliotheken in dotnet-format und Publish noch ungeprüft. / Embedded net472 build tools still need confirmation in the new SDK. |
| ps-ref | 0 | 4 | PowerShell 7.7.1 enthält System.Text.Json 11.0.1 als Referenz. / Verified the pinned reference assembly. Confirm the second SDK copy separately. |
| psresource | 0 | 6 | PSResourceGet enthält auch unter 7.7.1 Microsoft.Bcl.Cryptography und System.Text.Json 10.0.14. Ziel 10.0.16. / Await an updated module bundle for both copies. Do not mix individual DLLs. |
| ubuntu | 0 | 2 | passwd und login.defs explizit installieren. Unter 1:4.17.4-2ubuntu3.2 bricht der Build ab. / Require the Ubuntu security floor for both packages. |
| pebble | 0 | 4 | Das alte Basiswerkzeug enthält Go 1.27.3. Kein direkter Aufruf im Sandbox-Startpfad belegt. / Check the base vendor binary separately. Updating the compiler cannot patch it. |
| npm | 0 | 23 | Auch npm 12.2.3 liefert tar 7.5.22 und promzard 4.0.0. Kein erzwungener Majorwechsel im Paket. / Stay on the reviewed pin. The newer bundle still carries both versions. tar needs up to 8.0.2 and the register lists no promzard fix. |
| reference | 0 | 1 | Die zweite Workflow-Datei gehört zur schreibgeschützten Home-Baseline. Keine aktive Aktion im Sandbox-Repo. / Reference content only. Review upstream before reusing the workflow. |

DE: Die vier Windows-Einträge haben Vorrang bei der Zuordnung. Für elf
weitere Critical-Treffer gibt es Änderungen am Build oder am Cache.
Ein Critical-Quelltreffer bleibt offen. Der Maintainer und das Security
Review bewerten die verbleibenden Punkte vor der Freigabe. Die
[Quellbindungen](input-bindings.md) sind erneut zu prüfen.

EN: Windows entries take precedence in grouping. Build or cache changes
target eleven other Critical entries. One Critical source match remains
open. Maintainer and Security Review own the remaining decisions before
approval. Recheck the input bindings.

### Prüfgrundlage / Verification basis

- [Go](https://go.dev/doc/devel/release), [GO-2026-6604](https://vuln.go.dev/ID/GO-2026-6604.json),
  [GO-2026-6612](https://vuln.go.dev/ID/GO-2026-6612.json),
  [Syft 1.58.0](https://github.com/anchore/syft/releases/tag/v1.58.0),
  [npm 12.2.3](https://registry.npmjs.org/npm/12.2.3).
- [SDK 11](https://dotnet.microsoft.com/en-us/download/dotnet/11.0),
  [Runtime 10](https://dotnet.microsoft.com/en-us/download/dotnet/10.0),
  [PowerShell 7.7.1](https://github.com/PowerShell/PowerShell/releases/tag/v7.7.1),
  [Ubuntu](https://ubuntu.com/security/CVE-2026-150246).
- DE: Beide MCR-Manifestlisten mit SHA-256 geprüft, AMD64 und ARM64 enthalten.
  PowerShell-Pakete beider Architekturen gehasht. Syft-Archiv für ARM64
  gegen den Herstellerhash geprüft. Drei Go-Werkzeuge auf Mac C für
  Linux/ARM64 kompiliert. Zwei temporäre Rootless-Container mit UID 1655,
  ohne Netzwerk oder Ports, nutzten das alte LP7-Image als Testumgebung.
  Versionen und einfache Werkzeugfunktionen, lokaler PowerShell-Start und
  Ubuntu-Versionsvergleich bestanden. Syft gab nur die Version aus.
- EN: Checked both MCR index digests and both architectures, hashed both
  PowerShell packages and verified the ARM64 Syft archive. Cross-compiled
  three tools on Mac C. Two disposable rootless containers used the old LP7
  image with UID 1655 and no network or ports. Version and basic tool checks,
  local PowerShell startup and Ubuntu version comparisons passed. Syft only
  reported its version.

## Ausgangsstand / Original LP7 candidate · 24.12.2026

DE: Der [damalige Bindungsnachweis](lp7-candidate-security.json) verknüpft den korrigierten ARM64-Kandidaten, Syft-SBOM, Grype-Scanner, DB-Datum/Archivhash und separate NuGet-Lock-SBOM. 16 Critical- und 341 High-Matches bleiben im [Einzelregister](lp7-candidate-vulnerabilities.json) zur Prüfung offen; keine Betriebs-/Verteilfreigabe. Die [Ergebnisbewertung](daybreak-remediation.md) erklärt Plattformabweichungen, Go-Symbollücken, isolierte Ausführung und mindestens 8 GiB Reserve. T063/T064 sind kandidatbezogen bearbeitet, kein pauschaler Featureabschluss.

EN: The original binding record links the corrected ARM64 candidate, Syft inventory, pinned Grype scanner, database timestamp/archive checksum and separate NuGet-lock inventory. All 16 Critical/341 High matches have explicit review dispositions; no runtime/distribution approval. The result report explains platform mismatches, missing Go symbols, isolated execution and the 8-GiB reserve. Candidate-specific T063/T064 work does not close the whole feature.


## Deutsch

**Stand:** 2026-10-31; Feature-004-Arbeitsstand. **Status:** technische Prüfpunkte teils in Arbeit; Rechte-, Provider- und finale Imageentscheidungen Open. Eine Software-Stückliste (SBOM) listet Komponenten; sie beweist weder Lizenzrechte noch Abwesenheit von Schwachstellen. [Dependency-Audit](dependency-audit.md), [Kontrollmatrix](control-matrix.md), [Lizenzregister](../../../licensing.md) und [Bedrohungsmodell](threat-model.md) sind die aktuellen Projektquellen. Das finale Image und seine SBOM/Schwachstellenbewertung bleiben T063, außerhalb dieses Datensatzes.

| Prüfthema | Beobachtung/gebundener Scope | Status, Owner und nächste Evidenz |
| --- | --- | --- |
| Rechte `LIC-01` | Die übernommene generische Secure-Development-Basis ist quell-/versionsgebunden, aber ihre vollständige Rechte- und Attributionsmatrix fehlt. Root-MIT umfasst nur nachweislich eigene Anteile. | **Open**; Repository Owner + Rights Review erstellen gruppenbezogene Matrix vor Aktivierung/Empfehlung des Template-Profils oder Weiterverteilung betroffener Texte. Keine stillschweigende Umlizenzierung. |
| Übrige `LIC-02` | Die ausdrücklich bestätigte Lieferung vom 25.10.2026 ist eng abgegrenzt; andere Übersetzungen und Drittquellen bleiben ungeklärt. Auch generierte Spec-Kit-Dateien benötigen Herkunftsprüfung. | **Open** für die übrigen Dateien; Repository Owner + Rights Review, derselbe Trigger. Bestehende Lizenz-/Copyright-Hinweise erhalten. |
| Toolchains, Binärartefakte, Signaturen | `Dockerfile` pinnt Basisdigest und viele Versionen/Hashes; Feature-004 ergänzt Swift-Signiererbindung und feste Syft-/uv-Digests. Der getrennte rootless ARM64-Testkandidat baute mit `--pull` erfolgreich (Image-ID `b0cdf23d43df34458040743a3f0abd09c26b8619f5a1c9b93f89f07ad30f830d`); Default und optionales Read-only bestanden die begrenzten Sprach-/Dokumentations-Smokes nach Profilkorrektur, siehe `platform-macos.md`. | T059 bleibt offen. Seit 23.12.2026 gilt die gesonderte OpenCode-Web-Prüfung nach Q5. Der Kandidat ist nicht das finale T063-Image; keine SLSA-Stufe oder eigene Signatur behauptet. |
| Provider-/Modelltransparenz | Kein API-Key, Provider oder Modell ist im Standard-Image vorgewählt. Optionale Agenten-CLIs können nach menschlicher Anmeldung externe Dienste nutzen; Konto, Region, Training/Retention, Telemetrie und Subprozessoren sind unbekannt. | **O-344-HUMAN Open**; Repository Owner + Privacy/Legal/Security Review vor Provideranmeldung oder Nutzung mit geschützten Daten. Vertrags-/Providerbelege getrennt von lokalen Codeprüfungen. |
| Own-model-AI-SBOM | Das Repository installiert Agentenwerkzeuge, aber nach dem vorliegenden Dockerfile/Compose-Scope kein eigenes trainiertes/eingebettetes Modell und keinen eigenen Inferenzdienst. | Für **eigenes Modell** vorläufig begründetes `N/A`; bei Einbettung/Betrieb eines Modells oder einer AI-Service-Komponente die sieben Cluster der [G7/BSI-Leitlinie „SBOM for AI – Minimum Elements“](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/KI/SBOM-for-AI_minimum-elements.pdf?__blob=publicationFile&v=4) prüfen: Dokumentmetadaten, Systemmerkmale, Modelle, Datensätze, Infrastruktur, Sicherheitsmerkmale und Leistungskennzahlen. Fremdprovidertransparenz bleibt Open. |
| VEX | VEX ist eine maschinenlesbare Aussage, ob **ein konkretes Produkt** von **einer konkreten Schwachstelle** betroffen ist. [CISA-Mindestfelder](https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf) verlangen nachvollziehbaren Produkt-/Schwachstellenbezug und Status; `not_affected` braucht fachlich belegte Begründung/Impact-Aussage. | **Applicable als Prüfoption**, noch kein eigener VEX-Pass. Maintainer verknüpft T063-Befunde mit exaktem Image-Digest und Begründung; Critical bleibt Blocker gemäß Spec, fixable High nur nach deren enger Regel. Kein VEX aus Paketname allein. |
| SLSA/Provenance | [SLSA v1.2](https://slsa.dev/spec/v1.2/) beschreibt getrennte Source-/Build-Tracks und nachvollziehbare Herkunft. Der lokale Build hat gepinnte Quellen, aber keine verifizierte eigene Build-Provenance-Attestierung oder Builder-Assurance-Stufe. | **Open**; Maintainer bewertet reproduzierbare Quell-/Buildbindung, signierte Attestierung und Verifikation vor einer Level-Behauptung. Kein erfundenes SLSA-Level. |
| Signaturen und Artefaktidentität | Upstream-Signatur-/Hashprüfung kann Downloads binden; die eigene SBOM muss auf genau das freizugebende Image referenzieren. Die oben genannte ARM64-ID bindet nur den getrennten Testkandidaten. | **Open bis T063**; Maintainer dokumentiert finale Image-ID/Digest, Architektur, Inputs, Prüfergebnis und gegebenenfalls echte eigene Signatur. Keine nicht vorhandenen Schlüssel erzeugen oder behaupten. |
| Dependency-Track | [OWASP Dependency-Track](https://owasp.org/projects/dependency-track) kann CycloneDX-SBOMs fortlaufend analysieren. Im Repository ist kein solcher zentraler Dienst belegt. | **Open Follow-up**, Maintainer: vor einer Weitergabe prüfen, ob ein zuständiger zentraler CVE-Dienst vorhanden und zulässig ist; Trigger neuer/zugewiesener zentraler Dienst. Keine Installation oder erfundene Ingestion. Statische T063-Prüfung ersetzt keine laufende Überwachung. |

**Rechte-/Nutzungsgrenze:** `LIC-01`, die übrigen `LIC-02`-Fälle und Provider-/Modellfreigaben kann ein Agent nicht schließen. Institutionelle Kopie, Template-Aktivierung, Lizenz-/Bildverteilung und geschützte Providerdaten verlangen die genannten Entscheidungen vor der betroffenen Handlung. Die technische Integritätsprüfung bindet Bytes und Quellen, nicht Nutzungsrechte oder Vertragszusagen. Externe Risiko-/Lizenzregister werden nicht durch diesen Lauf beschrieben.

## English

**Open, 2026-10-31.** A separate rootless ARM64 candidate built and passed bounded default and read-only smokes after a narrow profile correction; its image ID is recorded above. It is not the final T063 image, and T059 remains open. Since 23 December 2026, Q5 requires a separate OpenCode Web check. The root MIT licence covers demonstrably original material only. Imported secure-development sources (`LIC-01`) and remaining translations/third-party material (`LIC-02`) need Rights Review before template activation or affected redistribution. No provider or model is preselected; actual account, region, training, retention and subprocessors need human review before use with protected data. An own-model AI SBOM is provisionally N/A because no first-party model or inference service is embedded; reassess if one is added. VEX needs product- and vulnerability-specific justification, SLSA needs verified provenance before a level claim, and any own signature needs a real key and artifact identity. Dependency-Track ingestion is an owned follow-up because no central service is evidenced. T063 will assess the final image separately; this record makes no release, legal or provider approval claim.
