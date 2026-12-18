# macOS-Speicherwartung / macOS storage maintenance

DE: P1-1 partial. Zweisprachigen TRIM-Ablauf mit ABSDD und ADE-DEV
abgeglichen. Die separate AppleHV-VM belegte 7.321.194.496 Bytes weniger.
20 GiB virtuelle Größe und Testvolume-Prüfsumme blieben gleich. Nach dem
Audit-Export wurde ABSDD mit dem vorherigen Image und den sechs Volumes
wiederhergestellt. Port 5199 lieferte HTTP 200. Der produktive Datenträger
wurde nicht getrimmt. P1-4 bleibt menschlich. Andere Planaufgaben waren nicht
beauftragt. Bei späterer produktiver Wartung zuerst die Sicherung prüfen.

EN: P1-1 partial. Aligned the bilingual TRIM procedure in ABSDD and ADE-DEV.
The separate AppleHV VM reclaimed 7,321,194,496 bytes. Virtual size stayed
at 20 GiB and the test volume checksum matched. Following the audit export,
ABSDD was restored with its previous image and six volumes. Port 5199
returned HTTP 200. The production disk was not trimmed. P1-4 remains a
human decision. Other work was outside scope. Verify the backup before any
later production maintenance.
