# StagePresenter

A real-time stage timer and run-of-show management platform for events, churches, conferences, and livestream studios.

## Project Structure

```
stage-presenter/
├── backend/          # FastAPI backend with WebSocket support
├── web/              # Next.js frontend application
├── desktop/          # Wails desktop application
└── docs/             # Documentation and specifications
```

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Database**: PostgreSQL (cloud) / SQLite (offline)
- **Real-time**: WebSocket server
- **Authentication**: JWT

### Web
- **Framework**: Next.js 14+ (App Router)
- **Styling**: TailwindCSS
- **Language**: TypeScript
- **Real-time**: WebSocket client

### Desktop
- **Runtime**: Wails
- **Frontend**: Next.js (embedded)
- **Backend**: FastAPI (embedded)
- **Database**: SQLite

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Web
```bash
cd web
npm install
npm run dev
```

### Desktop
```bash
cd desktop
wails dev
```

## MVP Features (Phase 1)

- ✅ Rooms management
- ✅ Segments (run-of-show)
- ✅ Countdown timer
- ✅ WebSocket sync
- ✅ Viewer display
- ✅ Control panel
- ✅ Lyrics display
- ✅ Shareable device links

## Documentation

See `docs/` folder for detailed documentation and the full starter pack.

## License

MIT
