packages := engine web tests tools config

.PHONY: install unit integration lint format typecheck build sources

install:
	uv run --no-project python tests/check_locks.py
	uv sync --locked
	cd frontend && npm ci
	.venv/bin/python -m tools.dbmate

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
	.venv/bin/python -m tools.compose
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

.PHONY: credentials servers roles roles_test roles_dev migrate migrate_test schema validate

credentials:
	.venv/bin/python -m tools.settings

servers:
	docker compose --env-file .env.tools up -d --wait

roles roles_test roles_dev:
	.venv/bin/python -m tools.database setup $(if $(filter roles,$@),both,$(patsubst roles_%,%,$@))

migrate migrate_test:
	.venv/bin/python -m tools.database migrate $(if $(filter migrate,$@),both,test)

schema:
	.venv/bin/python -m tests.migrations write

validate:
	.venv/bin/python -m tests.migrations
