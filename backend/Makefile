.PHONY: help install dev test test-cov lint lint-check format format-check type-check clean

# Default target
help:
	@echo "StageTimer Backend - Available Commands:"
	@echo ""
	@echo "  make install       - Install dependencies using uv"
	@echo "  make dev           - Run development server with auto-reload"
	@echo "  make test          - Run tests with 90% coverage requirement"
	@echo "  make test-cov      - Run tests and generate coverage report"
	@echo "  make lint          - Auto-fix linting issues (ruff, black, isort)"
	@echo "  make lint-check    - Check linting without fixing (ruff, black, isort, type checks)"
	@echo "  make format        - Format code with black and isort via ruff"
	@echo "  make format-check  - Check code formatting without changes"
	@echo "  make type-check    - Run type checking with ty (Astral)"
	@echo "  make clean         - Remove cache and generated files"
	@echo ""

# Install dependencies
install:
	@echo "Installing dependencies with uv..."
	uv sync
	@echo "✓ Dependencies installed"

# Run development server
dev:
	@echo "Starting development server..."
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run tests with coverage requirement of 90%
test:
	@echo "Running tests with 90% coverage requirement..."
	uv run pytest tests/ \
		--cov=app \
		--cov-report=term-missing \
		--cov-report=html \
		--cov-fail-under=90 \
		-v
	@echo "✓ Tests passed with 90%+ coverage"

# Run tests and generate coverage report
test-cov:
	@echo "Running tests with coverage report..."
	uv run pytest tests/ \
		--cov=app \
		--cov-report=term-missing \
		--cov-report=html \
		--cov-report=xml \
		-v
	@echo "✓ Coverage report generated in htmlcov/"

# Auto-fix linting issues
lint:
	@echo "Running auto-fix linting..."
	@echo "→ Fixing with ruff..."
	uv run ruff check app/ tests/ --fix
	@echo "→ Formatting with black..."
	uv run black app/ tests/
	@echo "→ Sorting imports with ruff..."
	uv run ruff check app/ tests/ --select I --fix
	@echo "✓ Linting complete"

# Check linting without fixing
lint-check:
	@echo "Running lint checks (no auto-fix)..."
	@echo "→ Checking with ruff..."
	uv run ruff check app/ tests/
	@echo "→ Checking formatting with black..."
	uv run black app/ tests/ --check
	@echo "→ Checking import sorting..."
	uv run ruff check app/ tests/ --select I
	@echo "→ Running type checks with ty..."
	uv run ty check app/ tests/
	@echo "✓ All lint checks passed"

# Format code
format:
	@echo "Formatting code..."
	uv run black app/ tests/
	uv run ruff check app/ tests/ --select I --fix
	@echo "✓ Code formatted"

# Check formatting without changes
format-check:
	@echo "Checking code formatting..."
	uv run black app/ tests/ --check
	uv run ruff check app/ tests/ --select I
	@echo "✓ Formatting check passed"

# Type checking with ty (Astral's type checker)
type-check:
	@echo "Running type checks with ty..."
	uv run ty check app/ tests/
	@echo "✓ Type checking complete"

# Clean cache and generated files
clean:
	@echo "Cleaning cache and generated files..."
	rm -rf __pycache__ .pytest_cache .ruff_cache .mypy_cache htmlcov .coverage coverage.xml
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	@echo "✓ Cleaned"
