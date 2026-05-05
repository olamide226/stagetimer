# StagePresenter Backend

FastAPI backend with WebSocket support for real-time stage timer and run-of-show management.

## Technology Stack

- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Database**: PostgreSQL (cloud) / SQLite (offline)
- **ORM**: SQLAlchemy
- **Authentication**: JWT (python-jose)
- **WebSocket**: FastAPI WebSocket
- **Validation**: Pydantic v2

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── api/                 # API routes
│   ├── services/            # Business logic
│   ├── websocket/           # WebSocket handlers
│   └── core/                # Core utilities (auth, timer)
├── tests/
├── alembic/             # Database migrations
├── requirements.txt
├── Dockerfile
└── .env.example
```

## Setup

### Prerequisites

- Python 3.11 or higher
- **uv** package manager (recommended) or pip

### Install UV (Recommended)

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Using pip:**
```bash
pip install uv
```

### Quick Start with UV

### 1. Install Dependencies

```bash
# UV automatically creates virtual environment and installs all dependencies
uv sync
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 3. Run Database Migrations

```bash
uv run alembic upgrade head
```

### 4. Start Development Server

```bash
# Using uv run (recommended)
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 3000

# Or activate venv first
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 3000
```

API will be available at: http://localhost:3000

API Documentation: http://localhost:3000/docs

### Alternative Setup with pip (Legacy)

<details>
<summary>Click to expand pip-based setup</summary>

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env

# 4. Run migrations
alembic upgrade head

# 5. Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 3000
```

</details>

> **Note:** We recommend using **uv** for faster dependency resolution and better developer experience. See [UV_MIGRATION.md](./UV_MIGRATION.md) for detailed migration guide.

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user

### Rooms
- `GET /api/rooms` - List user rooms
- `POST /api/rooms` - Create room
- `GET /api/rooms/{room_id}` - Get room details
- `PUT /api/rooms/{room_id}` - Update room
- `DELETE /api/rooms/{room_id}` - Delete room

### Segments
- `GET /api/rooms/{room_id}/segments` - List segments
- `POST /api/rooms/{room_id}/segments` - Create segment
- `PUT /api/segments/{segment_id}` - Update segment
- `DELETE /api/segments/{segment_id}` - Delete segment
- `POST /api/segments/reorder` - Reorder segments

### Timer
- `POST /api/timer/start` - Start timer
- `POST /api/timer/pause` - Pause timer
- `POST /api/timer/reset` - Reset timer
- `POST /api/timer/adjust` - Adjust time

### WebSocket
- `WS /ws/{room_id}` - Connect to room WebSocket

## Development Commands

### Package Management

```bash
# Add a new dependency
uv add package-name

# Add a dev dependency
uv add --dev package-name

# Update all dependencies
uv sync --upgrade

# Remove a dependency
uv remove package-name
```

### Testing

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app --cov-report=html

# Run specific test file
uv run pytest tests/test_main.py
```

### Code Quality

```bash
# Format code with black
uv run black .

# Lint with ruff
uv run ruff check .

# Type check with mypy
uv run mypy app

# Run all checks
uv run black . && uv run ruff check . && uv run mypy app
```

## Docker

```bash
docker build -t stagepresenter-backend .
docker run -p 3000:3000 stagepresenter-backend
```

## Additional Resources

- **[UV Migration Guide](./UV_MIGRATION.md)** - Complete guide for using uv package manager
- **[API Documentation](http://localhost:3000/docs)** - Interactive API docs (when server is running)
- **[Project Tasks](../docs/spec/SPEC_TASKS.md)** - Implementation task breakdown
