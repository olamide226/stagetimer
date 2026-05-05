# StagePresenter - Task Planning

## Overview

This document breaks down the StagePresenter design into actionable implementation tasks. Tasks are sequenced to enable incremental progress while respecting dependencies between components.

**Implementation Strategy:** Foundation-First with Feature-Slice validation
- Build core backend services and data models first
- Implement authentication and room management as first vertical slice
- Add timer engine and real-time sync
- Build frontend display modes
- Add offline mode last

**Task Sizing:** Each task should take 2-4 hours to complete

---

## Phase 1: Project Setup and Infrastructure

### Epic 1.1: Backend Foundation

- [ ] **Task 1.1.1: Initialize FastAPI Project**
  - Create project structure with `backend/` directory
  - Set up virtual environment and dependencies (FastAPI, uvicorn, SQLAlchemy, Pydantic, python-jose, bcrypt, websockets)
  - Configure `pyproject.toml` or `requirements.txt`
  - Create main FastAPI app with CORS middleware
  - Add health check endpoint `/api/health`
  - _Requirements: All backend requirements_

- [ ] **Task 1.1.2: Database Configuration**
  - Set up SQLAlchemy with PostgreSQL and SQLite support
  - Create database connection manager with environment-based switching
  - Configure connection pooling
  - Add Alembic for database migrations
  - Create initial migration structure
  - _Requirements: Non-Functional Requirements - Performance, Offline Mode_

- [ ] **Task 1.1.3: Environment Configuration**
  - Create `.env.example` with all required variables
  - Set up environment variable loading (python-dotenv)
  - Configure database URLs, JWT secrets, CORS origins
  - Add environment validation on startup
  - _Requirements: Non-Functional Requirements - Security_

### Epic 1.2: Frontend Foundation

- [ ] **Task 1.2.1: Initialize Next.js Project**
  - Create Next.js 16 project with TypeScript and App Router
  - Configure Tailwind CSS
  - Set up project structure (`app/`, `components/`, `lib/`, `types/`)
  - Configure `next.config.js` for static export support (offline mode)
  - Add ESLint and Prettier
  - _Requirements: All frontend requirements_

- [ ] **Task 1.2.2: API Client Setup**
  - Create API client utility with axios or fetch
  - Add request/response interceptors for JWT tokens
  - Create typed API methods for all endpoints
  - Add error handling and retry logic
  - _Requirements: Non-Functional Requirements - Reliability_

- [ ] **Task 1.2.3: WebSocket Client Setup**
  - Create WebSocket client utility
  - Implement auto-reconnect logic (retry every 3 seconds)
  - Add connection state management
  - Create message type definitions
  - _Requirements: User Story 5.1 - WebSocket Connection_

---

## Phase 2: Authentication and User Management

### Epic 2.1: Backend Authentication

- [ ] **Task 2.1.1: User Data Model**
  - Create User SQLAlchemy model with id, email, password_hash, timestamps
  - Add email validation (RFC 5322 format)
  - Create database migration for users table
  - Add unique constraint on email
  - Add indexes (primary on id, unique on email)
  - _Requirements: User Story 1.1 - User Registration_

- [ ] **Task 2.1.2: Password Hashing Service**
  - Create password hashing utility using bcrypt (cost factor 12)
  - Add `hash_password(password: str) -> str` function
  - Add `verify_password(password: str, hash: str) -> bool` function
  - Add password validation (min 8 characters)
  - _Requirements: User Story 1.1 - User Registration, Non-Functional Requirements - Security_

- [ ] **Task 2.1.3: JWT Token Service**
  - Create JWT token generation utility using python-jose
  - Implement `create_access_token(user_id: str) -> str` with 7-day expiration
  - Implement `verify_token(token: str) -> dict` with error handling
  - Add token payload structure (user_id, exp, iat)
  - _Requirements: User Story 1.3 - Session Management, Non-Functional Requirements - Security_

- [ ] **Task 2.1.4: Authentication Service**
  - Create AuthService class with register_user, authenticate_user, verify_token methods
  - Implement user registration logic with duplicate email check
  - Implement login logic with credential validation
  - Add error classes (UserAlreadyExistsError, InvalidCredentialsError, TokenExpiredError)
  - _Requirements: User Stories 1.1, 1.2, 1.3_

- [ ] **Task 2.1.5: Authentication Endpoints**
  - Create `/api/auth/register` POST endpoint
  - Create `/api/auth/login` POST endpoint
  - Create `/api/auth/logout` POST endpoint
  - Add request/response Pydantic models
  - Add error handling with appropriate HTTP status codes
  - _Requirements: User Stories 1.1, 1.2, 1.3_

- [ ] **Task 2.1.6: Authentication Middleware**
  - Create JWT authentication dependency for FastAPI
  - Implement `get_current_user()` dependency
  - Add token extraction from Authorization header
  - Add 401 Unauthorized responses for invalid/missing tokens
  - _Requirements: User Story 1.2 - User Login, Non-Functional Requirements - Security_

### Epic 2.2: Frontend Authentication

- [ ] **Task 2.2.1: Authentication Context**
  - Create React Context for authentication state
  - Add user state, login, logout, register methods
  - Implement token storage in localStorage
  - Add token refresh logic
  - Add authentication state persistence
  - _Requirements: User Stories 1.1, 1.2, 1.3_

- [ ] **Task 2.2.2: Registration Page**
  - Create `/register` page with email and password form
  - Add form validation (email format, password length)
  - Implement registration API call
  - Add error display for validation and API errors
  - Redirect to dashboard on success
  - _Requirements: User Story 1.1 - User Registration_

- [ ] **Task 2.2.3: Login Page**
  - Create `/login` page with email and password form
  - Add form validation
  - Implement login API call
  - Add error display for invalid credentials
  - Redirect to dashboard on success
  - Add "Already logged in" redirect logic
  - _Requirements: User Story 1.2 - User Login_

- [ ] **Task 2.2.4: Protected Route Component**
  - Create ProtectedRoute wrapper component
  - Check authentication state
  - Redirect to login if not authenticated
  - Add loading state during auth check
  - _Requirements: User Story 1.3 - Session Management_

---

## Phase 3: Room Management

### Epic 3.1: Backend Room Management

- [ ] **Task 3.1.1: Room Data Model**
  - Create Room SQLAlchemy model with id, owner_id, name, timestamps
  - Add foreign key relationship to User
  - Create database migration for rooms table
  - Add indexes (primary on id, index on owner_id)
  - Add name validation (1-200 characters)
  - _Requirements: User Story 2.1 - Create Room_

- [ ] **Task 3.1.2: Room Service**
  - Create RoomService class with CRUD methods
  - Implement `create_room(owner_id, name) -> Room`
  - Implement `get_room(room_id) -> Room`
  - Implement `list_user_rooms(user_id) -> List[Room]`
  - Implement `update_room(room_id, name, user_id) -> Room`
  - Implement `delete_room(room_id, user_id) -> None`
  - Implement `verify_ownership(room_id, user_id) -> bool`
  - Add error classes (RoomNotFoundError, UnauthorizedError, ValidationError)
  - _Requirements: User Stories 2.1, 2.2, 2.3, 2.4_

- [ ] **Task 3.1.3: Room Endpoints**
  - Create `GET /api/rooms` endpoint (list user's rooms)
  - Create `POST /api/rooms` endpoint (create room)
  - Create `GET /api/rooms/{id}` endpoint (get room details)
  - Create `PUT /api/rooms/{id}` endpoint (update room)
  - Create `DELETE /api/rooms/{id}` endpoint (delete room)
  - Add authentication requirement to all endpoints
  - Add ownership verification for update/delete
  - Add request/response Pydantic models
  - _Requirements: User Stories 2.1, 2.2, 2.3, 2.4_

### Epic 3.2: Frontend Room Management

- [ ] **Task 3.2.1: Rooms Dashboard Page**
  - Create `/dashboard` page with room list
  - Fetch user's rooms on mount
  - Display room cards with name, creation date, last modified
  - Add "Create Room" button
  - Add "No rooms yet" empty state
  - Add loading and error states
  - _Requirements: User Story 2.2 - List Rooms_

- [ ] **Task 3.2.2: Create Room Modal**
  - Create CreateRoomModal component
  - Add room name input with validation
  - Implement create room API call
  - Add error handling
  - Redirect to room control panel on success
  - _Requirements: User Story 2.1 - Create Room_

- [ ] **Task 3.2.3: Edit Room Modal**
  - Create EditRoomModal component
  - Pre-fill current room name
  - Add name input with validation
  - Implement update room API call
  - Add ownership check (disable for non-owners)
  - Update room list on success
  - _Requirements: User Story 2.3 - Edit Room_

- [ ] **Task 3.2.4: Delete Room Confirmation**
  - Create DeleteRoomDialog component
  - Add confirmation message with room name
  - Implement delete room API call
  - Add ownership check (disable for non-owners)
  - Redirect to dashboard on success
  - _Requirements: User Story 2.4 - Delete Room_

- [ ] **Task 3.2.5: Room Links Component**
  - Create RoomLinks component for shareable links
  - Generate links for viewer, control, lyrics, agenda, overlay modes
  - Add copy-to-clipboard functionality
  - Add link format: `/room/{id}/{mode}`
  - Display links in room control panel
  - _Requirements: User Story 2.5 - Share Room Links_

---

## Phase 4: Segment Management (Run-of-Show)

### Epic 4.1: Backend Segment Management

- [ ] **Task 4.1.1: Segment Data Model**
  - Create Segment SQLAlchemy model with id, room_id, title, duration_seconds, lyrics, notes, position, timestamps
  - Add foreign key relationship to Room
  - Create database migration for segments table
  - Add indexes (primary on id, index on room_id + position)
  - Add validation (title 1-200 chars, duration >= 0 or null, lyrics <= 5000 chars, notes <= 1000 chars)
  - _Requirements: User Story 3.1 - Create Segment_

- [ ] **Task 4.1.2: Segment Service**
  - Create SegmentService class with CRUD methods
  - Implement `create_segment(room_id, title, duration, lyrics, notes) -> Segment`
  - Implement `get_segment(segment_id) -> Segment`
  - Implement `list_room_segments(room_id) -> List[Segment]`
  - Implement `update_segment(segment_id, **kwargs) -> Segment`
  - Implement `delete_segment(segment_id) -> None`
  - Implement `reorder_segments(room_id, segment_ids) -> List[Segment]`
  - Add automatic position assignment on create
  - Add position resequencing on delete
  - Add error classes (SegmentNotFoundError, ValidationError, ReorderError)
  - _Requirements: User Stories 3.1, 3.2, 3.3, 3.4, 3.5_

- [ ] **Task 4.1.3: Segment Endpoints**
  - Create `GET /api/rooms/{id}/segments` endpoint (list segments)
  - Create `POST /api/rooms/{id}/segments` endpoint (create segment)
  - Create `PUT /api/segments/{id}` endpoint (update segment)
  - Create `DELETE /api/segments/{id}` endpoint (delete segment)
  - Create `POST /api/rooms/{id}/segments/reorder` endpoint (reorder segments)
  - Add authentication requirement
  - Add request/response Pydantic models
  - _Requirements: User Stories 3.1, 3.2, 3.3, 3.4_

### Epic 4.2: Frontend Segment Management

- [ ] **Task 4.2.1: Segment List Component**
  - Create SegmentList component with drag-and-drop support (@dnd-kit/core)
  - Display segments in order with title, duration, edit/delete buttons
  - Highlight active segment
  - Implement drag-and-drop reordering
  - Call reorder API on drop
  - Add loading and error states
  - _Requirements: User Stories 3.3 - Reorder Segments_

- [ ] **Task 4.2.2: Create Segment Form**
  - Create CreateSegmentForm component
  - Add inputs for title, duration, lyrics, notes
  - Add validation (title required, duration positive or empty)
  - Implement create segment API call
  - Add to segment list on success
  - _Requirements: User Story 3.1 - Create Segment_

- [ ] **Task 4.2.3: Edit Segment Modal**
  - Create EditSegmentModal component
  - Pre-fill current segment data
  - Add inputs for title, duration, lyrics, notes
  - Add validation
  - Implement update segment API call
  - Update segment list on success
  - _Requirements: User Story 3.2 - Edit Segment_

- [ ] **Task 4.2.4: Delete Segment Confirmation**
  - Create DeleteSegmentDialog component
  - Add confirmation message with segment title
  - Implement delete segment API call
  - Handle active segment deletion (stop timer, move to next)
  - Update segment list on success
  - _Requirements: User Story 3.4 - Delete Segment_

- [ ] **Task 4.2.5: Lyrics Editor Component**
  - Create LyricsEditor component with textarea
  - Add character counter (max 5000)
  - Add "Lyrics too long" warning at 5000 characters
  - Save lyrics on blur or explicit save
  - _Requirements: User Story 3.5 - Attach Lyrics/Script_

---

## Phase 5: Timer Engine

### Epic 5.1: Backend Timer Engine

- [ ] **Task 5.1.1: Timer Data Model**
  - Create Timer SQLAlchemy model with id, room_id, segment_id, state, remaining_seconds, started_at, updated_at
  - Add TimerState enum (STOPPED, RUNNING, PAUSED, COMPLETED)
  - Create database migration for timers table
  - Add unique constraint on room_id
  - Add validation (state must be valid enum, remaining_seconds >= 0)
  - _Requirements: User Story 4.1 - Start Timer_

- [ ] **Task 5.1.2: Timer Engine Service - Core Logic**
  - Create TimerEngine class
  - Implement `start_timer(room_id, segment_id) -> TimerState`
  - Implement `pause_timer(room_id) -> TimerState`
  - Implement `reset_timer(room_id) -> TimerState`
  - Implement `get_timer_state(room_id) -> TimerState`
  - Add state machine validation (prevent invalid transitions)
  - Add countdown vs count-up logic based on segment duration
  - Add error classes (TimerNotFoundError, InvalidStateError)
  - _Requirements: User Stories 4.1, 4.2, 4.3_

- [ ] **Task 5.1.3: Timer Engine Service - Adjustments**
  - Implement `adjust_time(room_id, seconds) -> TimerState`
  - Add logic to increase/decrease remaining time
  - Prevent negative time (set to 00:00 if would go negative)
  - Handle count-up timer adjustments
  - _Requirements: User Story 4.4 - Adjust Timer_

- [ ] **Task 5.1.4: Timer Engine Service - Segment Navigation**
  - Implement `next_segment(room_id) -> TimerState`
  - Stop current timer
  - Find next segment in sequence
  - Initialize new timer in stopped state
  - Handle last segment (no next segment)
  - _Requirements: User Story 4.6 - Manual Next Segment_

- [ ] **Task 5.1.5: Timer Engine Service - Tick Logic**
  - Implement `tick(room_id) -> TimerState` method
  - Decrement remaining_seconds for countdown timers
  - Increment for count-up timers
  - Detect timer completion (00:00 for countdown)
  - Update timer state to COMPLETED on completion
  - Ensure ±100ms accuracy
  - _Requirements: User Story 4.5 - Auto-Advance, Non-Functional Requirements - Performance_

- [ ] **Task 5.1.6: Timer Background Task Scheduler**
  - Create background task to call tick() every 100ms for running timers
  - Use asyncio or APScheduler
  - Track active timers in memory
  - Add timer to scheduler on start, remove on stop/pause
  - Handle auto-advance on completion (if enabled)
  - _Requirements: User Story 4.5 - Auto-Advance, Non-Functional Requirements - Performance_

- [ ] **Task 5.1.7: Timer Endpoints**
  - Create `GET /api/rooms/{id}/timer` endpoint (get timer state)
  - Create `POST /api/rooms/{id}/timer/start` endpoint (start timer)
  - Create `POST /api/rooms/{id}/timer/pause` endpoint (pause timer)
  - Create `POST /api/rooms/{id}/timer/reset` endpoint (reset timer)
  - Create `POST /api/rooms/{id}/timer/adjust` endpoint (adjust time)
  - Create `POST /api/rooms/{id}/timer/next` endpoint (next segment)
  - Add authentication requirement
  - Add request/response Pydantic models
  - _Requirements: User Stories 4.1, 4.2, 4.3, 4.4, 4.6_

### Epic 5.2: Frontend Timer Display

- [ ] **Task 5.2.1: Timer Display Component**
  - Create TimerDisplay component
  - Add props: timeRemaining, state, type (countdown/countup/clock), size
  - Format time as MM:SS or HH:MM:SS
  - Implement color logic (green > 5min, yellow 1-5min, red < 1min, flashing red at 00:00)
  - Add size variants (small, medium, large)
  - Use date-fns for time formatting
  - _Requirements: User Story 4.7 - Timer Visual Warnings_

- [ ] **Task 5.2.2: Timer Controls Component**
  - Create TimerControls component
  - Add Start/Pause/Reset buttons
  - Add +1min / -1min buttons
  - Add Next Segment button
  - Disable buttons based on timer state
  - Call timer API endpoints on click
  - Add loading states during API calls
  - _Requirements: User Stories 4.1, 4.2, 4.3, 4.4, 4.6_

---

## Phase 6: Real-Time Synchronization

### Epic 6.1: Backend WebSocket Hub

- [ ] **Task 6.1.1: WebSocket Connection Manager**
  - Create WebSocketHub class
  - Implement `connect(websocket, room_id, device_type) -> None`
  - Implement `disconnect(websocket, room_id) -> None`
  - Maintain in-memory registry: `room_id -> List[WebSocket]`
  - Add connection tracking with device type
  - Handle graceful disconnections
  - _Requirements: User Story 5.1 - WebSocket Connection_

- [ ] **Task 6.1.2: WebSocket Broadcast Logic**
  - Implement `broadcast_to_room(room_id, message) -> None`
  - Implement `send_to_connection(websocket, message) -> None`
  - Implement `get_room_connections(room_id) -> List[WebSocket]`
  - Add error handling for failed sends (remove dead connections)
  - Add message serialization (Pydantic to JSON)
  - Ensure <200ms broadcast latency
  - _Requirements: User Story 5.2 - Timer State Sync, Non-Functional Requirements - Performance_

- [ ] **Task 6.1.3: WebSocket Message Types**
  - Define WebSocket message Pydantic models
  - Create `TimerUpdateMessage` with timer state
  - Create `SegmentChangeMessage` with segment data
  - Create `MessageAlertMessage` with text
  - Create `RoomUpdateMessage` with room data
  - Create `SyncStateMessage` with full room state
  - Create `ErrorMessage` with error details
  - _Requirements: User Stories 5.2, 5.3, 5.4_

- [ ] **Task 6.1.4: WebSocket Endpoint**
  - Create `WS /ws/room/{id}` endpoint
  - Accept WebSocket connections
  - Call WebSocketHub.connect() on connection
  - Send initial sync_state message with current room state
  - Listen for client messages (if needed)
  - Call WebSocketHub.disconnect() on close
  - Add error handling and logging
  - _Requirements: User Story 5.1 - WebSocket Connection_

- [ ] **Task 6.1.5: Integrate WebSocket with Services**
  - Update TimerEngine to broadcast timer updates on state changes
  - Update SegmentService to broadcast segment changes
  - Update RoomService to broadcast room updates
  - Call `broadcast_to_room()` after each state change
  - Ensure broadcasts happen within 200ms
  - _Requirements: User Stories 5.2, 5.3, Non-Functional Requirements - Performance_

### Epic 6.2: Frontend WebSocket Integration

- [ ] **Task 6.2.1: WebSocket Provider Component**
  - Create WebSocketProvider React Context
  - Establish WebSocket connection to `/ws/room/{id}`
  - Implement auto-reconnect logic (retry every 3 seconds)
  - Handle connection state (connecting, connected, disconnected)
  - Parse incoming messages by type
  - Provide connection status to child components
  - _Requirements: User Story 5.1 - WebSocket Connection_

- [ ] **Task 6.2.2: WebSocket State Management**
  - Create Zustand store for real-time state
  - Add state: timerState, currentSegment, segments, messages
  - Update state on WebSocket messages
  - Provide selectors for components
  - Add optimistic updates for local actions
  - _Requirements: User Stories 5.2, 5.3, 5.4_

- [ ] **Task 6.2.3: WebSocket Message Handlers**
  - Create handler for `timer_update` messages
  - Create handler for `segment_change` messages
  - Create handler for `message_alert` messages
  - Create handler for `room_update` messages
  - Create handler for `sync_state` messages
  - Update Zustand store in each handler
  - Ensure UI updates within 50ms of message receipt
  - _Requirements: User Stories 5.2, 5.3, 5.4, Non-Functional Requirements - Performance_

- [ ] **Task 6.2.4: Connection Status UI**
  - Create ConnectionStatus component
  - Display connection state (connected, reconnecting, disconnected)
  - Show "Connection slow" warning if latency > 500ms
  - Add visual indicator (green dot for connected, yellow for reconnecting, red for disconnected)
  - _Requirements: User Story 5.2 - Timer State Sync_

---

## Phase 7: Message Broadcasting

### Epic 7.1: Backend Message System

- [ ] **Task 7.1.1: Message Data Model**
  - Create Message SQLAlchemy model with id, room_id, text, created_at
  - Add foreign key relationship to Room
  - Create database migration for messages table
  - Add indexes (primary on id, index on room_id + created_at)
  - Add validation (text 1-100 characters)
  - _Requirements: User Story 5.4 - Message Broadcast_

- [ ] **Task 7.1.2: Message Endpoints**
  - Create `POST /api/rooms/{id}/messages` endpoint (send message)
  - Create `GET /api/rooms/{id}/messages` endpoint (get recent messages)
  - Add authentication requirement
  - Validate message length (1-100 characters)
  - Broadcast message to room via WebSocket on create
  - Return last 50 messages for GET endpoint
  - _Requirements: User Story 5.4 - Message Broadcast_

### Epic 7.2: Frontend Message System

- [ ] **Task 7.2.1: Message Input Component**
  - Create MessageInput component for control panel
  - Add text input with character counter (max 100)
  - Add send button
  - Validate message length
  - Call send message API on submit
  - Clear input on success
  - Display error for empty or too-long messages
  - _Requirements: User Story 5.4 - Message Broadcast_

- [ ] **Task 7.2.2: Message Overlay Component**
  - Create MessageOverlay component for viewer displays
  - Display message text in semi-transparent overlay
  - Position overlay at bottom of screen
  - Auto-hide after 5 seconds
  - Don't block timer display
  - Add fade-in/fade-out animations
  - _Requirements: User Story 5.4 - Message Broadcast_

---

## Phase 8: Display Modes

### Epic 8.1: Viewer Display

- [ ] **Task 8.1.1: Viewer Display Page**
  - Create `/room/{id}/viewer` page
  - Display fullscreen TimerDisplay component (large size)
  - Display lyrics below timer if segment has lyrics
  - Connect to WebSocket for real-time updates
  - Add MessageOverlay component
  - Hide browser UI in fullscreen
  - Add responsive design for mobile/tablet
  - _Requirements: User Story 6.1 - Viewer Display_

### Epic 8.2: Control Panel Display

- [ ] **Task 8.2.1: Control Panel Page**
  - Create `/room/{id}/control` page
  - Display TimerDisplay component (medium size)
  - Display TimerControls component
  - Display SegmentList component
  - Display MessageInput component
  - Display RoomLinks component
  - Connect to WebSocket for real-time updates
  - Add responsive layout (stack on mobile)
  - _Requirements: User Story 6.2 - Control Panel Display_

### Epic 8.3: Lyrics Display

- [ ] **Task 8.3.1: Lyrics Display Page**
  - Create `/room/{id}/lyrics` page
  - Display lyrics in large centered text
  - Use large font size (3-4rem)
  - Center text vertically and horizontally
  - Enable vertical scrolling for long lyrics
  - Display "No lyrics for this segment" when empty
  - Connect to WebSocket for real-time updates
  - Hide browser UI in fullscreen
  - _Requirements: User Story 6.3 - Lyrics Display_

### Epic 8.4: Agenda Display

- [ ] **Task 8.4.1: Agenda Display Page**
  - Create `/room/{id}/agenda` page
  - Display list of all segments with title, duration, status
  - Highlight active segment
  - Mark completed segments with checkmark
  - Show segment position numbers
  - Connect to WebSocket for real-time updates
  - Add responsive design
  - _Requirements: User Story 6.4 - Agenda Display_

### Epic 8.5: OBS Overlay Display

- [ ] **Task 8.5.1: OBS Overlay Page**
  - Create `/room/{id}/overlay` page
  - Display TimerDisplay component with transparent background
  - Display lyrics below timer if present
  - Use high-contrast colors (white text, dark shadow)
  - Remove all browser UI elements
  - Set transparent background in CSS
  - Connect to WebSocket for real-time updates
  - Test in OBS browser source
  - _Requirements: User Story 6.5 - OBS Overlay Display_

---

## Phase 9: Offline Mode

### Epic 9.1: Desktop App with Wails

- [ ] **Task 9.1.1: Initialize Wails Project**
  - Install Wails CLI
  - Create new Wails project with Go backend
  - Configure project structure
  - Set up frontend integration (embed Next.js build)
  - Configure build scripts
  - _Requirements: User Story 7.1 - Local Server Launch_

- [ ] **Task 9.1.2: Embed FastAPI in Wails**
  - Create Go wrapper to launch FastAPI server on localhost:3000
  - Add port conflict detection (try 3000-3010)
  - Start FastAPI as subprocess on app launch
  - Stop FastAPI on app close
  - Add error handling for server startup failures
  - Display server status in app UI
  - _Requirements: User Story 7.1 - Local Server Launch, Edge Cases - Offline Mode_

- [ ] **Task 9.1.3: SQLite Database Initialization**
  - Configure FastAPI to use SQLite in offline mode
  - Create SQLite database file in app data directory
  - Run Alembic migrations on first launch
  - Add database health check
  - Handle database corruption (offer backup restore)
  - _Requirements: User Story 7.3 - Offline Data Persistence, Edge Cases - Offline Mode_

- [ ] **Task 9.1.4: Embed Next.js Frontend**
  - Configure Next.js for static export (`output: 'export'`)
  - Build Next.js app and embed in Wails
  - Configure Wails to serve static files
  - Point frontend to localhost:3000 API
  - Test offline functionality
  - _Requirements: User Story 7.1 - Local Server Launch_

- [ ] **Task 9.1.5: LAN Connection Support**
  - Display local IP address in app UI
  - Generate LAN connection URLs (http://<ip>:3000)
  - Test WebSocket connections from LAN devices
  - Add connection instructions in app
  - _Requirements: User Story 7.2 - LAN Device Connection_

### Epic 9.2: Cloud Sync (Optional)

- [ ] **Task 9.2.1: Cloud Sync Service**
  - Create CloudSyncService in backend
  - Detect internet connection
  - Implement upload local rooms to PostgreSQL
  - Implement download cloud rooms to SQLite
  - Add conflict resolution (last-write-wins)
  - Add sync status tracking
  - _Requirements: User Story 7.4 - Optional Cloud Sync_

- [ ] **Task 9.2.2: Cloud Sync UI**
  - Add "Sync to Cloud" button in desktop app
  - Display sync status (syncing, success, error)
  - Add enable/disable cloud sync toggle
  - Show last sync timestamp
  - Add error messages and retry option
  - _Requirements: User Story 7.4 - Optional Cloud Sync_

---

## Phase 10: Testing and Quality Assurance

### Epic 10.1: Backend Testing

- [ ] **Task 10.1.1: Unit Tests for Services**
  - Write pytest tests for AuthService (register, login, verify_token)
  - Write pytest tests for RoomService (CRUD, ownership)
  - Write pytest tests for SegmentService (CRUD, reorder)
  - Write pytest tests for TimerEngine (state transitions, tick, accuracy)
  - Mock database and external dependencies
  - Target 80% code coverage
  - _Requirements: All backend requirements_

- [ ] **Task 10.1.2: Integration Tests for API**
  - Write pytest tests for authentication endpoints
  - Write pytest tests for room endpoints
  - Write pytest tests for segment endpoints
  - Write pytest tests for timer endpoints
  - Use in-memory SQLite for test database
  - Test error responses and edge cases
  - _Requirements: All backend requirements_

- [ ] **Task 10.1.3: WebSocket Integration Tests**
  - Write pytest tests for WebSocket connection
  - Test message broadcasting
  - Test reconnection logic
  - Test multi-client synchronization
  - Measure latency (<200ms requirement)
  - _Requirements: User Stories 5.1, 5.2, 5.3, 5.4_

- [ ] **Task 10.1.4: Load Testing**
  - Create Locust load test scripts
  - Simulate 50 concurrent viewers per room
  - Measure WebSocket latency under load
  - Measure timer accuracy under load (±100ms)
  - Test database performance
  - _Requirements: Non-Functional Requirements - Performance_

### Epic 10.2: Frontend Testing

- [ ] **Task 10.2.1: Component Unit Tests**
  - Write Jest tests for TimerDisplay component
  - Write Jest tests for TimerControls component
  - Write Jest tests for SegmentList component
  - Write Jest tests for authentication forms
  - Mock WebSocket context
  - Test error states and edge cases
  - _Requirements: All frontend requirements_

- [ ] **Task 10.2.2: E2E Tests with Playwright**
  - Write Playwright test for user registration and login
  - Write Playwright test for room creation and management
  - Write Playwright test for segment creation and editing
  - Write Playwright test for timer controls
  - Write Playwright test for multi-device synchronization
  - Test all display modes
  - _Requirements: All user stories_

- [ ] **Task 10.2.3: Accessibility Testing**
  - Test keyboard navigation
  - Test screen reader compatibility
  - Test color contrast ratios
  - Test focus management
  - Use axe-core for automated a11y testing
  - _Requirements: Non-Functional Requirements - Compatibility_

- [ ] **Task 10.2.4: Cross-Browser Testing**
  - Test on Chrome (latest)
  - Test on Safari (latest)
  - Test on Firefox (latest)
  - Test on mobile Safari (iOS)
  - Test on mobile Chrome (Android)
  - Verify responsive design on different screen sizes
  - _Requirements: Non-Functional Requirements - Compatibility_

---

## Phase 11: Deployment and Documentation

### Epic 11.1: Cloud Deployment

- [ ] **Task 11.1.1: Dockerize Backend**
  - Create Dockerfile for FastAPI app
  - Create docker-compose.yml with PostgreSQL and Redis
  - Configure environment variables
  - Test local Docker deployment
  - Optimize image size
  - _Requirements: All backend requirements_

- [ ] **Task 11.1.2: Deploy to Cloud Provider**
  - Choose cloud provider (AWS, GCP, Azure, or Heroku)
  - Set up managed PostgreSQL database
  - Set up Redis instance
  - Deploy FastAPI containers
  - Configure load balancer
  - Set up SSL/TLS certificates
  - _Requirements: Non-Functional Requirements - Security_

- [ ] **Task 11.1.3: Deploy Frontend to Vercel/Netlify**
  - Configure Next.js for production
  - Set up environment variables
  - Deploy to Vercel or Netlify
  - Configure custom domain
  - Set up Cloudflare CDN
  - Test production deployment
  - _Requirements: All frontend requirements_

- [ ] **Task 11.1.4: CI/CD Pipeline**
  - Set up GitHub Actions for automated testing
  - Add linting and type checking
  - Add automated deployment on merge to main
  - Add database migration automation
  - Add rollback procedures
  - _Requirements: Non-Functional Requirements - Reliability_

### Epic 11.2: Desktop App Distribution

- [ ] **Task 11.2.1: Build Desktop App for Platforms**
  - Build Wails app for macOS
  - Build Wails app for Windows
  - Build Wails app for Linux
  - Test on each platform
  - Create installers/packages
  - _Requirements: User Story 7.1 - Local Server Launch_

- [ ] **Task 11.2.2: Code Signing and Notarization**
  - Sign macOS app with Apple Developer certificate
  - Notarize macOS app
  - Sign Windows app with code signing certificate
  - Test installation on each platform
  - _Requirements: Non-Functional Requirements - Security_

- [ ] **Task 11.2.3: Release and Distribution**
  - Create GitHub releases with binaries
  - Write release notes
  - Create download page on website
  - Add auto-update mechanism (optional)
  - _Requirements: User Story 7.1 - Local Server Launch_

### Epic 11.3: Documentation

- [ ] **Task 11.3.1: User Documentation**
  - Write getting started guide
  - Write user manual for producers
  - Write setup guide for offline mode
  - Write troubleshooting guide
  - Create video tutorials (optional)
  - _Requirements: All user stories_

- [ ] **Task 11.3.2: Developer Documentation**
  - Write API documentation (OpenAPI/Swagger)
  - Write architecture overview
  - Write contributing guide
  - Write deployment guide
  - Document environment variables
  - _Requirements: All requirements_

- [ ] **Task 11.3.3: README and License**
  - Write comprehensive README.md
  - Add project description and features
  - Add installation instructions
  - Add usage examples
  - Add license (MIT, Apache, etc.)
  - Add contributing guidelines
  - _Requirements: All requirements_

---

## Task Completion Checklist

- [ ] All design components have implementation tasks
- [ ] Tasks ordered to respect dependencies
- [ ] Each task produces testable code
- [ ] Requirements references included
- [ ] Scope is appropriate (2-4 hours each)
- [ ] Edge cases addressed in tasks
- [ ] Error handling included in tasks
- [ ] Testing tasks cover all features
- [ ] Deployment tasks complete
- [ ] Documentation tasks complete

---

---

## Phase 1 High-Value Feature Gaps

### Epic 1.4: Enhanced User Experience

- [ ] **Task 1.4.1: Dark Mode Support**
  - Implement system-wide dark mode toggle
  - Create dark theme variants for all components
  - Persist theme preference in localStorage
  - Add automatic theme detection based on system preferences
  - Ensure WCAG AA contrast ratios in both themes
  - _Gap Identified: User comfort during long events, especially in dark venues_
  - _Value: Reduces eye strain, professional appearance in production environments_

- [ ] **Task 1.4.2: Keyboard Shortcuts**
  - Implement global keyboard shortcuts for timer controls (Space=Start/Pause, R=Reset, N=Next)
  - Add keyboard shortcuts for segment navigation (↑/↓ arrows)
  - Add keyboard shortcuts for time adjustments (+/- keys)
  - Display keyboard shortcuts help modal (? key)
  - Make shortcuts configurable in settings
  - _Gap Identified: Power users need faster control methods_
  - _Value: Significantly faster operation during live events_

- [ ] **Task 1.4.3: Multi-Language Support (i18n)**
  - Set up i18next for internationalization
  - Extract all UI strings to translation files
  - Implement language selector in settings
  - Add initial translations (English, Spanish, Portuguese)
  - Support RTL languages (Arabic, Hebrew)
  - _Gap Identified: Global audience needs localized interface_
  - _Value: Expands market reach to non-English speaking users_

### Epic 2.5: Advanced Room Features

- [ ] **Task 2.5.1: Room Templates**
  - Create RoomTemplate data model with template_name, segments, default_settings
  - Implement "Save as Template" functionality
  - Implement "Create from Template" functionality
  - Add template library page with search and filter
  - Include default templates (Sunday Service, Conference Day, Podcast Episode)
  - _Gap Identified: Users recreate similar events repeatedly_
  - _Value: Saves 10-15 minutes of setup time per event_

- [ ] **Task 2.5.2: Room Duplication**
  - Implement "Duplicate Room" functionality
  - Copy all segments, settings, and configurations
  - Auto-increment room name (e.g., "Sunday Service" → "Sunday Service (2)")
  - Preserve segment order and timing
  - _Gap Identified: Weekly events need quick replication_
  - _Value: Reduces setup time for recurring events_

- [ ] **Task 2.5.3: Room Archiving**
  - Add "Archive Room" functionality (soft delete)
  - Create archived rooms view
  - Implement "Restore from Archive" functionality
  - Add auto-archive for rooms older than 90 days (configurable)
  - _Gap Identified: Room list becomes cluttered with old events_
  - _Value: Keeps dashboard organized while preserving history_

### Epic 3.6: Enhanced Segment Features

- [ ] **Task 3.6.1: Segment Categories/Tags**
  - Add category field to Segment model (Music, Speaking, Break, Transition, etc.)
  - Implement color-coding by category
  - Add category filter in agenda view
  - Create category management interface
  - _Gap Identified: Difficult to visually distinguish segment types_
  - _Value: Faster navigation and better visual organization_

- [ ] **Task 3.6.2: Segment Notes and Attachments**
  - Expand notes field with rich text editor
  - Add file attachment support (PDFs, images, audio)
  - Display attachments in control panel
  - Add attachment preview functionality
  - Implement cloud storage integration (S3, Cloudinary)
  - _Gap Identified: Need to reference external resources during events_
  - _Value: Centralizes all event materials in one place_

- [ ] **Task 3.6.3: Bulk Segment Operations**
  - Implement multi-select for segments
  - Add bulk delete functionality
  - Add bulk category assignment
  - Add bulk time adjustment (add/subtract X minutes from selected)
  - Implement CSV import/export for segments
  - _Gap Identified: Managing large run-of-shows is tedious_
  - _Value: Saves significant time for events with 20+ segments_

### Epic 4.8: Advanced Timer Features

- [ ] **Task 4.8.1: Timer Presets and Warnings**
  - Add configurable warning thresholds (custom times for yellow/red)
  - Implement custom warning sounds/alerts
  - Add visual flash patterns (slow/fast blink options)
  - Create timer preset library (5min, 10min, 15min, 30min, 60min)
  - _Gap Identified: Different events need different warning timings_
  - _Value: Customizable to specific production needs_

- [ ] **Task 4.8.2: Timer History and Analytics**
  - Create TimerLog model to track all timer events
  - Record actual vs. planned duration for each segment
  - Generate post-event report with timing analytics
  - Display variance metrics (on-time, early, late)
  - Add export to PDF/CSV functionality
  - _Gap Identified: No way to review event timing performance_
  - _Value: Helps improve future event planning and scheduling_

- [ ] **Task 4.8.3: Multiple Timer Modes**
  - Implement "Time of Day" clock mode (shows current time)
  - Implement "Target Time" mode (counts down to specific time, e.g., 11:00 AM)
  - Implement "Elapsed Time" mode (total event duration)
  - Add mode switcher in control panel
  - Allow different modes on different displays simultaneously
  - _Gap Identified: Different production scenarios need different timer types_
  - _Value: Flexibility for various event types and workflows_

### Epic 5.5: Enhanced Real-Time Features

- [ ] **Task 5.5.1: Device Management Dashboard**
  - Display list of all connected devices with device type and connection time
  - Show connection quality indicators (latency, packet loss)
  - Implement "Kick Device" functionality for unauthorized connections
  - Add device naming/labeling capability
  - Show which display mode each device is using
  - _Gap Identified: No visibility into connected devices_
  - _Value: Better control and troubleshooting during events_

- [ ] **Task 5.5.2: Connection Quality Monitoring**
  - Implement latency measurement (ping/pong)
  - Display connection quality badge (Excellent/Good/Fair/Poor)
  - Log connection drops and reconnections
  - Add alert when connection quality degrades
  - Show historical connection quality graph
  - _Gap Identified: No way to diagnose sync issues_
  - _Value: Proactive identification of network problems_

- [ ] **Task 5.5.3: Presenter Feedback System**
  - Add "Request More Time" button on viewer displays
  - Add "Ready to Continue" signal from presenter
  - Implement two-way communication channel
  - Display presenter signals in control panel
  - Add customizable quick-response buttons
  - _Gap Identified: One-way communication limits flexibility_
  - _Value: Enables dynamic event flow adjustments_

### Epic 6.6: Additional Display Modes

- [ ] **Task 6.6.1: Countdown-Only Display**
  - Create minimalist countdown display (timer only, no lyrics)
  - Implement extra-large timer font option
  - Add background color customization
  - Support custom fonts
  - _Gap Identified: Some scenarios need timer-only view_
  - _Value: Cleaner display for specific use cases_

- [ ] **Task 6.6.2: Dual-Timer Display**
  - Display both segment timer and total event elapsed time
  - Add "Time Remaining in Event" calculation
  - Implement split-screen layout options
  - _Gap Identified: Need to track both segment and total time_
  - _Value: Better overall event time management_

- [ ] **Task 6.6.3: Confidence Monitor Display**
  - Show current segment + next 3 segments preview
  - Display segment notes for presenter reference
  - Add "time until next segment" indicator
  - Implement scrollable notes view
  - _Gap Identified: Presenters need to see what's coming next_
  - _Value: Reduces presenter anxiety and improves flow_

### Epic 7.5: Enhanced Offline Features

- [ ] **Task 7.5.1: Offline Asset Caching**
  - Implement service worker for offline functionality
  - Cache all static assets (CSS, JS, fonts, images)
  - Enable offline access to web interface
  - Add "Available Offline" indicator
  - _Gap Identified: Web version requires internet even with local server_
  - _Value: True offline capability for web interface_

- [ ] **Task 7.5.2: Local Network Discovery**
  - Implement mDNS/Bonjour for automatic server discovery
  - Display "Available Servers" list on LAN
  - Add QR code generation for easy mobile connection
  - Implement one-click connection to discovered servers
  - _Gap Identified: Manual IP entry is error-prone_
  - _Value: Faster and easier device setup on local networks_

- [ ] **Task 7.5.3: Backup and Restore**
  - Implement "Export All Data" functionality (JSON/ZIP)
  - Implement "Import Data" functionality
  - Add automatic backup scheduling (daily/weekly)
  - Create backup file browser with restore points
  - Add backup to cloud storage option
  - _Gap Identified: No data backup mechanism_
  - _Value: Protects against data loss_

---

## Phase 2 Roadmap: Nice-to-Have Features (Greater Effort)

### Epic P2.1: Advanced Collaboration Features

- [ ] **Task P2.1.1: Multi-User Collaboration**
  - Implement role-based access control (Owner, Editor, Viewer)
  - Add user invitation system with email invites
  - Implement real-time collaborative editing (CRDT or OT)
  - Show "Currently Editing" indicators for other users
  - Add user presence indicators (who's online)
  - Implement permission management UI
  - _Effort: 3-4 weeks_
  - _Value: Enables team-based event management_

- [ ] **Task P2.1.2: Comments and Annotations**
  - Add comment threads on segments
  - Implement @mentions for team members
  - Add comment notifications
  - Create comment resolution workflow
  - Display comment count badges
  - _Effort: 2-3 weeks_
  - _Value: Improves team communication and planning_

- [ ] **Task P2.1.3: Version History and Rollback**
  - Implement event versioning system
  - Track all changes with timestamps and user attribution
  - Create version comparison view (diff)
  - Implement rollback to previous versions
  - Add "Restore Deleted Segment" functionality
  - _Effort: 2-3 weeks_
  - _Value: Protects against accidental changes_

### Epic P2.2: Advanced Integration Features

- [ ] **Task P2.2.1: Calendar Integration**
  - Integrate with Google Calendar API
  - Integrate with Microsoft Outlook Calendar
  - Auto-create calendar events from rooms
  - Sync event times with calendar
  - Add calendar import for segment creation
  - _Effort: 2-3 weeks_
  - _Value: Reduces duplicate data entry_

- [ ] **Task P2.2.2: Planning Center Integration**
  - Integrate with Planning Center Services API
  - Import service plans as rooms
  - Sync segment updates bidirectionally
  - Map Planning Center items to segment categories
  - _Effort: 3-4 weeks_
  - _Value: Major workflow improvement for churches_

- [ ] **Task P2.2.3: ProPresenter Integration**
  - Integrate with ProPresenter API
  - Auto-advance ProPresenter slides on segment change
  - Sync timer state with ProPresenter
  - Trigger ProPresenter macros from segments
  - _Effort: 2-3 weeks_
  - _Value: Seamless presentation software integration_

- [ ] **Task P2.2.4: Webhook System**
  - Implement configurable webhooks for events
  - Support events: timer_start, timer_complete, segment_change, message_sent
  - Add webhook delivery logs and retry logic
  - Create webhook testing interface
  - Support authentication (API keys, OAuth)
  - _Effort: 2 weeks_
  - _Value: Enables custom integrations and automation_

### Epic P2.3: Advanced Analytics and Reporting

- [ ] **Task P2.3.1: Comprehensive Analytics Dashboard**
  - Create analytics data models (event metrics, user activity)
  - Build analytics dashboard with charts and graphs
  - Track metrics: total events, average duration, on-time percentage
  - Implement date range filtering and comparison
  - Add export to PDF/Excel functionality
  - _Effort: 3-4 weeks_
  - _Value: Data-driven event improvement insights_

- [ ] **Task P2.3.2: Audience Engagement Metrics**
  - Track viewer count over time
  - Measure engagement (active viewers, connection duration)
  - Generate heatmaps of viewer activity
  - Create engagement reports
  - _Effort: 2-3 weeks_
  - _Value: Understand audience behavior patterns_

- [ ] **Task P2.3.3: Custom Reports Builder**
  - Create drag-and-drop report builder
  - Support custom metrics and dimensions
  - Implement scheduled report generation
  - Add email delivery of reports
  - Support multiple export formats
  - _Effort: 3-4 weeks_
  - _Value: Flexible reporting for various stakeholders_

### Epic P2.4: Advanced Customization Features

- [ ] **Task P2.4.1: Custom Branding**
  - Add organization logo upload
  - Implement custom color scheme editor
  - Support custom fonts
  - Create white-label mode (remove StagePresenter branding)
  - Add custom CSS injection for advanced users
  - _Effort: 2-3 weeks_
  - _Value: Professional branded experience_

- [ ] **Task P2.4.2: Display Layout Customization**
  - Create drag-and-drop layout editor
  - Support custom widget placement (timer, lyrics, notes, etc.)
  - Implement layout presets library
  - Add responsive layout breakpoints
  - Support per-device layout configurations
  - _Effort: 4-5 weeks_
  - _Value: Highly customizable displays for unique needs_

- [ ] **Task P2.4.3: Advanced Theming System**
  - Create theme editor with live preview
  - Support gradient backgrounds and custom images
  - Implement animation customization (transitions, effects)
  - Add theme marketplace for sharing
  - Support theme import/export
  - _Effort: 3-4 weeks_
  - _Value: Unlimited visual customization_

### Epic P2.5: Mobile Native Applications

- [ ] **Task P2.5.1: iOS Native App**
  - Build iOS app with Swift/SwiftUI or React Native
  - Implement all viewer display modes
  - Add control panel functionality
  - Support offline mode with local storage
  - Publish to App Store
  - _Effort: 6-8 weeks_
  - _Value: Native iOS experience, better performance_

- [ ] **Task P2.5.2: Android Native App**
  - Build Android app with Kotlin or React Native
  - Implement all viewer display modes
  - Add control panel functionality
  - Support offline mode with local storage
  - Publish to Google Play Store
  - _Effort: 6-8 weeks_
  - _Value: Native Android experience, better performance_

- [ ] **Task P2.5.3: Mobile-Specific Features**
  - Implement push notifications for event reminders
  - Add mobile camera integration for QR code scanning
  - Support mobile-optimized gestures (swipe to next segment)
  - Implement battery optimization for long events
  - Add mobile widget for quick access
  - _Effort: 2-3 weeks_
  - _Value: Enhanced mobile user experience_

### Epic P2.6: Advanced Audio/Video Features

- [ ] **Task P2.6.1: Audio Cues and Playback**
  - Add audio file upload for segments
  - Implement auto-play audio on segment start
  - Support background music during segments
  - Add volume control and fade in/out
  - Implement audio cue library
  - _Effort: 3-4 weeks_
  - _Value: Automated audio playback for events_

- [ ] **Task P2.6.2: Video Background Support**
  - Add video file upload for display backgrounds
  - Support video loops and auto-play
  - Implement video overlay with timer/lyrics on top
  - Add video playback controls
  - Support YouTube/Vimeo embed integration
  - _Effort: 3-4 weeks_
  - _Value: Rich visual backgrounds for displays_

- [ ] **Task P2.6.3: Live Video Streaming Integration**
  - Integrate with RTMP streaming services
  - Add live stream preview in control panel
  - Implement stream health monitoring
  - Support multi-platform streaming (YouTube, Facebook, Twitch)
  - Add stream recording functionality
  - _Effort: 4-6 weeks_
  - _Value: All-in-one event production platform_

### Epic P2.7: AI-Powered Features

- [ ] **Task P2.7.1: AI-Assisted Segment Creation**
  - Implement AI-powered segment suggestions based on event type
  - Auto-generate segment titles from descriptions
  - Suggest optimal segment durations based on historical data
  - Auto-categorize segments using NLP
  - _Effort: 4-5 weeks_
  - _Value: Faster event planning with intelligent assistance_

- [ ] **Task P2.7.2: Intelligent Time Predictions**
  - Train ML model on historical event data
  - Predict actual segment durations based on content
  - Suggest schedule adjustments to stay on time
  - Provide real-time "projected end time" calculations
  - _Effort: 5-6 weeks_
  - _Value: More accurate event scheduling_

- [ ] **Task P2.7.3: Auto-Generated Transcripts and Summaries**
  - Integrate speech-to-text for live transcription
  - Auto-generate segment summaries post-event
  - Create searchable transcript archive
  - Implement keyword extraction and tagging
  - _Effort: 4-5 weeks_
  - _Value: Automatic documentation and searchability_

### Epic P2.8: Enterprise Features

- [ ] **Task P2.8.1: Organization Management**
  - Create Organization entity with multiple users
  - Implement organization-level settings and billing
  - Add team management interface
  - Support department/group hierarchies
  - Implement organization-wide templates and assets
  - _Effort: 4-5 weeks_
  - _Value: Multi-team enterprise support_

- [ ] **Task P2.8.2: Advanced Security Features**
  - Implement SSO (SAML, OAuth2)
  - Add two-factor authentication (2FA)
  - Implement IP whitelisting
  - Add audit logs for all actions
  - Support GDPR compliance tools (data export, deletion)
  - _Effort: 3-4 weeks_
  - _Value: Enterprise-grade security_

- [ ] **Task P2.8.3: SLA and Uptime Monitoring**
  - Implement health check endpoints
  - Add uptime monitoring dashboard
  - Create incident response system
  - Implement automatic failover
  - Add status page for users
  - _Effort: 3-4 weeks_
  - _Value: Enterprise reliability guarantees_

### Epic P2.9: Accessibility Enhancements

- [ ] **Task P2.9.1: Screen Reader Optimization**
  - Implement comprehensive ARIA labels
  - Add screen reader announcements for timer changes
  - Create audio-only mode for visually impaired users
  - Test with NVDA, JAWS, VoiceOver
  - _Effort: 2-3 weeks_
  - _Value: Full accessibility for visually impaired users_

- [ ] **Task P2.9.2: High Contrast and Large Text Modes**
  - Implement high contrast theme (WCAG AAA)
  - Add adjustable font size controls (up to 200%)
  - Support system font size preferences
  - Create simplified UI mode with reduced visual complexity
  - _Effort: 2 weeks_
  - _Value: Accessibility for users with visual impairments_

- [ ] **Task P2.9.3: Closed Captioning Support**
  - Add closed caption display for audio/video content
  - Support multiple caption languages
  - Implement caption styling customization
  - Add caption file import (SRT, VTT)
  - _Effort: 2-3 weeks_
  - _Value: Accessibility for deaf and hard-of-hearing users_

---

## Phase 2 Roadmap Summary

**Total Phase 2 Epics:** 9  
**Total Phase 2 Tasks:** 35+  
**Estimated Effort:** 80-120 weeks (can be parallelized across team)

**Priority Tiers:**

**Tier 1 (High Value, Moderate Effort) - Recommended Next:**
- Multi-User Collaboration (P2.1.1)
- Keyboard Shortcuts (1.4.2)
- Room Templates (2.5.1)
- Timer History and Analytics (4.8.2)
- Webhook System (2.2.4)

**Tier 2 (High Value, High Effort) - Strategic Investments:**
- Planning Center Integration (P2.2.2)
- Mobile Native Apps (P2.5.1, P2.5.2)
- Display Layout Customization (P2.4.2)
- AI-Assisted Features (P2.7.1, P2.7.2)

**Tier 3 (Nice-to-Have, Lower Priority):**
- Custom Branding (P2.4.1)
- Advanced Theming (P2.4.3)
- Video Features (P2.6.2, P2.6.3)
- Enterprise Features (P2.8.x)

**Implementation Strategy for Phase 2:**
1. Complete Phase 1 core functionality first
2. Gather user feedback from beta testing
3. Prioritize Phase 2 features based on user demand
4. Implement Tier 1 features incrementally
5. Evaluate market fit before investing in Tier 2 features
6. Consider Tier 3 features for premium/enterprise plans

---

## Summary

**Total Phases:** 11 (Phase 1) + Phase 2 Roadmap  
**Total Epics:** 30+ (Phase 1) + 9 (Phase 2)  
**Total Tasks:** 100+ (Phase 1) + 35+ (Phase 2)  

**Estimated Timeline:** 
- Phase 1: 12-16 weeks for full implementation
- Phase 2: 80-120 weeks (parallelizable, selective implementation)

**Critical Path:**
1. Project setup (Phase 1)
2. Authentication (Phase 2)
3. Room management (Phase 3)
4. Segment management (Phase 4)
5. Timer engine (Phase 5)
6. Real-time sync (Phase 6)
7. Display modes (Phase 8)
8. Testing (Phase 10)
9. Deployment (Phase 11)
10. High-value gaps (Phase 1 additions)
11. Phase 2 features (selective, based on user demand)

**Parallel Work Opportunities:**
- Frontend and backend can be developed in parallel after Phase 1
- Display modes can be built in parallel after Phase 6
- Offline mode (Phase 9) can be developed independently
- Documentation (Phase 11.3) can be written throughout development
- Phase 1 gap features can be integrated during main development
- Phase 2 features can be developed post-launch based on priorities

**Next Steps:**
1. Review and validate task breakdown
2. Prioritize Phase 1 gap features for inclusion in initial release
3. Assign tasks to team members (if applicable)
4. Set up project management board (GitHub Projects, Jira, etc.)
5. Begin implementation with Phase 1
6. Track progress and update task status
7. Collect user feedback during beta
8. Refine Phase 2 roadmap based on user needs
9. Iterate on spec if implementation reveals gaps