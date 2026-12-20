# Secure Trader · Lokale Aktivierung / Local activation

Am 20. Dezember 2026 wurde das lokal freigegebene ARM64-Image mit Profil `all` aktiviert. Die Git-Wartung umfasste drei Level-1- und 18 Level-2-Repositories. Alle 21 Fast-Forwards sind abgeschlossen. Zum Prüfzeitpunkt `2026-12-20T10:27:37Z` waren alle Arbeitsbäume sauber und die lokalen `main`-Branches mit `origin/main` und GitHub synchron.

- Image `sha256:08ca966b5f95ee8c5015abe1a0fad7ceccb2644080f34b72c1897556c4537f1b`
- Home Baseline `259eb5e782c87fe73b4cf6d529ec5db6112ada06`
- **P1-4** Der Owner hat diese Image-ID für die lokale Aktivierung und Git-Wartung freigegeben. Die bestehende Frist endet am 31. Dezember 2026 UTC. Formale Rollenfreigaben bleiben offen.
- **P1-5, partial** 20 Mounts, Loopback-Ports, Uhrzeit, Schreibschutz, Benutzer, Capability-Drop, NoNewPrivs und Paketbindung geprüft. Containerstatus `healthy`. Der vorige Container ist gestoppt und als Rückfalloption erhalten.
- **CL_12** Sechs Volume-Sicherungen und das Auditarchiv wurden geprüft. Der erste Offline-Export scheiterte. Der Wiederholungslauf mit getrennten schreibgeschützten Datenpfaden lieferte einen verifizierten Metadatenexport. Sitzungsabdeckung für die OpenCode-Datenbank bleibt `not-exported`.

On December 20, 2026 the owner-approved ARM64 image was activated locally. All three Level 1 and 18 Level 2 repositories received fast-forward updates. Final verification confirmed clean working trees, matching local and remote main branches and a healthy container. The previous container is stopped and available for rollback. The backup check covered six volumes and the audit archive. The offline metadata export succeeded on retry with separate read-only data paths. Formal role approvals remain open.
