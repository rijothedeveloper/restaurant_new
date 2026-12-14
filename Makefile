packages := engine web tests

.PHONY: install unit integration lint format typecheck build sources

install:
	uv run --no-project python tests/check_locks.py
	uv sync --locked
	cd frontend && npm ci

unit:
	.venv/bin/python -m pytest tests/unit
	cd frontend && npm test

integration:
	.venv/bin/python -m pytest tests/integration

sources:
	@for package in $(packages); do test -f $$package/__init__.py || exit 1; done
	@test -s frontend/src/main.tsx

lint: sources
	.venv/bin/ruff check $(packages)
	# Preview adds detection of missing parents between regular packages.
	.venv/bin/ruff check --preview --select INP001 $(packages)
	.venv/bin/ruff format --check $(packages)
	.venv/bin/lint-imports
	cd frontend && npm run lint

format: sources
	.venv/bin/ruff format $(packages)
	cd frontend && npm run format

typecheck: sources
	.venv/bin/mypy $(packages)
	cd frontend && npm run typecheck

build:
	test -s frontend/index.html && test -s frontend/src/main.tsx
	cd frontend && npm run build
	test -s frontend/dist/index.html
