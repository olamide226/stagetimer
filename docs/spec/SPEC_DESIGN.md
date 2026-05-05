# StagePresenter - Design Specification

## Overview

StagePresenter is a real-time event management platform built on a three-tier architecture:
- **Backend**: FastAPI (Python) with WebSocket support for real-time synchronization
- **Web Frontend**: Next.js 16 with React 19, TypeScript, and Tailwind CSS
- **Desktop Runtime**: Wails (Go) wrapping the web frontend for offline mode

The system uses a hub-and-spoke model where the backend serves as the central hub, broadcasting state changes to all connected clients via WebSocket channels.

---

## Architecture

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client Layer                              │
├─────────────┬─────────────┬─────────────┬──────────────────────┤
│   Control   │   Viewer    │   Lyrics    │  Agenda / Overlay    │
│   Panel     │   Display   │   Display   │     Displays         │
└──────┬──────┴──────┬──────┴──────┬──────┴──────┬───────────────┘
       │             │             │             │
       └─────────────┴─────────────┴─────────────┘
                      │
                 WebSocket
                      │
┌─────────────────────▼─────────────────────────────────────────┐
│                    Backend Layer                               │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │              FastAPI Application                         │ │
│  ├──────────────┬──────────────┬─────────────┬─────────────┤ │
│  │  REST API    │  WebSocket   │   Timer     │   Auth      │ │
│  │  Endpoints   │   Hub        │   Engine    │   Service   │ │
│  └──────┬───────┴──────┬───────┴──────┬──────┴─────┬───────┘ │
│         │              │              │            │          │
└─────────┼──────────────┼──────────────┼────────────┼─────────┘
          │              │              │            │
          └──────────────┴──────────────┴────────────┘
                         │
┌────────────────────────▼──────────────────────────────────────┐
│                   Data Layer                                   │
│  ┌──────────────────────┐      ┌──────────────────────────┐  │
│  │  PostgreSQL (Cloud)  │      │  SQLite (Offline)        │  │
│  │  - Users             │      │  - Rooms                 │  │
│  │  - Rooms             │      │  - Segments              │  │
│  │  - Segments          │      │  - Timers                │  │
│  │  - Timers            │      │  - Messages              │  │
│  └──────────────────────┘      └──────────────────────────┘  │
└───────────────────────────────────────────────────────────────┘
```

### Offline Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Wails Desktop App                         │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Go Backend Runtime                        │ │
│  │  - Embedded FastAPI server                            │ │
│  │  - SQLite database                                     │ │
│  │  - LAN WebSocket server                               │ │
│  └────────────────────┬───────────────────────────────────┘ │
│                       │                                      │
│  ┌────────────────────▼───────────────────────────────────┐ │
│  │           Embedded Web Frontend                        │ │
│  │  - Next.js static export                              │ │
│  │  - Connects to localhost:3000                         │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                       │
                  LAN Network
                       │
        ┌──────────────┴──────────────┐
        │                             │
   ┌────▼─────┐                 ┌────▼─────┐
   │  Tablet  │                 │  Stage   │
   │  Control │                 │  Display │
   └──────────┘                 └──────────┘
```

---

## Components and Interfaces

### Backend Components

#### 1. Authentication Service

**Responsibility**: User registration, login, session management

**Interface**:
```python
class AuthService:
    def register_user(email: str, password: str) -> User
    def authenticate_user(email: str, password: str) -> TokenPair
    def verify_token(token: str) -> User
    def refresh_token(refresh_token: str) -> TokenPair
    def logout(token: str) -> None
```

**Dependencies**:
- Database (User model)
- JWT library (token generation/validation)
- bcrypt (password hashing)

**Error Handling**:
- `UserAlreadyExistsError`: Email already registered
- `InvalidCredentialsError`: Wrong email/password
- `TokenExpiredError`: JWT token expired
- `InvalidTokenError`: Malformed or invalid token

---

#### 2. Room Service

**Responsibility**: Room CRUD operations, ownership validation

**Interface**:
```python
class RoomService:
    def create_room(owner_id: str, name: str) -> Room
    def get_room(room_id: str) -> Room
    def list_user_rooms(user_id: str) -> List[Room]
    def update_room(room_id: str, name: str, user_id: str) -> Room
    def delete_room(room_id: str, user_id: str) -> None
    def verify_ownership(room_id: str, user_id: str) -> bool
```

**Dependencies**:
- Database (Room model)
- SegmentService (cascade delete)
- TimerService (cascade delete)
- WebSocketHub (disconnect clients)

**Error Handling**:
- `RoomNotFoundError`: Room ID doesn't exist
- `UnauthorizedError`: User is not room owner
- `ValidationError`: Invalid room name

---

#### 3. Segment Service

**Responsibility**: Segment CRUD, reordering, lyrics management

**Interface**:
```python
class SegmentService:
    def create_segment(room_id: str, title: str, duration: int, lyrics: str, notes: str) -> Segment
    def get_segment(segment_id: str) -> Segment
    def list_room_segments(room_id: str) -> List[Segment]
    def update_segment(segment_id: str, **kwargs) -> Segment
    def delete_segment(segment_id: str) -> None
    def reorder_segments(room_id: str, segment_ids: List[str]) -> List[Segment]
```

**Dependencies**:
- Database (Segment model)
- WebSocketHub (broadcast changes)

**Error Handling**:
- `SegmentNotFoundError`: Segment ID doesn't exist
- `ValidationError`: Invalid title, duration, or lyrics
- `ReorderError`: Invalid segment order

---

#### 4. Timer Engine

**Responsibility**: Timer state management, countdown/count-up logic, auto-advance

**Interface**:
```python
class TimerEngine:
    def start_timer(room_id: str, segment_id: str) -> TimerState
    def pause_timer(room_id: str) -> TimerState
    def reset_timer(room_id: str) -> TimerState
    def adjust_time(room_id: str, seconds: int) -> TimerState
    def next_segment(room_id: str) -> TimerState
    def get_timer_state(room_id: str) -> TimerState
    def tick(room_id: str) -> TimerState  # Called every 100ms
```

**State Machine**:
```
STOPPED ──start──> RUNNING ──pause──> PAUSED
   ▲                  │                  │
   │                  │                  │
   └──────reset───────┴────────resume────┘
                      │
                   tick (00:00)
                      │
                      ▼
                  COMPLETED ──next──> STOPPED (next segment)
```

**Dependencies**:
- Database (Timer model)
- SegmentService (get segment duration)
- WebSocketHub (broadcast timer updates)
- Background task scheduler (tick every 100ms)

**Error Handling**:
- `TimerNotFoundError`: No timer for room
- `InvalidStateError`: Invalid state transition
- `SegmentNotFoundError`: No segment to advance to

---

#### 5. WebSocket Hub

**Responsibility**: Manage WebSocket connections, broadcast updates, room channels

**Interface**:
```python
class WebSocketHub:
    async def connect(websocket: WebSocket, room_id: str, device_type: str) -> None
    async def disconnect(websocket: WebSocket, room_id: str) -> None
    async def broadcast_to_room(room_id: str, message: dict) -> None
    async def send_to_connection(websocket: WebSocket, message: dict) -> None
    def get_room_connections(room_id: str) -> List[WebSocket]
```

**Message Types**:
```typescript
type WebSocketMessage = 
  | { type: 'timer_update', data: TimerState }
  | { type: 'segment_change', data: Segment }
  | { type: 'message_alert', data: { text: string } }
  | { type: 'room_update', data: Room }
  | { type: 'sync_state', data: RoomState }
```

**Dependencies**:
- FastAPI WebSocket
- In-memory connection registry (room_id -> List[WebSocket])

**Error Handling**:
- `ConnectionError`: WebSocket connection failed
- `BroadcastError`: Failed to send message to client
- Handle client disconnections gracefully

---

### Frontend Components

#### 1. Timer Display Component

**Responsibility**: Render timer with color warnings, handle real-time updates

**Props**:
```typescript
interface TimerDisplayProps {
  timeRemaining: number;  // seconds
  state: 'stopped' | 'running' | 'paused' | 'completed';
  type: 'countdown' | 'countup' | 'clock';
  size: 'small' | 'medium' | 'large';
}
```

**Color Logic**:
- Green: > 5 minutes
- Yellow: 1-5 minutes
- Red: < 1 minute
- Flashing Red: 00:00

**Dependencies**:
- WebSocket context (receive timer updates)
- date-fns (time formatting)

---

#### 2. Control Panel Component

**Responsibility**: Producer controls for timer and segments

**Props**:
```typescript
interface ControlPanelProps {
  roomId: string;
  currentSegment: Segment | null;
  segments: Segment[];
  timerState: TimerState;
}
```

**Actions**:
- Start/Pause/Reset timer
- Add/Subtract time
- Next segment
- Send message
- Edit segment

**Dependencies**:
- API client (POST requests)
- WebSocket context (receive updates)
- React Hook Form (message input)

---

#### 3. Segment List Component

**Responsibility**: Display run-of-show, drag-and-drop reordering

**Props**:
```typescript
interface SegmentListProps {
  roomId: string;
  segments: Segment[];
  activeSegmentId: string | null;
  onReorder: (segmentIds: string[]) => void;
}
```

**Features**:
- Drag-and-drop reordering
- Highlight active segment
- Edit/Delete actions
- Duration display

**Dependencies**:
- @dnd-kit/core (drag-and-drop)
- API client (reorder endpoint)

---

#### 4. Lyrics Display Component

**Responsibility**: Render lyrics with large typography, auto-scroll

**Props**:
```typescript
interface LyricsDisplayProps {
  lyrics: string;
  autoScroll: boolean;
  fontSize: 'medium' | 'large' | 'xlarge';
}
```

**Features**:
- Large centered text
- Optional auto-scroll
- Responsive font sizing

**Dependencies**:
- WebSocket context (receive lyrics updates)

---

#### 5. WebSocket Provider

**Responsibility**: Manage WebSocket connection, provide real-time data to components

**Interface**:
```typescript
interface WebSocketContextValue {
  isConnected: boolean;
  timerState: TimerState | null;
  currentSegment: Segment | null;
  segments: Segment[];
  messages: Message[];
  sendMessage: (message: string) => void;
}
```

**Features**:
- Auto-reconnect on disconnect
- Sync state on reconnect
- Handle all message types
- Provide connection status

**Dependencies**:
- Native WebSocket API
- React Context
- Zustand (state management)

---

## Data Models

### User Model

```python
class User(BaseModel):
    id: str  # UUID
    email: str  # Unique, validated
    password_hash: str  # bcrypt hashed
    created_at: datetime
    updated_at: datetime
```

**Validation**:
- Email: RFC 5322 format
- Password: Min 8 characters (before hashing)

**Indexes**:
- Primary: `id`
- Unique: `email`

---

### Room Model

```python
class Room(BaseModel):
    id: str  # UUID
    owner_id: str  # Foreign key to User
    name: str  # Max 200 characters
    created_at: datetime
    updated_at: datetime
```

**Validation**:
- Name: 1-200 characters, non-empty

**Indexes**:
- Primary: `id`
- Index: `owner_id`

**Relationships**:
- One-to-many: Room -> Segments
- One-to-one: Room -> Timer

---

### Segment Model

```python
class Segment(BaseModel):
    id: str  # UUID
    room_id: str  # Foreign key to Room
    title: str  # Max 200 characters
    duration_seconds: int | None  # Null for count-up
    lyrics: str | None  # Max 5000 characters
    notes: str | None  # Max 1000 characters
    position: int  # Order in sequence
    created_at: datetime
    updated_at: datetime
```

**Validation**:
- Title: 1-200 characters, non-empty
- Duration: >= 0 or null
- Lyrics: <= 5000 characters
- Notes: <= 1000 characters
- Position: >= 0

**Indexes**:
- Primary: `id`
- Index: `room_id, position`

---

### Timer Model

```python
class Timer(BaseModel):
    id: str  # UUID
    room_id: str  # Foreign key to Room (unique)
    segment_id: str | None  # Current segment
    state: TimerState  # stopped, running, paused, completed
    remaining_seconds: int  # Current time
    started_at: datetime | None  # When timer started
    updated_at: datetime
```

**State Enum**:
```python
class TimerState(str, Enum):
    STOPPED = 'stopped'
    RUNNING = 'running'
    PAUSED = 'paused'
    COMPLETED = 'completed'
```

**Validation**:
- State: Must be valid enum value
- Remaining seconds: >= 0

**Indexes**:
- Primary: `id`
- Unique: `room_id`

---

### Message Model

```python
class Message(BaseModel):
    id: str  # UUID
    room_id: str  # Foreign key to Room
    text: str  # Max 100 characters
    created_at: datetime
```

**Validation**:
- Text: 1-100 characters, non-empty

**Indexes**:
- Primary: `id`
- Index: `room_id, created_at`

---

## API Endpoints

### Authentication

```
POST   /api/auth/register
POST   /api/auth/login
POST   /api/auth/refresh
POST   /api/auth/logout
```

### Rooms

```
GET    /api/rooms              # List user's rooms
POST   /api/rooms              # Create room
GET    /api/rooms/{id}         # Get room details
PUT    /api/rooms/{id}         # Update room
DELETE /api/rooms/{id}         # Delete room
```

### Segments

```
GET    /api/rooms/{id}/segments           # List segments
POST   /api/rooms/{id}/segments           # Create segment
PUT    /api/segments/{id}                 # Update segment
DELETE /api/segments/{id}                 # Delete segment
POST   /api/rooms/{id}/segments/reorder   # Reorder segments
```

### Timer

```
GET    /api/rooms/{id}/timer        # Get timer state
POST   /api/rooms/{id}/timer/start  # Start timer
POST   /api/rooms/{id}/timer/pause  # Pause timer
POST   /api/rooms/{id}/timer/reset  # Reset timer
POST   /api/rooms/{id}/timer/adjust # Adjust time
POST   /api/rooms/{id}/timer/next   # Next segment
```

### Messages

```
POST   /api/rooms/{id}/messages    # Send message
GET    /api/rooms/{id}/messages    # Get recent messages
```

### WebSocket

```
WS     /ws/room/{id}               # Connect to room channel
```

---

## Error Handling

### HTTP Error Responses

```typescript
interface ErrorResponse {
  error: string;        // Error type
  message: string;      // User-friendly message
  details?: any;        // Additional context
  timestamp: string;    // ISO 8601
}
```

**Status Codes**:
- `400 Bad Request`: Validation errors
- `401 Unauthorized`: Authentication required
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource doesn't exist
- `409 Conflict`: Duplicate resource
- `500 Internal Server Error`: Unexpected errors

### WebSocket Error Messages

```typescript
{
  type: 'error',
  error: 'connection_lost',
  message: 'WebSocket connection lost. Reconnecting...',
  retry_in: 3000  // milliseconds
}
```

### Frontend Error Handling

**Strategy**:
1. Display toast notifications for user-facing errors
2. Log technical errors to console
3. Retry failed WebSocket connections
4. Show fallback UI for critical failures

**Error Boundaries**:
- Wrap each display mode in error boundary
- Show "Something went wrong" message
- Provide "Reload" button

---

## Testing Strategy

### Backend Testing

**Unit Tests** (pytest):
- Test each service method independently
- Mock database and external dependencies
- Test error conditions and edge cases
- Target: 80% code coverage

**Integration Tests**:
- Test API endpoints end-to-end
- Use test database (SQLite in-memory)
- Test WebSocket message flow
- Test timer engine accuracy

**Load Tests** (Locust):
- Simulate 50 concurrent viewers per room
- Measure WebSocket latency (<200ms)
- Test timer accuracy under load (±100ms)

**Example Test**:
```python
def test_start_timer_countdown():
    # Given
    room = create_test_room()
    segment = create_test_segment(room.id, duration=300)
    
    # When
    timer_state = timer_engine.start_timer(room.id, segment.id)
    
    # Then
    assert timer_state.state == TimerState.RUNNING
    assert timer_state.remaining_seconds == 300
    assert timer_state.started_at is not None
```

---

### Frontend Testing

**Component Tests** (Jest + React Testing Library):
- Test component rendering
- Test user interactions
- Mock WebSocket context
- Test error states

**E2E Tests** (Playwright):
- Test complete user flows
- Test multi-device synchronization
- Test offline mode
- Test real-time updates

**Example Test**:
```typescript
test('timer updates in real-time', async () => {
  // Given
  render(<TimerDisplay timeRemaining={300} state="running" type="countdown" size="large" />);
  
  // When
  act(() => {
    mockWebSocket.emit('timer_update', { remaining_seconds: 299 });
  });
  
  // Then
  expect(screen.getByText('4:59')).toBeInTheDocument();
});
```

---

## Performance Optimization

### Backend Optimizations

1. **Database Indexing**: Index foreign keys and frequently queried fields
2. **Connection Pooling**: Reuse database connections
3. **WebSocket Batching**: Batch timer updates every 100ms instead of continuous stream
4. **Caching**: Cache room state in Redis for faster sync

### Frontend Optimizations

1. **React.memo**: Memoize timer display to prevent unnecessary re-renders
2. **WebSocket Throttling**: Throttle timer updates to 10 FPS (100ms)
3. **Code Splitting**: Lazy load display mode components
4. **Image Optimization**: Use Next.js Image component

---

## Security Considerations

### Authentication
- Passwords hashed with bcrypt (cost factor 12)
- JWT tokens with 7-day expiration
- Refresh tokens stored securely
- HTTPS only in production

### Authorization
- Verify room ownership before edit/delete
- Validate user ID from JWT token
- Prevent unauthorized WebSocket connections

### Input Validation
- Sanitize all user inputs
- Validate data types and lengths
- Prevent SQL injection (use parameterized queries)
- Prevent XSS (escape HTML in lyrics)

### Rate Limiting
- Limit API requests to 100/minute per user
- Limit WebSocket messages to 1000/minute per connection
- Prevent message spam

---

## Deployment Architecture

### Cloud Mode (Production)

```
Cloudflare CDN
      |
   HTTPS/WSS
      |
  Load Balancer
      |
   ┌──┴──┐
   │     │
API-1 API-2  (FastAPI containers)
   │     │
   └──┬──┘
      |
  PostgreSQL
      |
   Redis (PubSub for multi-instance WebSocket)
```

**Infrastructure**:
- Docker containers for FastAPI
- PostgreSQL managed database
- Redis for WebSocket PubSub
- Cloudflare for CDN and DDoS protection

---

### Offline Mode

```
Wails Desktop App
  ├── Go Runtime
  │   ├── Embedded FastAPI server (localhost:3000)
  │   └── SQLite database
  └── Web Frontend (Next.js static export)

LAN Devices connect to: http://<local-ip>:3000
```

**Features**:
- No internet required
- SQLite for local persistence
- LAN WebSocket server
- Optional cloud sync when online

---

## Design Decisions

### Decision 1: WebSocket vs Server-Sent Events (SSE)

**Context**: Need real-time bidirectional communication for timer sync

**Options Considered**:
1. **WebSocket**: Full-duplex, low latency, widely supported
   - Pros: Bidirectional, <200ms latency, mature ecosystem
   - Cons: More complex than SSE, requires connection management

2. **Server-Sent Events (SSE)**: Unidirectional, simpler protocol
   - Pros: Simpler implementation, auto-reconnect
   - Cons: Unidirectional only, requires polling for client->server

**Decision**: WebSocket

**Rationale**: Need bidirectional communication for producer controls and real-time sync. WebSocket provides lower latency and better support for our <200ms requirement.

---

### Decision 2: PostgreSQL vs MongoDB

**Context**: Need database for cloud mode

**Options Considered**:
1. **PostgreSQL**: Relational, ACID compliant, strong consistency
   - Pros: Strong relationships, transactions, mature ecosystem
   - Cons: Schema migrations required

2. **MongoDB**: Document-based, flexible schema
   - Pros: Flexible schema, easy to scale horizontally
   - Cons: Weaker consistency, less suitable for relational data

**Decision**: PostgreSQL

**Rationale**: Our data model has clear relationships (User -> Room -> Segment -> Timer). PostgreSQL provides better consistency guarantees and transaction support for critical timer operations.

---

### Decision 3: Next.js vs Vite + React

**Context**: Need web frontend framework

**Options Considered**:
1. **Next.js 16**: Full-stack framework, app router, server components
   - Pros: Built-in routing, SSR, optimized builds, great DX
   - Cons: Heavier bundle, more opinionated

2. **Vite + React**: Lightweight, fast dev server
   - Pros: Faster dev builds, lighter bundle, more flexible
   - Cons: Need to configure routing, SSR, etc.

**Decision**: Next.js 16

**Rationale**: Next.js provides better DX with built-in routing, optimized production builds, and easier deployment. The app router and server components align well with our architecture.

---

### Decision 4: Wails vs Electron for Desktop

**Context**: Need desktop runtime for offline mode

**Options Considered**:
1. **Wails**: Go + Web frontend, smaller bundle
   - Pros: Smaller binary (~10MB), faster startup, native Go backend
   - Cons: Smaller ecosystem, less mature

2. **Electron**: Node.js + Web frontend, mature ecosystem
   - Pros: Mature, large ecosystem, well-documented
   - Cons: Large binary (~100MB), slower startup

**Decision**: Wails

**Rationale**: Wails produces much smaller binaries and faster startup times, which is critical for offline events. Go's performance is better suited for running the embedded FastAPI server.

---

## Design Validation Checklist

- [x] All requirements addressed in design
- [x] Component responsibilities well-defined
- [x] Interfaces between components specified
- [x] Error handling covers expected failures
- [x] Security considerations addressed (JWT, bcrypt, authorization)
- [x] Performance requirements achievable (<200ms latency, ±100ms accuracy)
- [x] Testing strategy defined (unit, integration, E2E, load)
- [x] Data models validated and indexed
- [x] API endpoints RESTful and consistent
- [x] WebSocket message types defined
- [x] Deployment architecture specified
- [x] Design decisions documented with rationale

---

## Next Phase: Task Planning

Now that the design is complete, we can break it down into actionable implementation tasks in the Tasks specification document.