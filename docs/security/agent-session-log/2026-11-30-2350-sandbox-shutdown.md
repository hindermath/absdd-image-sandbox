# Sandbox-Stopp / Sandbox shutdown

DE: P1-1 partial. Der Audit-Wrapper bestätigte den Export von 11
Metadatenzeilen und führte die Aufbewahrungsregel aus. Danach wurde der
Sandbox-Container entfernt. Alle sechs Sandbox-Volumes blieben erhalten.
`podman-machine-default` meldete `stopped`. P1-4 bleibt eine menschliche
Entscheidung. Sonstige Planaufgaben lagen außerhalb des Auftrags. Beim
nächsten Einsatz zuerst die Podman-VM starten. Danach den entfernten
Sandbox-Container aus dem freigegebenen Image mit den bisherigen Mounts
und den vorhandenen Volumes neu anlegen und starten. Das Image muss
dafür nicht neu gebaut werden.

EN: P1-1 partial. The audit wrapper verified the export of 11 metadata
lines and applied the retention policy. The sandbox container was then
removed. All six sandbox volumes were preserved. `podman-machine-default`
reported `stopped`. P1-4 remains a human decision. Other plan tasks were
outside scope. For the next use, start the Podman VM first. Then recreate
and start the removed sandbox container from the approved image with the
same mounts and existing volumes. There is no need to rebuild the image.
