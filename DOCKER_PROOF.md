# Docker proof: `docker compose up` starts the project with no extra steps

Scaler's rule: `docker compose up` must start the project with no additional steps.

## How to check it yourself (about one minute)
```
git clone https://github.com/XMahaveer/hunar-se-udyam
cd hunar-se-udyam
docker compose up
```
Then open http://localhost:8088. No keys, no database, no install step, no environment file. The app is a static page served by nginx (nginx:1.27-alpine, about 50 MB).

## Automated proof
Every push runs the workflow `docker-compose-check` (file: `.github/workflows/docker-check.yml`) on a clean GitHub machine. It:
1. checks out the repo and runs `docker compose up -d --build --wait` with nothing else done first,
2. waits for the container to report healthy,
3. fetches the home page, the manifest and the service worker over HTTP and checks the content.

Latest passing run on the final code: https://github.com/XMahaveer/hunar-se-udyam/actions/runs/46125160307
All runs: https://github.com/XMahaveer/hunar-se-udyam/actions

## Not needing Docker
The same app also runs from the live link https://xmahaveer.github.io/hunar-se-udyam/ and installs on a phone from there.
