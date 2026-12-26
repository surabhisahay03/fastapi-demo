# fastapi-demo

A small FastAPI service that uses the shared delivery workflows in
[golden-path-workflows](https://github.com/surabhisahay03/golden-path-workflows).

This repository has no Dockerfile and no build, scan or publish logic. The caller
workflows in `.github/workflows` name the language and version. The platform
checks each pull request and releases a signed image after each merge.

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
