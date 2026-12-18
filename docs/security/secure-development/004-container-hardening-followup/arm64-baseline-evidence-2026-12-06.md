# ARM64-Baseline für lokale Entwicklung · Belegstand 6. Dezember 2026

**Ergebnis / Outcome** `NeedsRemediation`. Alle neun Pflichtzeilen bleiben
`Open`. Die vorhandenen Teilbelege sind unten dem Kandidaten zugeordnet.
Die Übernahmeentscheidung bleibt offen. Die Übergabe und Home Baseline
Position 8 bleiben gesperrt.

*All nine mandatory evidence items remain Open. The table binds partial
proof to the candidate. Adoption and handoff remain pending. Position 8
remains Blocked.*

## Kandidat und Eingabestopp / Candidate and input stop

- Einsatz: lokale Entwicklung auf einem ARM64-Mac mit Podman-VM,
  `linux/arm64`, Profil `all`. Live-Container `e8a60c4229bf…`,
  gestartet 2026-12-06 um 22:35:52 CET. Die lesende Inspektion meldete
  `running` und `healthy`. HTTP 200 über Loopback ist die frühere,
  abgegrenzte Beobachtung aus [Home Baseline Feature 033](https://github.com/hindermath/home-baseline/pull/409).
- Quellkandidat `69d367bb4499e2e491107815837dd6cbf1421279`, Image-ID
  `sha256:9faa59f0483ecc7033a3c5d0748b9f6024a171b0222ccff5be2a9f4691fa8944`,
  lokaler Manifest-Digest
  `sha256:4518fc1dd071c7fbcaada5741ce1118577a8bf958c244ab421ea027e4a0e0200`.
  Podman zeigt kein Quellrevisionslabel. Das lokale Sitzungsprotokoll nennt
  Commit und kurze Image-ID. Ein unabhängiger Build-Bindungsbeleg fehlt.
- Der Dockerfile-Blob am Kandidaten ist `3420afbf431cd830568d12fef1e483c61f46c9a5`.
  Die gepinnten .NET-Basisimage-Digests beginnen mit `b5e72aa3` (ASP.NET)
  und `65f3c7c6` (SDK). Der lokal und auf GitHub bestätigte ABS-DD-Stand `159de814`
  enthält andere Pins. Compose und Home-Baseline-Lock haben dieselben
  Git-Blobs in beiden Revisionen.
- T001/T075: `validate-intake-authoring-receipt.sh` und die
  PowerShell-Variante liefern je Exit **2** für Hardening (19
  Quellenabweichungen), Ubuntu/OpenCode (5) und Selbstprüfung (19).
  Unter anderem driften Dockerfile, Agentenregeln und Toolchain-Register.
  `validate-intake-series-manifest`, `validate-intake-series-receipt`
  und `validate-intake-review-result` bestanden in beiden Shells mit
  Exit **0**. Der Serienreview bindet fünf Ziele als `Ready`.
  Spec und Quickstart stimmen mit dem historischen Aufgabenblock überein.
  Plan-SHA `87d71fe0…` stimmt mit dem aktuellen Gate-Vertrag überein.
  Der ältere Aufgabenblock nennt noch `34237fd1…`.
- **Stopp vor abhängigen Gates.** Feature 004 verlangt bei Quellendrift
  ein separat autorisiertes Intake-Update mit Archivierung und unabhängigem
  Vollreview. Die Hashabweichungen wurden protokolliert. Es gab keinen
  Reproduktionsbuild, Testcontainer, neuen Scan oder formale Gate-Abnahme.

*The running image identity is confirmed. Source provenance remains open
and the current Dockerfile changes the base-image pins. Both shells rejected
three authoring receipts for source drift. Series and review validation passed.
The current plan hash agrees with the gate contract and differs from the
historical task record. The Feature 004 drift stop applies before dependent
gates. No build, test runtime or scan was executed.*

## Neun Pflichtbelege / Nine mandatory evidence items

| Beleg / Evidence | Beobachtet und noch offen / Observed and remaining |
|---|---|
| Build | Sitzungsprotokoll vom 4. Dezember meldet nativen Build mit Profil `all`. Kein passendes vollständiges Buildprotokoll mit Eingabehashes oder Nachweis der Reproduktion gefunden. / Session note reports the native build. No attributable full log or reproduction was found. |
| Compose | Historischer Einsatz mit lokalem Port-Override. Die heutige Inspektion zeigt 99 Loopback-Bindungen einschließlich 5199. Der lokale Override ist unversioniert. Zusammengesetzte Konfiguration und Reproduktion bleiben offen. / The local override and loopback settings are observable. The effective versioned configuration and reproduction are open. |
| Toolchain | Sitzungsprotokoll meldet sechs Toolchains sowie PowerShell und OpenCode. Versions- und Funktionsprotokoll für genau dieses Image fehlt. / Reported checks lack an attributable versioned result. |
| OCI-Digest | Lokaler Digest und Image-ID sind bestätigt. Quellcommit–Build–Digest bleibt offen. Registry-Digest ist für die unverteilte lokale Nutzung `N/A`. / Local identifiers confirmed. Source/build binding remains open. Registry digest is inapplicable to undistributed use. |
| SBOM | CycloneDX 1.7 vom 4. Dezember 07:33:58 UTC, Syft 1.55.0, 28.838 Komponenten. Dateiname enthält die kurze Image-ID. Die Datei enthält weder die vollständige Image-ID noch Manifest-Digest oder Quellcommit. Kein zu diesem Digest passender Scanbeleg gefunden. / The original file is available. It lacks internal identity binding and a matching vulnerability scan. |
| Secrets | Container läuft als `adedev`, ohne privilegierten Modus und mit `no-new-privileges`. Praktische Nachweise mit synthetischen Zugangsdaten und bereinigten Protokollen fehlen. / Stored privilege settings are visible. Credential and log protection still require synthetic runtime evidence. |
| Mounts | Die unten aufgeführten Ziele sind konfiguriert. Eine freigegebene Liste und Belege erlaubter sowie abgewiesener Schreibzugriffe fehlen. Root-Dateisystem ist schreibbar. / Declared mount destinations are known. Allow-list and enforcement evidence are open. |
| Netzwerk | Deklarierte Ports sind ausschließlich Loopback. Historisch HTTP 200 auf 5199. Freigegebene Port- und Egress-Liste und praktischer Nachweis erlaubter und verweigerter Verbindungen fehlen. / Local reachability and declared ports do not establish egress enforcement. |
| Herkunft/CI | Historische Buildnotiz und Quell-CI geben Teilkontext. Öffentliche Quell-Prüfungen binden den lokalen Manifest-Digest nicht. Zurechenbare lokale Provenienz oder eine äquivalente CI-Artefaktbindung fehlt. / Source checks do not bind this local image. Attributable build provenance is open. |

Die lesende Podman-Abfrage verwendete `podman container inspect` und
`podman image inspect` am macOS-Host mit dem bereits laufenden
Podman-Endpunkt, jeweils Exit 0. Die Ausgabe wurde auf Identität, Status,
deklarierte Rechte und Ports begrenzt. Es wurden weder Host-Quellpfade
noch Zugangsdaten ausgewertet oder in dieses Paket übernommen.

**Deklarierte Schreibziele / Declared writable destinations**
`/ade-dev-sandbox`, `/audit`, `/go-projects`, `/java-projects`,
`/powershell-projects`, `/python-projects`, `/rider-projects`,
`/rust-projects`, `/secure-case-tracker-projects`,
`/secure-order-desk-projects`, `/secure-service-harvester-projects`,
`/swift-projects` und `/workspace`. Lesend deklariert ist
`/dotnet-config/ContainerBuild.props`. Diese Liste ist ein Soll-Ist-Eingang
für den Owner und enthält keine Freigabe. / This list records the inspected
configuration for owner review. It grants no approval.

## Nachweisablage und nächste Grenze / Evidence locations and next boundary

- Original-SBOM lokal unter
  `sboms/2026-12-04-localhost-absdd-image-sandbox_ade-latest-all-arm64-9faa59f0483e.cdx.json`.
  SHA-256 `50a4c520b59917f5d5791e8b847e0f9742b2630f30446c09065d33e4b82ac998`.
  Die SBOM vom 30. November gehört zu Image `d5cec0a25627…` und ist
  kein Ersatzbeleg. In 12 vorhandenen Lifecycle-JSONL-Dateien fand sich
  keiner der drei Kandidatenwerte als exakter Suchtreffer. Die Prüfung
  sichtete nur Dateinamen und Trefferzahlen. GitHub meldet Quellchecks für
  `69d367b`, darunter Pin-Verträge und CodeQL. Die geprüften Metadaten
  binden keine Herkunft des lokalen Images. / Twelve lifecycle logs
  yielded no candidate-identity match. Checks on the source commit do not
  bind the local image's provenance.
- Der Sicherheitsindex verweist auf [Kontrollmatrix](control-matrix.md),
  [Bedrohungsmodell](threat-model.md), [Lieferkette](supply-chain-evidence.md),
  [Plattformbefunde](platform-parity.md) und [Eingabebindungen](input-bindings.md).
  NIST SSDF und CWE Top 25 sind die Grundlage. SBOM, bedingtes VEX und
  SLSA-Provenienz sind für den Imagebefund einschlägig. AI-SBOM ist für
  die betrachtete Entwicklungswerkzeug-Nutzung `N/A`. ASVS, Zero Trust,
  rechtliche und Cloud-Anwendbarkeit bleiben einsatzbezogen zu beurteilen.
  Ein eigenes `development`-Runbook oder seine begründete Nichtanwendbarkeit
  bleibt im Abschlusskontext zu dokumentieren.
- Technische Belegrolle: ABS-DD Feature 004. Unabhängige technische
  Abnahme nach T068 und namentliche Home-Baseline-Entscheidung bleiben
  offen. Wiedervorlage vor Übergabe, spätestens 2026-12-31, sowie bei
  Änderungen an Kandidat, Belegen oder Einsatz. Erst Intake-Bindungen
  autorisiert erneuern, dann Build und isolierte Tests separat beauftragen.
  T059 und T063/T064/T067/T068/T070 bleiben offen. Keine Zustandsänderung
  an Sandbox, Volumes oder Serienpositionen.

*The local SBOM is content-hashed and retained in its existing location.
The security index points to current evidence boundaries. Feature 004
owns technical proof. Independent T068 acceptance and the named Home
Baseline adoption decision remain open. Reassess before handoff, by
31 December 2026 and on changes. Renew intake bindings under separate
authority before any dependent build or runtime gate.*

Ein separater, lesender Codex-Review bestätigte, dass die neun Open-Status
und der Driftstopp aus den dokumentierten Teilbelegen folgen. Diese
Berichtsprüfung ist keine technische T068-Abnahme. / A separate read-only
Codex review confirmed the report's gap and drift dispositions. It did not
perform formal T068 acceptance.

Lokale referenzierte Dateien / Local reference files

- Compose-Override SHA-256 `f6cfb5ab0607dae586d35d7901ad59771cbc889ebc93e232c030437bb671e758`.
- Sitzungsprotokoll 4. Dezember / 4 December session record SHA-256 `188e4729f6ae770dd190ef4448580565f9ca7ffe9aebd59b210ef5846044e3c9`.
