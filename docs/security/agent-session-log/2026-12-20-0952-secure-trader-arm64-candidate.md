# Secure-Trader-Wartungskandidat / Secure Trader maintenance candidate

- **P2-3, done:** Nativer Podman-Build des ARM64-Profils `all` und CycloneDX 1.7 mit 28.897 Komponenten. Image `sha256:08ca966b5f95ee8c5015abe1a0fad7ceccb2644080f34b72c1897556c4537f1b`. SBOM SHA-256 `25f87e33c2ac8d5db2e16712a3be3e49a2eb2375c3979040e40e234e36eb6c4b`.
- **P1-5, partial:** 31 Quellprüfungen und Offline-Prüfung mit 176 unveränderlichen Paketdateien, Non-root-Benutzer, null effektiven Capabilities und `NoNewPrivs=1` bestanden. Betriebs-Mounts und Aktivierung bleiben bis zur Freigabe offen.
- **P1-4, eskaliert:** Owner-Entscheidung für die exakte Image-ID steht aus. Danach Audit, Volume-Sicherung, Aktivierung und Container-Preflight vor Fetch/Pull für 21 Ziele. Formale Rollenfreigaben bleiben gesondert.

Build-Kontext ABS-DD `8fc16e0cc098bc432ff6d0da9443a54b9b3c1a03` mit dem dokumentierten Lock auf Home Baseline `259eb5e782c87fe73b4cf6d529ec5db6112ada06`. Nach einem Speicherplatzfehler wurde die Podman-VM-Platte samt Dateisystem auf 70 GiB erweitert. Der Wiederholungslauf und die Wiederauffindbarkeit des Images nach Neustart wurden bestätigt. Der vorherige Container blieb erhalten.

P2-3 completed for the local candidate. P1-5 covered an isolated offline run. P1-4 remains an owner decision. The operational mount check and Git maintenance follow exact-image approval. The existing Podman VM disk and filesystem grew to 70 GiB to complete the build. The candidate remained available after a restart.
