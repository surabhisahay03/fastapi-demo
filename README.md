# fastapi-demo

A small FastAPI service that uses the shared delivery workflows in
[golden-path-workflows](https://github.com/surabhisahay03/golden-path-workflows).

This repository has no Dockerfile and no build, scan or publish logic. The caller
workflow in `.github/workflows/pr.yml` names the language and version. The
platform does the rest.

| Endpoint | Purpose |
|---|---|
| `GET /` | Service name and FastAPI version |
| `GET /healthz` | Health check |
| `GET /api/v1/greetings/{name}` | Returns a greeting |
| `GET /docs` | Interactive API documentation |

## Local commands

Install [uv](https://docs.astral.sh/uv/) and make, then:

```bash
make format-check lint test
make run
```
