# The platform runs format-check, lint and test in its own container.
# make test must write a Cobertura report to coverage.xml.
.PHONY: format format-check test run

RUN := uv run --locked

format:
	$(RUN) ruff format .

format-check:
	$(RUN) ruff format --check .

test:
	$(RUN) pytest --cov=app --cov-report=term --cov-report=xml

run:
	$(RUN) uvicorn app.main:app --reload --port 8080
