# Nachweisumfang für die lokale ARM64-Sandbox / Local ARM64 Sandbox Proof Scope

## Deutsch

**Stand 7. Dezember 2026. Der isolierte Build ist beauftragt. Der Wechsel der lokalen Instanz setzt einen gesunden Kandidaten voraus.**

Der Nachweis gilt für die lokale Entwicklungs-Sandbox auf ARM64-macOS
mit Podman, einem nativen `linux/arm64`-Image und Profil `all`.
Feature 004 liefert die technischen Nachweise für Home Baseline Position 7.
Die Belege erfassen den konkreten Kandidaten, die lokale Compose-Variante
und die für diesen Einsatz vorgesehenen Schutzgrenzen.

| Teil des Nachweises | Zu erfassen |
| --- | --- |
| Build, OCI-Identität und Herkunft | Quellcommit, Basisimage-Pins, Eingabe- und Protokollhashes, Image-ID und Manifest-Digest gemeinsam binden. |
| Compose und Toolchain | Wirksame Konfiguration, isolierte Testressourcen, SDK und Laufzeiten, Werkzeugversionen und Funktionsprüfungen dokumentieren. |
| Secrets, Mounts und Netzwerk | Schutz synthetischer Zugangsdaten und Logs sowie erlaubte und verweigerte Zugriffe innerhalb der festgelegten Schreib-, Port- und Netzwerkgrenzen belegen. |
| SBOM und Schwachstellen | CycloneDX-SBOM und Scan an dasselbe Image binden. Befunde, Werkzeugversionen, Datenbankstand und bei Bedarf VEX dokumentieren. |

Flottenwartung, Flottenabdeckung, andere Repositories und die native
Windows-/WSL2-Abnahme gehören zum breiteren Feature-004-Umfang. Für
diesen ARM64-Auftrag bleiben lokal verwendete Sandbox-Komponenten und
ihre Schutzwirkung prüfpflichtig. T053 und G004-04 bleiben im
breiteren Vertrag offen.

### Startgrenze und Übergabe

1. **Startbedingung anwenden.** Der Owner hat den isolierten ARM64-Build
   vor dem vollständigen T053-Abschluss beauftragt. Der Wechsel der lokalen
   Instanz ist erlaubt, wenn der isolierte Kandidat gesund läuft. Für
   diesen Auftrag gilt die kandidatenbezogene Vorprüfung in Schritt 2.
2. **Kandidat und Testgrenze binden.** Der bisherige Bewertungsstand
   referenziert `69d367bb4499e2e491107815837dd6cbf1421279` und den lokalen
   Manifest-Digest `sha256:4518fc1dd071c7fbcaada5741ce1118577a8bf958c244ab421ea027e4a0e0200`.
   Die Image-Herkunft ist offen. Vor einem Build Quellstand, Pins und Profil
   bestätigen sowie den aktiven Podman-Endpunkt, freien Speicher und eigene
   Testressourcen prüfen. Den laufenden Container, sein Image, seine Volumes
   und Nutzerdateien schützen. Ein abweichender Digest gehört zu einem
   eigenen Kandidaten.
3. **Nachweise prüfen lassen.** Die neun Pflichtbelege einzeln mit
   tatsächlichem Prüfergebnis, Image-Bindung und offenen Lücken erfassen.
   Ein unabhängiger Reviewer prüft das abgegrenzte Paket. Die formale
   Baseline-Freigabe bleibt eine separate menschliche Entscheidung.
   Home Baseline Position 8 bleibt `Blocked`.

NIST SSDF und CWE Top 25 bleiben die Prüfbasis. SBOM, Provenienz und
gegebenenfalls VEX sind an das konkrete Artefakt gebunden.
Dokumentationsauswirkung `UpdateRequired`.

## English

**7 December 2026. The isolated build is authorized. Local activation requires a healthy candidate.**

This proof covers the local development sandbox on ARM64 macOS with Podman,
a native `linux/arm64` image and profile `all`. ABS-DD Feature 004 supplies
technical evidence for Home Baseline position 7. Bind the exact candidate
and effective Compose configuration. Record the pinned build inputs, image
ID, manifest digest, provenance, toolchain and functional observations.
Verify credential and log protection, allowed and denied access at the
agreed mount and network boundaries, and a digest-bound CycloneDX SBOM and
vulnerability assessment. Record tool versions, database date and VEX
where applicable.

Fleet maintenance and its coverage, other repositories, and native
Windows/WSL2 acceptance belong to the wider Feature 004 scope.
Local sandbox components relevant to this use still need evidence.
T053 and G004-04 remain open in the wider contract.

The owner authorized this isolated ARM64 build before completion of T053.
Local activation requires a healthy isolated candidate. Before execution, confirm the
candidate and pinned inputs, active Podman endpoint, disk space and isolated
test resources. Protect the running container, image, volumes and user data.
The current assessment binds the historical candidate listed above.
A different image digest receives a separate candidate binding. Submit
the nine individual evidence items and any remaining gaps for independent
review. Baseline approval remains a separate human decision. Home Baseline
position 8 remains `Blocked`.

NIST SSDF and CWE Top 25 govern the checks. SBOM, provenance and any VEX
must bind to the exact artifact. Documentation impact is `UpdateRequired`.

[Feature-Aufgaben / Feature tasks](../../../../specs/004-container-hardening-followup/tasks.md)
