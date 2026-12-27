from importlib.metadata import version
from platform import python_version
from typing import Annotated

from fastapi import FastAPI, Path

app = FastAPI(title="fastapi-demo")


@app.get("/")
def info() -> dict[str, str]:
    return {
        "service": "fastapi-demo",
        "fastapi": version("fastapi"),
        "python": python_version(),
        "docs": "/docs",
        "health": "/healthz",
        "source": "https://github.com/surabhisahay03/fastapi-demo",
    }


@app.get("/healthz")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/greetings/{name}")
def greet(
    name: Annotated[str, Path(max_length=40, pattern=r"^[A-Za-z -]+$")],
) -> dict[str, str]:
    return {"message": f"Hello, {name}"}
