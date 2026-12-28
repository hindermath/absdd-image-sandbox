# Podman-Sandbox – Host and container

[Deutsch](lernweg.md) · [Project overview](../README.en.md)

The host is your computer. A container is a separate working environment on that computer. Check which environment runs your command. Use the running default service `ade` from this project.

## Where to start

Open your local copy of `absdd-image-sandbox`. Run `git rev-parse --show-toplevel` and open the
printed directory in your terminal. It contains `compose.yml`.

You need Podman with Compose. If you have no running environment yet, follow the [build path for learners](../README.md#baupfad-für-lernende--build-path-for-learners). Stay on the host.

## Try it

PowerShell 7 and Bash use the same commands here.

```powershell
podman compose ps
podman compose exec ade id -un
podman compose exec ade pwd
```

## Check the result

The list shows the running service `ade`. The last two commands run inside it. Expect `adedev` and `/rider-projects`. Your terminal stays on the host.

If the service is missing, check the directory containing `compose.yml` and the [installation guide](fuer-lernende/installation.md). For another profile ask your trainer about the expected paths. Keep existing data intact.

## Explain your observation

Open a session with `podman compose exec ade bash`. Check `pwd` and use `exit` to return. Check the host directory again. Service status and network connectivity are separate questions. This exercise cannot confirm internet access.

[Read the source for this exercise](../compose.yml) · [First day in the container](../docs/fuer-lernende/erste-schritte.md)
