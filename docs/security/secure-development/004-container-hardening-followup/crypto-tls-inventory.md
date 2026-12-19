# Crypto/TLS Inventory — Feature 004

## T047 / T053 · 2026-12-19

DE: Der erneute Quellabgleich erfasst ASP.NET 10.0.15 und SDK 11.0.100
mit Digest, Python 3.15.2 (20261124), PowerShell 7.7.0 und Swift 6.4.2.
Der Swift-Signaturtest verwendet weiterhin den festgelegten Signierer.
Rustup lädt Archiv und Prüfsumme über dieselbe Herkunft. Die Trennung von
Quelle und Prüfstelle bleibt offen. Der Maintainer prüft bei jedem Pinwechsel
erneut. Vor Verteilung sind Laufzeittest, SBOM, VEX-Bewertung bei Befunden
und Provenienzprüfung separat nötig.

EN: The source check covers digest-bound ASP.NET 10.0.15 and SDK 11.0.100,
Python 3.15.2 (20261124), PowerShell 7.7.0 and Swift 6.4.2. Swift still checks
the pinned signer. Rustup obtains the archive and checksum from the same
origin. Independent verification remains open. The maintainer rechecks each
pin change. Runtime tests, SBOM, VEX disposition for findings and provenance
review remain separate pre-distribution work.

| Quelle / Source | SHA-256 |
|---|---|
| `Dockerfile` | `81949226587c6cc3800972c663e97b3c4d06158c1389ebcdab3b96dd429ecbd9` |
| `compose.yml` | `76397948e4bafcecf369c1ade8dadc21a2414c0ba8ef009ce3faee51bfc8750e` |
| `opencode.jsonc` | `1cd156854ace81701659b603a9d257e924bc0d9f1d39978740f5da609cf31dfc` |
| `codex/config.toml` | `243b581505a1180d4ef7719ceabb04aed59eb777a09498abd31c435a2b61188d` |
| `codex/requirements.toml` | `fdebbf6e192a355f0d3f504a3736c245832e41d36761765a23fb478ad934e0cc` |
| `scripts/build-and-sbom.sh` | `7946ee873a25a541dcef0749c26ef7b8d42bfa6b3d7625f405112517b372f95b` |
| `scripts/build-and-sbom.ps1` | `480d9db28ed136284c8189b4d6a522785892bc81cfac33a28cb4e3b5ab23a21c` |
| `scripts/analyze-sbom.sh` | `d1d6f85090cd89591a5ed23e06388bff2ff8611f560ede6681027d21b6ed8973` |
| `scripts/analyze-sbom.ps1` | `716ba6c2c98626ea9e6870e94d8eb26062a1c249673f0a459a5b2526cae4b267` |

## Historie / History


Stand: 2026-10-31; US2-Zwischenstand vor T049/T052 und finaler T053-Neubindung.
Quellen: `Dockerfile`, `compose.yml`, `opencode.jsonc`,
`codex/{config,requirements}.toml`, `scripts/build-and-sbom.{sh,ps1}`.

## Deutsch

| Grenze | Aktuelle Quelle und Schutz | Offene Prüfung / Owner |
|---|---|---|
| Build-Transport | Ubuntu APT-Quellen und NodeSource über HTTPS, signierte APT-Metadaten; Downloads von MCR, Apache, Microsoft, GitHub, go.dev, Swift und Rust per HTTPS; `uv` holt Spec Kit via Git/HTTPS. Ubuntu-CA-Vertrauen, kein eigener Zertifikatspin. | Maintainer/Security Review: CA-/Proxy-Profil und Egress-Regeln der Zielumgebung; nativer Build T059. Keine TLS-Wirkung aus URL-Text allein ableiten. |
| Build-Integrität | MCR-Basis per Digest; feste SHA-256/-512 für native Archive und Maven; Swift-Archivsignatur mit festem 6.x-Fingerprint. `home-baseline` per Git-Commit. | Maintainer: Hashwerte bei Version/Architekturwechsel separat prüfen. Rustup bezieht Datei und `.sha256` noch vom selben Host; npm-Transitiven fehlt ein repo-eigenes Lock. Finale SBOM/CVE T063. |
| Laufzeit-Agenten | TLS/Signaturen der jeweiligen OpenCode-, Codex-, Claude-, Gemini-, Copilot- und Antigravity-Implementierungen; Container stellt keine eigene Kryptoalgorithmik bereit. Keine Provider-/Modellbindung im Image. | Security/Provider Review vor Providerfreigabe: Endpunkte, Zertifikats-/Proxy-Verhalten, Protokollversionen, Datenfluss und Vertrags-/Regionsvorgaben je gewähltem Dienst. Keine Live-Probe ohne eigene Autorität. |
| Audit und persistente Daten | JSONL-Metadaten auf Host-Mount, lokale Volumes für Agenten. Export enthält keine kryptografische Signatur oder Verschlüsselung durch dieses Repo; Host-/Volume-Rechte und Retention sind getrennte Controls. | Owner/Privacy Review: Speicherung und ggf. erforderliche Verschlüsselung/Schlüsselverwaltung der Zielumgebung. Keine selbst erzeugten Schlüssel, keine Secret-Rotation durch Agent. |
| Release-Artefakte | `build-and-sbom` erzeugt SBOM; kein Image-Signing, keine VEX- oder SLSA-Attestierung im aktuellen Quellstand. | Security Review/Owner: vor Weitergabe entscheiden, ob Signatur/VEX/SLSA/Registry-Nachweise nötig sind. T063/T068 bleiben separat. |

**Profilkonflikte und Migration:** Ein FIPS-/organisationsspezifisches
Kryptoprofil ist für dieses generische Training-Image weder konfiguriert noch
belegt. Falls die Zielumgebung eines verlangt, prüft Security Review
Kompatibilität der sechs CLIs, Ubuntu-/OpenSSL-Pakete, TLS-Proxy,
Swift-/GPG- und Archivprüfungen vor dem Einsatz. Ein Versions- oder
Schlüsselwechsel aktualisiert Dockerfile-Pins, Digest/Signaturanker,
Renovate-Metadaten, native Buildbelege und dieses Inventar gemeinsam.
Keine Ausnahme von einer vorgegebenen Kryptopolicy wird hier genehmigt.

**Begrenztes N/A:** Eigene Kryptografie-Implementierung und eigenes
Modelltraining sind im aktuellen Repository nicht vorhanden. Das ist kein
N/A für TLS, Signaturprüfung, Fremdkomponenten, Provider oder
Speicherschutz. Trigger: neue Krypto-/Providerfunktion, geänderter
Buildpfad oder Image-Weitergabe. T053 muss die dann aktuelle Quelle neu
abgleichen.

## English

This interim inventory maps TLS transport, archive/signature integrity,
agent runtime services, local audit storage and release artifacts to their
current source. HTTPS URLs and source-level checks do not prove a native
build or operational TLS policy. The Swift signer and fixed archive digests
are source-level safeguards; Rustup's same-origin checksum and unlocked npm
transitives remain review boundaries. No custom cryptography, FIPS claim,
key rotation or exception approval is made. The maintainer and Security,
Provider and Privacy reviewers own the listed decisions before affected use;
T053 must rebind this inventory after the remaining code changes.

## Quellabgleich / Source Comparison — 2026-12-07

DE: Der statische Abgleich an `3e452f7935fd403ba351f978163bbf3845089f16` bestätigt
die zwei per Digest gebundenen MCR-Basisimages für SDK 11 und ASP.NET 10.
Gegenüber dem historischen Kandidaten `69d367b` sind beide Basis-Digests
anders. Compose und Home-Baseline-Lock sind bytegleich. Die heutigen
Prüfeinstiege für die Pins sind `scripts/check-toolchain-pins.py`,
das Toolchain-Register und die Dependabot-Konfiguration. Der oben genannte
Renovate-Bezug gehört zum historischen Stand. Beide lokalen Pin-Prüfungen
bestanden. TLS/Proxy, Egress, Image-Provenienz und die finale SBOM/CVE-Bewertung
bleiben offen.

EN: Static comparison on `3e452f7935fd403ba351f978163bbf3845089f16` confirms digest-pinned MCR
SDK 11 and ASP.NET 10 bases. Both base digests differ from candidate
`69d367b`. Compose and the Home Baseline lock match byte for byte.
Current pin authority is the pin checker, registry and Dependabot
configuration. The Renovate reference above is historical. Both local
pin checks passed. TLS/proxy, egress, image provenance and final SBOM/CVE
assessment remain open.
