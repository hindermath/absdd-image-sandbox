# Offline-Reparatur der Presets / Offline preset repair

## Deutsch

Bei einem Versionsunterschied kann der freigegebene Wartungsdienst das
Standardprofil mit 15 Presets aus dem Image wiederherstellen. Dafür prüft er
die eingebauten Archive und erzeugt eine getrennte Arbeitskopie. Der erste
Versuch mit der interaktiven CLI verlor Agentenzuordnungen und zwölf
Ausführungsrechte. Dieser Kandidat wurde verworfen. Der Wartungsdienst
verwendet jetzt den separat geschützten Generator aus der Level-0-CI.
Die interaktive CLI bleibt unverändert.

- P0-2/P0-3. Bestehende Basis- und Toolchain-Pins bleiben erhalten. Für den
  Generator ist die Spec-Kit-Quelle an einen Commit gebunden. Jeder Neubau
  braucht eine eigene Prüfung der Image-ID und der Stückliste.
- P2-3. Nativer ARM64-Build mit Profil `all`. Die isolierte Offline-Probe
  lief ohne Projektordner als `adedev` mit schreibgeschütztem Root-Dateisystem.
  Geprüft wurden alle 183 Paketdateien, 15 Archive, Vorschau, Sperre ohne
  Reparaturauftrag, Sperre bei lokalen Änderungen, Reparatur einer Testkopie,
  erneute Prüfung mit Bash und PowerShell sowie Agentenzuordnungen und
  Ausführungsrechte. Werkzeug- und Dokumentationstest separat bestanden.
- P1-1. Keine Anmeldedaten, privaten Projektinhalte oder Modellaufrufe.
- P1-4. Der Build erteilt keine Freigabe. Die konkrete Owner-Entscheidung
  wird separat im [Level-0-Vertrag](https://github.com/hindermath/home-baseline/blob/main/scripts/config/maintenance-execution-contexts.json)
  dokumentiert. Organisatorische Rollenfreigaben bleiben offen. Diese Probe
  ändert weder den bisherigen Container noch Projekte.

## English

The approved worker can restore the standard 15 presets from the image if
versions differ. It checks the archives and builds a separate candidate.
We rejected the first image because the interactive CLI lost agent
registrations and twelve executable bits. The worker now uses a protected
copy of the Level 0 CI generator. The interactive CLI remains unchanged.

- P0-2/P0-3. Existing base and toolchain pins remain in force. The generator
  uses a fixed Spec Kit commit. Verify the image ID and the bill of materials
  for each new build.
- P2-3. Native ARM64 build with profile `all`. The offline test ran as
  `adedev` with a read-only root and no project mounts. It checked all
  183 package files, 15 archives, preview, refusal without a repair request,
  refusal on local changes, repair of a test copy, Bash and PowerShell
  rechecks, agent registrations and executable bits. A separate toolchain and
  documentation test passed.
- P1-1. No credentials, private project contents or model requests.
- P1-4. The build grants no approval. The exact owner decision belongs in the
  separate [Level 0 contract](https://github.com/hindermath/home-baseline/blob/main/scripts/config/maintenance-execution-contexts.json).
  Organisational approvals remain open. The probe leaves the previous
  container and projects untouched.

## Früherer Kandidat ohne Aktivierung / Earlier candidate, never activated

- Datum / Date 2027-01-01, Linux ARM64, profile `all`
- [Level 0](https://github.com/hindermath/home-baseline/commit/8c0dbe51b85a57df30277e133ac79ea6e7766fbf) `8c0dbe51b85a57df30277e133ac79ea6e7766fbf`
- Paket / Package SHA-256 `06a18d387d0dedad43697aceb16550ebb1cadea0983ea7505be82e3b0878b939`
- Image ID `sha256:f35afcf39034eb460c580f60528a007b32a48d9367c4d9eef2751a9dbaf5f87d`
- CycloneDX (28319 Komponenten / components), SHA-256 `a155cfe676e339c776bf8f3a972b2898f33bbe3c30d3ab4b48a65a7d9849e246`

## Nachtrag zu Feature 004 / Feature 004 amendment

Der neue Dockerfile-Schritt installiert den separaten Generator und baut den
geprüften Archivbestand. Der Katalogtest erkannte die alte Dateibindung.
Die [Änderungsliste](../secure-development/004-container-hardening-followup/daybreak-source-amendment.json)
und ihre aktiven Verweise wurden abgeglichen. Der frühere Teststand und die
Messung vom Dezember bleiben historisch. Die Testabdeckung für Feature 004
muss neu gemessen werden (`PendingRemeasurement`). Der Funktionstest für die
Offline-Reparatur liefert dafür keine neue Abdeckungsquote.

The new Dockerfile steps install the separate generator and assemble the
verified archive cache. The catalog check detected the old file binding.
We reconciled the source amendment and its active references. The previous
test record and December measurement remain historical. Feature 004 coverage
is pending remeasurement. The offline repair test provides no coverage claim.

## Geprüfter Neubau / Verified rebuild

Die neue Fassung bindet die Pakete des Generators samt Build-Werkzeugen an
Prüfsummen. Der Build lädt die festgelegte Level-0-Quelle und prüft Archive
mit Netzwerkzugriff als root. Die spätere Reparaturprobe lief offline mit
einer Testkopie ohne Projektordner. Die dokumentierte Probe bestätigte die
183 Dateien und die Sperren bei fehlendem Auftrag oder lokalen Änderungen.
Nach der Reparatur stimmten 15 Presets, Agentenzuordnungen und Dateirechte.
Bash, PowerShell und die Werkzeugprüfung bestanden. Der neue Vertrag prüft
das Gerät und begrenzt die Delegation auf Prüfung und Vorschau. Die Freigabe
des früheren Kandidaten gilt nur für dessen Image-ID.

The new build verifies hashes for the generator dependencies and build tools.
The build loads the pinned Level 0 source and checks archives as root with
network access. The offline probe used a fixture without project mounts.
It checked all 183 files and refused repair without a request or on local
changes. After repair, all 15 presets, agent registrations and file modes
matched. Bash, PowerShell and toolchain checks passed. The new contract
checks the device and limits delegation to verification and preview.
The earlier decision covers only the earlier image ID.

- Datum / Date 2027-01-01, Linux ARM64, profile `all`
- [Level 0](https://github.com/hindermath/home-baseline/commit/4e82a9c29ccd0075b49626303c4b95c6ce7005f8) `4e82a9c29ccd0075b49626303c4b95c6ce7005f8`
- Paket / Package SHA-256 `a1b6e82c7be22b75d20ff92088a079450b087110e9bb3070e58fc2d1f9cc79ee`
- Image ID `sha256:e42fee34718898334092d3fd244c8682d2acdb8df4cf2f766e9760a553ede019`
- CycloneDX 1.7 (28 333 Komponenten / components), SHA-256 `095102c6bb8a897fb2eee6d6d55cd9ae55acceaa4993d9aee971ec4be59ee15c`
