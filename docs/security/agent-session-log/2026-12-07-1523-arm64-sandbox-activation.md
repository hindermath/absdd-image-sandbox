# ARM64-Sandbox ersetzt / ARM64 Sandbox Replaced

## Deutsch

Am 7. Dezember 2026 wurde auf ausdrücklichen Auftrag ein separates
`linux/arm64`-Image mit Profil `all` gebaut, isoliert geprüft und anschließend
lokal aktiviert. Der erste Build scheiterte an noch nicht gültigen
Ubuntu-Paketmetadaten. Die Podman-VM-Uhr lag rund 51 Minuten zurück.
Der Wiederholungslauf nach einmaligem Uhrabgleich lief von 15:08:49 CET bis 15:19:32 CET
mit unveränderter Paketprüfung und Exit 0.

- Quellcommit `3e452f7935fd403ba351f978163bbf3845089f16`.
- Image-ID `sha256:b2cd313392eee488c6faae6b3021219396dcdb481ed62f2d5661d0f43c692230`.
- Lokaler Manifest-Digest `sha256:3a9993eac84d45b4a74d84b9cc69f3b3c85d5abd5673191e239306e3af05ae96`.
- Aktiver Container `ccf32d4b32181810f0bbab321f5dfa767cb3f35b3f5966e93798fd7b01e16997` unter `absdd-image-sandbox_ade_1`.
- Isolierter und aktiver Dienst jeweils `healthy`. Über Loopback ohne
  Zugangsdaten HTTP 401, mit Zugangsdaten HTTP 200. Der isolierte Container
  lief als `adedev` mit effektiv null Capabilities und `NoNewPrivs=1`.
  SDK 11.0.100, .NET-/ASP.NET-Core-Laufzeiten 10 und 11 sowie Java, Go,
  Rust, Python, Swift und PowerShell wurden geprüft.
- Alle 20 Mount-Ziele, sechs benannten Volumes und Portzuordnungen sind
  erhalten. Das Audit-Metadatenprotokoll des vorherigen Stopps wurde vor
  dem Wechsel geprüft. Die ungemountete PowerShell-History wurde privat
  außerhalb von Git gesichert und im neuen Container hashgleich
  wiederhergestellt. Der isolierte Testcontainer und seine Test-Volumes
  wurden entfernt. Das bisherige Image bleibt lokal als historischer Beleg
  des bestehenden Home-Baseline-Entscheidungsentwurfs verfügbar.
- CycloneDX 1.7 mit 28838 Komponenten.
  Ablage `sboms/2026-12-07-localhost-absdd-image-sandbox-arm64-all-3e452f7-all-arm64-b2cd313392ee.cdx.json`. SBOM-SHA-256 `aea60f3b3c1190ae2d324a567c0929cd344d65193441bf6d0387d8f37c82a8bf`.
  Die separate lokale Bindung enthält Quellrevision, Image-ID und Digest.
- Buildlog-SHA-256 `78b303a3c05427306f3411c374b64627f4330ad41d01baed9fdc54b07ea4da6b`. Laufzeitprotokoll des
  isolierten Tests `5770dda53f5a8b44a657b7de31bca76d95aef35f571ed73b13b9baed771209b2`. Aktivierungslog
  `5cfc21346435304d2c78c5715d8c0fcced9b39f02b89fa83d3202f71f9a4ab7e`.

RL-SE-001 P2-3 erhält einen neuen, konkreten SBOM-Beleg und bleibt wegen der
ausstehenden Schwachstellenbewertung teilweise erfüllt. Eine
Reproduktionsmessung, unabhängige Baseline-Abnahme und vollständige
Laufzeitprüfung der Mount-/Egress-Grenzen stehen aus. Die verwendete VM-
Verbindung ist rootful. T053 und G004-04 bleiben offen. Position 8 bleibt
`Blocked`. P1-4 bleibt eine menschliche Entscheidung.

## English

On 7 December 2026 a separate native `linux/arm64` image with profile
`all` was built, checked in isolation, and activated locally as authorized.
The first build found Ubuntu package metadata that was not yet valid
because the Podman VM clock was around 51 minutes behind the host. The
retry succeeded after a one-time clock correction with unchanged package
verification. The exact source, image, digest, active container and evidence
hashes are listed above.

Both the isolated and active service reported `healthy`, with unauthenticated
HTTP 401 and authenticated HTTP 200 on loopback. The isolated test recorded
the non-root service user, zero effective capabilities, no new privileges,
the SDK and shared runtimes, and the named toolchains. All 20 mount targets,
six named volumes and port bindings were preserved. The previous shutdown's
metadata audit was verified. The unmounted PowerShell history was backed up
privately outside Git and restored byte-for-byte. The isolated test resources
were removed. The prior image remains local as historical decision evidence.

RL-SE-001 P2-3 has a new image-bound SBOM and remains partial pending
vulnerability assessment. Reproducibility, independent baseline acceptance
and full mount/egress enforcement evidence remain open. The VM connection
was rootful. T053 and G004-04 remain open. Position 8 remains `Blocked`.
P1-4 remains a human decision.
