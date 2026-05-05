# StageTimer

A real-time stage timer and run-of-show management platform for events, churches, conferences, and livestream studios.

## Project Structure

```
stagetimer/
├── backend/              # FastAPI backend with WebSocket support
│   ├── alembic/         # Database migrations
│   ├── app/             # Application code
│   │   ├── api/         # API endpoints
│   │   ├── core/        # Core utilities and exceptions
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── services/    # Business logic
│   │   ├── websocket/   # WebSocket handlers
│   │   ├── config.py    # Configuration management
│   │   ├── database.py  # Database setup
│   │   └── main.py      # Application entry point
│   ├── tests/           # Backend tests
│   ├── pyproject.toml   # UV package manager configuration
│   ├── requirements.txt # Python dependencies
│   └── Dockerfile       # Docker configuration
├── web/                  # Next.js frontend application
│   ├── src/
│   │   ├── app/         # Next.js App Router pages
│   │   ├── components/  # React components
│   │   ├── hooks/       # Custom React hooks
│   │   ├── lib/         # Utility libraries (API, WebSocket clients)
│   │   └── types/       # TypeScript type definitions
│   ├── package.json     # Node dependencies
│   └── Dockerfile       # Docker configuration
├── desktop/              # Wails desktop application
│   ├── frontend/        # Desktop frontend
│   ├── app.go           # Wails application logic
│   └── main.go          # Desktop entry point
├── docs/                 # Documentation and specifications
│   └── spec/            # Specification documents
│       ├── SPEC_REQUIREMENTS.md
│       ├── SPEC_DESIGN.md
│       └── SPEC_TASKS.md
└── docker-compose.yml    # Multi-container orchestration
```

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Package Manager**: UV (fast Python package installer)
- **Database**: PostgreSQL (cloud) / SQLite (offline)
- **Migrations**: Alembic
- **Real-time**: WebSocket server
- **Authentication**: JWT
- **Testing**: pytest

### Web
- **Framework**: Next.js 14+ (App Router)
- **Styling**: TailwindCSS
- **Language**: TypeScript
- **Package Manager**: Yarn (Berry)
- **Real-time**: WebSocket client
- **Testing**: Jest + React Testing Library

### Desktop
- **Runtime**: Wails (Go + Web)
- **Frontend**: Next.js (embedded)
- **Backend**: FastAPI (embedded)
- **Database**: SQLite

## Quick Start

### Backend (with UV)
```bash
cd backend

# Install UV if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Run database migrations
alembic upgrade head

# Start the server
uvicorn app.main:app --reload
```

### Web
```bash
cd web

# Install dependencies
yarn install

# Start development server
yarn dev
```

### Desktop
```bash
cd desktop

# Install dependencies
go mod download

# Run in development mode
wails dev
```

### Docker (Full Stack)
```bash
# Start all services
docker-compose up

# Backend: http://localhost:8000
# Web: http://localhost:3000
```

## Development

### Backend Development
- See [backend/README.md](backend/README.md) for detailed setup
- See [backend/UV_MIGRATION.md](backend/UV_MIGRATION.md) for UV migration guide
- Run tests: `make test` (requires 90% coverage)
- Lint and fix: `make lint`
- Check linting: `make lint-check` (includes ruff, black, isort, pyright)
- Type check: `make type-check`
- Format code: `make format`

### Web Development
- See [web/README.md](web/README.md) for detailed setup
- Run tests: `yarn test`
- Format code: `yarn format`
- Lint: `yarn lint`

## MVP Features (Phase 1)

- ✅ Rooms management
- ✅ Segments (run-of-show)
- ✅ Countdown timer
- ✅ WebSocket sync
- ✅ Viewer display
- ✅ Control panel
- ✅ Lyrics display
- ✅ Shareable device links

## Core Libraries

### Frontend (`web/src/lib/`)
- **api-client.ts**: REST API client with type-safe endpoints
- **websocket-client.ts**: WebSocket client for real-time updates
- **env.ts**: Environment variable validation

### Backend (`backend/app/core/`)
- **exceptions.py**: Custom exception handlers
- **utils.py**: Shared utility functions
- **config.py**: Application configuration management

## Documentation

- **Specifications**: See `docs/spec/` for detailed requirements, design, and tasks
- **Backend**: See `backend/README.md` for backend-specific documentation
- **Web**: See `web/README.md` for frontend-specific documentation
- **Desktop**: See `desktop/README.md` for desktop app documentation

## Environment Variables

Copy `.env.example` files in both `backend/` and `web/` directories and configure:

### Backend
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT secret key
- `CORS_ORIGINS`: Allowed CORS origins

### Web
- `NEXT_PUBLIC_API_URL`: Backend API URL
- `NEXT_PUBLIC_WS_URL`: WebSocket server URL

## License

MIT
