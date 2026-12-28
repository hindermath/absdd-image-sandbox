# absdd-image-sandbox

[Deutsche Einführung](README.md) · [First exercise in English](docs/lernweg.en.md)

The host is your computer. A container is a separate working environment on that computer. Check which environment runs your command. Use the running default service `ade` from this project.

## Host and container

1. Open a local copy of `absdd-image-sandbox` in a terminal.
2. Follow the [exercise and troubleshooting steps](docs/lernweg.en.md).
3. Compare your observation with the [source](./compose.yml).

After you run the three commands in the exercise, the list shows the running service `ade`. The last two commands run inside it. Expect `adedev` and `/rider-projects`. Your terminal stays on the host.

## Take the next step

Open a session with `podman compose exec ade bash`. Check `pwd` and use `exit` to return. Check the host directory again. Service status and network connectivity are separate questions. This exercise cannot confirm internet access.

- [First day in the container](./docs/fuer-lernende/erste-schritte.md)
- [Project reference and maintenance history (German and English)](README.md)
