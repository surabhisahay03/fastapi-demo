# fastapi-demo

A small FastAPI service that uses the shared delivery workflows in
[golden-path-workflows](https://github.com/surabhisahay03/golden-path-workflows).

This repository has no Dockerfile and no build, scan or publish logic.

## Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /` | Service name, FastAPI and Python versions, and the documentation path |
| `GET /healthz` | Health check |
| `GET /api/v1/greetings/{name}` | Returns a greeting |
| `GET /docs` | Interactive API documentation |

## Local commands

Install [uv](https://docs.astral.sh/uv/) and make, then:

```bash
make format-check lint test
make run
```

## How a change reaches the cluster

1. A pull request starts the platform checks. `checks / gate` must pass.
2. The merge builds, scans and signs an image.
3. A pull request with the new digest appears in
   [golden-path-gitops](https://github.com/surabhisahay03/golden-path-gitops).
4. When a person merges it, Argo CD deploys the image and runs a smoke test.
