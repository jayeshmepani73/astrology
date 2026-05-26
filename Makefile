# Makefile for Astrology Project
# Mirroring PHP Composer scripts workflow

.PHONY: help lint lint-fix lint-check pyright test quality

# Default task
help:
	@echo "Usage:"
	@echo "  make lint         - Run ruff check and fix"
	@echo "  make lint-check   - Run ruff check without fixing"
	@echo "  make format       - Run ruff formatter"
	@echo "  make type-check   - Run pyright (static analysis, like PHPStan)"
	@echo "  make test         - Run main integration engine"
	@echo "  make quality      - Run all quality checks (lint-check, type-check, test)"

lint:
	-venv/bin/ruff format .
	-venv/bin/ruff check --fix .
	@echo "Lint and format applied."

lint-fix: lint

lint-check:
	venv/bin/ruff check .

format:
	venv/bin/ruff format .

type-check:
	venv/bin/pyright .

test:
	venv/bin/python3 main.py

quality: lint-check type-check test
