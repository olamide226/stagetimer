# StagePresenter Desktop

Wails-based desktop application for offline LAN events.

## Technology Stack

- **Runtime**: Wails v2
- **Backend**: Go (embedded FastAPI server)
- **Frontend**: Next.js (embedded)
- **Database**: SQLite
- **Platform**: Cross-platform (Windows, macOS, Linux)

## Project Structure

```
desktop/
├── main.go              # Wails application entry
├── app.go               # Application logic
├── wails.json           # Wails configuration
├── build/               # Build output
├── frontend/            # Embedded Next.js app
└── backend/             # Embedded Python backend
```

## Features

- **Offline Mode**: No internet required
- **LAN Server**: Devices connect over local network
- **SQLite Database**: Local data storage
- **Embedded Backend**: FastAPI server runs inside desktop app
- **Cross-platform**: Windows, macOS, Linux support

## Prerequisites

- Go 1.21+
- Node.js 18+
- Python 3.11+
- Wails CLI: `go install github.com/wailsapp/wails/v2/cmd/wails@latest`

## Setup

### 1. Install Wails

```bash
go install github.com/wailsapp/wails/v2/cmd/wails@latest
```

### 2. Install Dependencies

```bash
wails doctor
```

### 3. Development Mode

```bash
wails dev
```

### 4. Build for Production

```bash
# Build for current platform
wails build

# Build for specific platform
wails build -platform windows/amd64
wails build -platform darwin/universal
wails build -platform linux/amd64
```

## Architecture

```
┌───────────────────────────────────────────┐
│          Desktop Application               │
│                                            │
│  ┌──────────────────────────────────┐  │
│  │     Wails Frontend (Next.js)     │  │
│  └──────────────────────────────────┘  │
│                  │                       │
│                  │ Go Bridge            │
│                  │                       │
│  ┌──────────────────────────────────┐  │
│  │   Embedded FastAPI Backend    │  │
│  │   (Python subprocess)          │  │
│  └──────────────────────────────────┘  │
│                  │                       │
│  ┌──────────────────────────────────┐  │
│  │        SQLite Database        │  │
│  └──────────────────────────────────┘  │
└───────────────────────────────────────────┘
         │
         │ LAN WebSocket
         │
    ┌────┴────┐
    │         │
┌───┴───┐   ┌─┴────┐
│ iPad  │   │ Stage │
│       │   │ TV    │
└───────┘   └───────┘
```

## LAN Server

The desktop app starts a local server accessible to devices on the same network:

- **Backend API**: `http://<local-ip>:8000`
- **WebSocket**: `ws://<local-ip>:8000/ws`
- **Frontend**: Embedded in desktop app

## Distribution

Built applications are located in `build/bin/`:

- Windows: `.exe`
- macOS: `.app`
- Linux: binary

## Configuration

See `wails.json` for build configuration.
