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

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 4. Run Database Migrations

```bash
alembic upgrade head
```

### 5. Start Development Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: http://localhost:8000

API Documentation: http://localhost:8000/docs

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

## Testing

```bash
pytest
```

## Docker

```bash
docker build -t stagepresenter-backend .
docker run -p 8000:8000 stagepresenter-backend
```
