# UV Package Manager Migration Guide

## Overview

This project has been configured to use **uv** as the Python package manager. UV is a fast, modern Python package installer and resolver written in Rust.

## Why UV?

- **10-100x faster** than pip for dependency resolution and installation
- **Built-in virtual environment management** with automatic activation
- **Better dependency resolution** with more reliable lock files
- **Compatible with pip** - uses standard pyproject.toml and requirements.txt
- **Modern tooling** - supports PEP 621 and latest Python packaging standards

## Installation

### Install UV

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Using pip (alternative):**
```bash
pip install uv
```

### Verify Installation
```bash
uv --version
```

## Quick Start

### 1. Create Virtual Environment and Install Dependencies

```bash
cd backend

# UV automatically creates a venv and installs dependencies
uv sync
```

This command:
- Creates a `.venv` directory if it doesn't exist
- Installs all dependencies from `pyproject.toml`
- Creates/updates `uv.lock` for reproducible builds

### 2. Activate Virtual Environment

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```powershell
.venv\Scripts\activate
```

### 3. Run the Application

```bash
# Development mode with auto-reload
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 3000

# Or use the project script
uv run start
```

## Common Commands

### Dependency Management

```bash
# Add a new dependency
uv add fastapi

# Add a development dependency
uv add --dev pytest

# Remove a dependency
uv remove package-name

# Update all dependencies
uv sync --upgrade

# Update specific package
uv add --upgrade fastapi
```

### Running Commands

```bash
# Run any command in the virtual environment
uv run python script.py
uv run pytest
uv run alembic upgrade head

# Run with specific Python version
uv run --python 3.11 python script.py
```

### Testing

```bash
# Install test dependencies
uv sync --extra test

# Run tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=app --cov-report=html
```

### Development Tools

```bash
# Install dev dependencies
uv sync --extra dev

# Format code with black
uv run black .

# Lint with ruff
uv run ruff check .

# Type check with mypy
uv run mypy app
```

## Migration from requirements.txt

### What Changed?

1. **Dependencies moved to `pyproject.toml`**
   - Main dependencies in `[project.dependencies]`
   - Dev dependencies in `[project.optional-dependencies.dev]`
   - Test dependencies in `[project.optional-dependencies.test]`

2. **Lock file created: `uv.lock`**
   - Similar to `package-lock.json` in npm
   - Ensures reproducible installations
   - Should be committed to version control

3. **Virtual environment in `.venv/`**
   - Automatically created by `uv sync`
   - Should be added to `.gitignore`

### Old vs New Commands

| Old (pip/venv) | New (uv) |
|----------------|----------|
| `python -m venv venv` | `uv venv` (or automatic with `uv sync`) |
| `source venv/bin/activate` | `source .venv/bin/activate` |
| `pip install -r requirements.txt` | `uv sync` |
| `pip install package` | `uv add package` |
| `pip install --upgrade package` | `uv add --upgrade package` |
| `pip freeze > requirements.txt` | Automatic in `uv.lock` |
| `python script.py` | `uv run python script.py` |

## Project Structure

```
backend/
├── .python-version          # Python version specification (3.11)
├── pyproject.toml           # Project metadata and dependencies
├── uv.lock                  # Locked dependency versions (auto-generated)
├── .venv/                   # Virtual environment (auto-created)
├── app/                     # Application code
├── tests/                   # Test files
├── alembic/                 # Database migrations
└── requirements.txt         # DEPRECATED - kept for reference only
```

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Test

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install uv
        run: curl -LsSf https://astral.sh/uv/install.sh | sh
      
      - name: Set up Python
        run: uv python install 3.11
      
      - name: Install dependencies
        run: uv sync --extra test
      
      - name: Run tests
        run: uv run pytest
```

## Docker Integration

### Updated Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-dev

# Copy application code
COPY . .

# Run application
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]
```

## Troubleshooting

### Issue: "uv: command not found"

**Solution:** Make sure uv is in your PATH. Restart your terminal or run:
```bash
source ~/.bashrc  # or ~/.zshrc
```

### Issue: "Python version not found"

**Solution:** Install the required Python version:
```bash
uv python install 3.11
```

### Issue: "Lock file out of sync"

**Solution:** Regenerate the lock file:
```bash
uv lock --upgrade
```

### Issue: Dependencies not resolving

**Solution:** Clear cache and retry:
```bash
uv cache clean
uv sync
```

## Best Practices

1. **Always use `uv sync`** instead of `pip install`
2. **Commit `uv.lock`** to version control for reproducible builds
3. **Use `uv run`** for running commands to ensure correct environment
4. **Keep `.venv/` in `.gitignore`**
5. **Use optional dependencies** for dev/test tools to keep production lean
6. **Regularly update dependencies** with `uv sync --upgrade`

## Additional Resources

- [UV Documentation](https://github.com/astral-sh/uv)
- [UV Installation Guide](https://astral.sh/uv)
- [PEP 621 - Project Metadata](https://peps.python.org/pep-0621/)
- [Python Packaging Guide](https://packaging.python.org/)

## Support

For issues or questions:
1. Check the [UV GitHub Issues](https://github.com/astral-sh/uv/issues)
2. Review this migration guide
3. Contact the development team

---

**Note:** The old `requirements.txt` file is kept for reference but is no longer used. All dependency management should be done through `pyproject.toml` and `uv` commands.