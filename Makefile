# The platform runs format-check, lint and test in its own container.
# make test must write a Cobertura report to coverage.xml.
.PHONY: format format-check lint test run

RUN := uv run --locked

format:
	$(RUN) ruff format .

format-check:
	$(RUN) ruff format --check .

lint:
	$(RUN) ruff check .

test:

run:
	$(RUN) uvicorn app.main:app --reload --port 8080
