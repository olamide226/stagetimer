# StagePresenter - Requirements Specification

## Project Context

**Project:** StagePresenter (working title)
**Technology Stack:**
- Backend: FastAPI (Python)
- Web: Next.js 16 (React 19, TypeScript, Tailwind CSS)
- Desktop: Wails (Go + Web frontend)
- Database: PostgreSQL (cloud) / SQLite (offline)
- Real-time: WebSocket

**Target Users:**
- Churches
- Conferences
- Livestream studios
- Event organizers
- Schools
- Podcast studios

**Key Constraints:**
- Latency < 200ms for real-time sync
- Timer accuracy ±100ms
- Support 50 concurrent viewers per room
- Mobile responsive UI
- Works on Chrome, Safari, Firefox
- Must support offline LAN mode without internet

---

## Phase 1: Requirements Gathering

### Epic 1: User Authentication & Authorization

#### User Story 1.1: User Registration
**As a** new user  
**I want to** create an account  
**So that** I can manage my own rooms and events

**Acceptance Criteria:**
1. WHEN user provides valid email and password THEN system SHALL create new account with unique ID
2. WHEN user provides existing email THEN system SHALL display "Email already registered" error
3. WHEN user provides password shorter than 8 characters THEN system SHALL display "Password must be at least 8 characters" error
4. WHEN user provides invalid email format THEN system SHALL display "Invalid email format" error
5. WHEN account creation succeeds THEN system SHALL send confirmation email
6. WHEN account creation succeeds THEN system SHALL automatically log user in

#### User Story 1.2: User Login
**As a** registered user  
**I want to** log into my account  
**So that** I can access my rooms and manage events

**Acceptance Criteria:**
1. WHEN user provides valid email and password THEN system SHALL authenticate and create session
2. WHEN user provides invalid credentials THEN system SHALL display "Invalid email or password" error
3. WHEN user successfully logs in THEN system SHALL redirect to rooms dashboard
4. WHEN user session expires THEN system SHALL redirect to login page
5. WHEN user is already logged in AND visits login page THEN system SHALL redirect to dashboard

#### User Story 1.3: Session Management
**As a** logged-in user  
**I want to** maintain my session securely  
**So that** I don't have to re-login frequently

**Acceptance Criteria:**
1. WHEN user logs in THEN system SHALL issue JWT token with 7-day expiration
2. WHEN user closes browser AND returns within 7 days THEN system SHALL maintain session
3. WHEN user clicks logout THEN system SHALL invalidate session and clear tokens
4. WHEN token expires THEN system SHALL redirect to login page

---

### Epic 2: Room Management

#### User Story 2.1: Create Room
**As a** producer  
**I want to** create a new room  
**So that** I can manage a specific event or program

**Acceptance Criteria:**
1. WHEN user provides valid room name THEN system SHALL create room with unique ID
2. WHEN user creates room THEN system SHALL set user as room owner
3. WHEN user creates room THEN system SHALL generate shareable room links for all display types
4. WHEN user provides empty room name THEN system SHALL display "Room name is required" error
5. WHEN room creation succeeds THEN system SHALL redirect to room control panel

#### User Story 2.2: List Rooms
**As a** producer  
**I want to** view all my rooms  
**So that** I can select which event to manage

**Acceptance Criteria:**
1. WHEN user visits dashboard THEN system SHALL display list of user's rooms
2. WHEN user has no rooms THEN system SHALL display "No rooms yet" message with create button
3. WHEN user has rooms THEN system SHALL display room name, creation date, and last modified date
4. WHEN user clicks room THEN system SHALL navigate to room control panel

#### User Story 2.3: Edit Room
**As a** producer  
**I want to** edit room details  
**So that** I can update event information

**Acceptance Criteria:**
1. WHEN user is room owner AND clicks edit THEN system SHALL display room edit form
2. WHEN user updates room name THEN system SHALL save changes and update display
3. WHEN user provides empty room name THEN system SHALL display "Room name is required" error
4. WHEN user is not room owner THEN system SHALL deny edit access

#### User Story 2.4: Delete Room
**As a** producer  
**I want to** delete a room  
**So that** I can remove old or unused events

**Acceptance Criteria:**
1. WHEN user is room owner AND clicks delete THEN system SHALL display confirmation dialog
2. WHEN user confirms deletion THEN system SHALL delete room and all associated segments, timers, and messages
3. WHEN user confirms deletion THEN system SHALL disconnect all active device connections
4. WHEN user is not room owner THEN system SHALL deny delete access
5. WHEN room is deleted THEN system SHALL redirect to rooms dashboard

#### User Story 2.5: Share Room Links
**As a** producer  
**I want to** generate shareable links for different display types  
**So that** I can connect multiple devices to the event

**Acceptance Criteria:**
1. WHEN user views room control panel THEN system SHALL display shareable links for viewer, control, lyrics, agenda, and overlay modes
2. WHEN user clicks copy link THEN system SHALL copy link to clipboard
3. WHEN user opens viewer link THEN system SHALL display timer and lyrics view
4. WHEN user opens control link THEN system SHALL display full control panel
5. WHEN user opens lyrics link THEN system SHALL display lyrics-only view
6. WHEN user opens agenda link THEN system SHALL display full run-of-show schedule
7. WHEN user opens overlay link THEN system SHALL display OBS-compatible overlay

---

### Epic 3: Segment Management (Run-of-Show)

#### User Story 3.1: Create Segment
**As a** producer  
**I want to** add segments to the run-of-show  
**So that** I can structure the event program

**Acceptance Criteria:**
1. WHEN user provides segment title and duration THEN system SHALL create segment with unique ID
2. WHEN user creates segment THEN system SHALL assign next available position in sequence
3. WHEN user provides title without duration THEN system SHALL create segment with null duration
4. WHEN user provides empty title THEN system SHALL display "Segment title is required" error
5. WHEN user provides negative duration THEN system SHALL display "Duration must be positive" error
6. WHEN segment creation succeeds THEN system SHALL update agenda view for all connected devices

#### User Story 3.2: Edit Segment
**As a** producer  
**I want to** edit segment details  
**So that** I can update program information

**Acceptance Criteria:**
1. WHEN user clicks edit segment THEN system SHALL display segment edit form
2. WHEN user updates title, duration, lyrics, or notes THEN system SHALL save changes
3. WHEN user updates segment THEN system SHALL broadcast changes to all connected devices
4. WHEN user provides empty title THEN system SHALL display "Segment title is required" error
5. WHEN user provides negative duration THEN system SHALL display "Duration must be positive" error

#### User Story 3.3: Reorder Segments
**As a** producer  
**I want to** reorder segments  
**So that** I can adjust the program flow

**Acceptance Criteria:**
1. WHEN user drags segment to new position THEN system SHALL update segment positions
2. WHEN user reorders segments THEN system SHALL maintain position sequence without gaps
3. WHEN user reorders segments THEN system SHALL broadcast updated order to all connected devices
4. WHEN segment is currently active THEN system SHALL allow reordering without affecting timer

#### User Story 3.4: Delete Segment
**As a** producer  
**I want to** delete a segment  
**So that** I can remove items from the program

**Acceptance Criteria:**
1. WHEN user clicks delete segment THEN system SHALL display confirmation dialog
2. WHEN user confirms deletion THEN system SHALL delete segment and associated timer
3. WHEN user confirms deletion THEN system SHALL resequence remaining segments
4. WHEN user confirms deletion THEN system SHALL broadcast updated agenda to all connected devices
5. WHEN segment is currently active AND user deletes it THEN system SHALL stop timer and move to next segment

#### User Story 3.5: Attach Lyrics/Script
**As a** producer  
**I want to** add lyrics or script text to segments  
**So that** presenters can view content on stage displays

**Acceptance Criteria:**
1. WHEN user adds lyrics to segment THEN system SHALL save text content
2. WHEN user adds lyrics THEN system SHALL display lyrics on viewer and lyrics displays
3. WHEN user updates lyrics THEN system SHALL broadcast changes to all connected devices
4. WHEN lyrics exceed 5000 characters THEN system SHALL display "Lyrics too long" warning
5. WHEN segment has no lyrics THEN viewer display SHALL show timer only

---

### Epic 4: Timer Engine

#### User Story 4.1: Start Timer
**As a** producer  
**I want to** start the timer for current segment  
**So that** the event can proceed on schedule

**Acceptance Criteria:**
1. WHEN user clicks start AND timer is stopped THEN system SHALL start countdown from segment duration
2. WHEN user clicks start AND timer is paused THEN system SHALL resume from remaining time
3. WHEN timer starts THEN system SHALL broadcast timer state to all connected devices within 200ms
4. WHEN timer starts THEN system SHALL update timer state to "running"
5. WHEN segment has no duration THEN system SHALL start count-up timer from 00:00

#### User Story 4.2: Pause Timer
**As a** producer  
**I want to** pause the timer  
**So that** I can handle interruptions or delays

**Acceptance Criteria:**
1. WHEN user clicks pause AND timer is running THEN system SHALL pause timer at current time
2. WHEN timer pauses THEN system SHALL broadcast paused state to all connected devices within 200ms
3. WHEN timer pauses THEN system SHALL preserve remaining time
4. WHEN timer is already paused THEN pause button SHALL be disabled

#### User Story 4.3: Reset Timer
**As a** producer  
**I want to** reset the timer  
**So that** I can restart a segment from the beginning

**Acceptance Criteria:**
1. WHEN user clicks reset THEN system SHALL stop timer and reset to segment duration
2. WHEN timer resets THEN system SHALL broadcast reset state to all connected devices within 200ms
3. WHEN timer resets THEN system SHALL update timer state to "stopped"
4. WHEN segment has no duration THEN reset SHALL set timer to 00:00

#### User Story 4.4: Adjust Timer
**As a** producer  
**I want to** add or subtract time from the timer  
**So that** I can adapt to schedule changes in real-time

**Acceptance Criteria:**
1. WHEN user clicks add time THEN system SHALL increase remaining time by 1 minute
2. WHEN user clicks subtract time THEN system SHALL decrease remaining time by 1 minute
3. WHEN user adjusts time THEN system SHALL broadcast updated time to all connected devices within 200ms
4. WHEN remaining time is less than 1 minute AND user subtracts THEN system SHALL set time to 00:00
5. WHEN timer is count-up THEN add/subtract SHALL adjust from current time

#### User Story 4.5: Auto-Advance to Next Segment
**As a** producer  
**I want to** automatically move to the next segment when timer completes  
**So that** the program flows smoothly

**Acceptance Criteria:**
1. WHEN countdown timer reaches 00:00 THEN system SHALL update timer state to "completed"
2. WHEN timer completes AND auto-advance is enabled THEN system SHALL move to next segment
3. WHEN timer completes AND there is no next segment THEN system SHALL stop at 00:00
4. WHEN moving to next segment THEN system SHALL broadcast segment change to all connected devices
5. WHEN moving to next segment THEN system SHALL initialize new timer in stopped state

#### User Story 4.6: Manual Next Segment
**As a** producer  
**I want to** manually advance to the next segment  
**So that** I can skip ahead when needed

**Acceptance Criteria:**
1. WHEN user clicks next segment THEN system SHALL stop current timer
2. WHEN user clicks next segment THEN system SHALL move to next segment in sequence
3. WHEN user clicks next segment THEN system SHALL broadcast segment change to all connected devices within 200ms
4. WHEN current segment is last segment THEN next button SHALL be disabled
5. WHEN moving to next segment THEN system SHALL initialize new timer in stopped state

#### User Story 4.7: Timer Visual Warnings
**As a** viewer  
**I want to** see visual warnings as time runs out  
**So that** I can pace my presentation

**Acceptance Criteria:**
1. WHEN remaining time is greater than 5 minutes THEN timer SHALL display in green
2. WHEN remaining time is 5 minutes or less THEN timer SHALL display in yellow
3. WHEN remaining time is 1 minute or less THEN timer SHALL display in red
4. WHEN timer reaches 00:00 THEN timer SHALL flash red
5. WHEN timer color changes THEN change SHALL apply to all connected viewer displays

---

### Epic 5: Real-Time Synchronization

#### User Story 5.1: WebSocket Connection
**As a** device  
**I want to** establish WebSocket connection to room  
**So that** I can receive real-time updates

**Acceptance Criteria:**
1. WHEN device opens room link THEN system SHALL establish WebSocket connection
2. WHEN connection succeeds THEN system SHALL join room channel
3. WHEN connection fails THEN system SHALL display "Connection failed" error and retry
4. WHEN connection is lost THEN system SHALL attempt reconnection every 3 seconds
5. WHEN reconnection succeeds THEN system SHALL sync current room state

#### User Story 5.2: Timer State Sync
**As a** connected device  
**I want to** receive timer updates in real-time  
**So that** all displays show synchronized time

**Acceptance Criteria:**
1. WHEN timer state changes THEN system SHALL broadcast update to all room connections within 200ms
2. WHEN device receives timer update THEN system SHALL update display within 50ms
3. WHEN timer is running THEN system SHALL broadcast time updates every 100ms
4. WHEN network latency exceeds 500ms THEN system SHALL display "Connection slow" warning
5. WHEN timer accuracy drifts beyond ±100ms THEN system SHALL resync from server

#### User Story 5.3: Segment Change Sync
**As a** connected device  
**I want to** receive segment updates in real-time  
**So that** all displays show current program item

**Acceptance Criteria:**
1. WHEN active segment changes THEN system SHALL broadcast update to all room connections within 200ms
2. WHEN device receives segment update THEN system SHALL update display content
3. WHEN segment includes lyrics THEN system SHALL load and display lyrics
4. WHEN segment has no lyrics THEN system SHALL display timer only

#### User Story 5.4: Message Broadcast
**As a** producer  
**I want to** send messages to viewer displays  
**So that** I can communicate with presenters in real-time

**Acceptance Criteria:**
1. WHEN producer sends message THEN system SHALL broadcast to all viewer displays within 200ms
2. WHEN viewer receives message THEN system SHALL display message overlay for 5 seconds
3. WHEN message is longer than 100 characters THEN system SHALL display "Message too long" error
4. WHEN producer sends empty message THEN system SHALL display "Message cannot be empty" error
5. WHEN message displays THEN system SHALL show semi-transparent overlay without blocking timer

---

### Epic 6: Display Modes

#### User Story 6.1: Viewer Display
**As a** presenter  
**I want to** view timer and lyrics on stage display  
**So that** I can stay on schedule and see content

**Acceptance Criteria:**
1. WHEN device opens viewer link THEN system SHALL display fullscreen timer
2. WHEN segment has lyrics THEN system SHALL display lyrics below timer
3. WHEN timer updates THEN display SHALL update within 50ms
4. WHEN message is received THEN system SHALL show message overlay
5. WHEN display is in fullscreen THEN system SHALL hide browser UI

#### User Story 6.2: Control Panel Display
**As a** producer  
**I want to** access full control interface  
**So that** I can manage the entire event

**Acceptance Criteria:**
1. WHEN device opens control link THEN system SHALL display control panel with timer controls, segment list, and message input
2. WHEN producer clicks start/pause/reset THEN system SHALL execute timer command
3. WHEN producer clicks next segment THEN system SHALL advance to next item
4. WHEN producer sends message THEN system SHALL broadcast to viewers
5. WHEN producer edits segment THEN system SHALL save changes and sync

#### User Story 6.3: Lyrics Display
**As a** presenter  
**I want to** view lyrics in large text  
**So that** I can read content easily from a distance

**Acceptance Criteria:**
1. WHEN device opens lyrics link THEN system SHALL display lyrics in large centered text
2. WHEN segment changes THEN system SHALL update lyrics content
3. WHEN segment has no lyrics THEN system SHALL display "No lyrics for this segment"
4. WHEN lyrics are long THEN system SHALL enable vertical scrolling
5. WHEN display is in fullscreen THEN system SHALL hide browser UI

#### User Story 6.4: Agenda Display
**As a** backstage operator  
**I want to** view full run-of-show schedule  
**So that** I can track program progress

**Acceptance Criteria:**
1. WHEN device opens agenda link THEN system SHALL display list of all segments with titles, durations, and status
2. WHEN segment is active THEN system SHALL highlight current segment
3. WHEN segment is completed THEN system SHALL mark with checkmark
4. WHEN segment order changes THEN system SHALL update agenda display
5. WHEN new segment is added THEN system SHALL update agenda display

#### User Story 6.5: OBS Overlay Display
**As a** livestream operator  
**I want to** embed timer and lyrics in OBS  
**So that** viewers can see event information on stream

**Acceptance Criteria:**
1. WHEN device opens overlay link THEN system SHALL display timer with transparent background
2. WHEN segment has lyrics THEN system SHALL display lyrics below timer
3. WHEN timer updates THEN overlay SHALL update within 50ms
4. WHEN overlay is added to OBS browser source THEN system SHALL render without browser UI
5. WHEN overlay displays THEN system SHALL use high-contrast colors for readability

---

### Epic 7: Offline Mode

#### User Story 7.1: Local Server Launch
**As a** producer  
**I want to** run StagePresenter offline  
**So that** I can use it in venues without internet

**Acceptance Criteria:**
1. WHEN user launches desktop app THEN system SHALL start local backend server on localhost:3000
2. WHEN local server starts THEN system SHALL initialize SQLite database
3. WHEN local server is ready THEN system SHALL open web interface in default browser
4. WHEN local server fails to start THEN system SHALL display error message with troubleshooting steps

#### User Story 7.2: LAN Device Connection
**As a** device on local network  
**I want to** connect to local server  
**So that** I can participate in offline event

**Acceptance Criteria:**
1. WHEN device is on same LAN THEN system SHALL allow connection to server IP address
2. WHEN device connects THEN system SHALL establish WebSocket connection
3. WHEN device opens room link THEN system SHALL display appropriate view
4. WHEN local server IP changes THEN system SHALL display new connection URL

#### User Story 7.3: Offline Data Persistence
**As a** producer  
**I want to** save event data locally  
**So that** I can resume events after closing the app

**Acceptance Criteria:**
1. WHEN user creates room in offline mode THEN system SHALL save to SQLite database
2. WHEN user closes desktop app THEN system SHALL persist all room data
3. WHEN user reopens desktop app THEN system SHALL restore all rooms and segments
4. WHEN database is corrupted THEN system SHALL display error and offer backup restore

#### User Story 7.4: Optional Cloud Sync
**As a** producer  
**I want to** sync offline data to cloud when internet is available  
**So that** I can access events from multiple devices

**Acceptance Criteria:**
1. WHEN internet connection is detected THEN system SHALL offer cloud sync option
2. WHEN user enables cloud sync THEN system SHALL upload local rooms to cloud database
3. WHEN sync completes THEN system SHALL display "Sync successful" message
4. WHEN sync fails THEN system SHALL display error and retry option
5. WHEN user disables cloud sync THEN system SHALL operate in offline-only mode

---

## Non-Functional Requirements

### Performance Requirements
1. WHEN timer state changes THEN system SHALL propagate update to all connected devices within 200ms
2. WHEN timer is running THEN system SHALL maintain accuracy within ±100ms
3. WHEN room has 50 concurrent viewers THEN system SHALL maintain performance requirements
4. WHEN user interacts with UI THEN system SHALL respond within 100ms

### Compatibility Requirements
1. WHEN user accesses web interface THEN system SHALL function correctly on Chrome, Safari, and Firefox
2. WHEN user accesses on mobile device THEN system SHALL display responsive mobile-optimized UI
3. WHEN user accesses on tablet THEN system SHALL display touch-optimized controls
4. WHEN user accesses on desktop THEN system SHALL display full-featured interface

### Security Requirements
1. WHEN user creates account THEN system SHALL hash password using bcrypt with salt
2. WHEN user logs in THEN system SHALL issue JWT token with 7-day expiration
3. WHEN user accesses protected route THEN system SHALL validate JWT token
4. WHEN user is not room owner THEN system SHALL deny edit and delete operations

### Reliability Requirements
1. WHEN WebSocket connection is lost THEN system SHALL attempt reconnection every 3 seconds
2. WHEN reconnection succeeds THEN system SHALL sync current room state
3. WHEN database operation fails THEN system SHALL log error and display user-friendly message
4. WHEN server restarts THEN system SHALL restore all active room states

---

## Edge Cases and Constraints

### Timer Edge Cases
1. WHEN timer is count-up AND reaches 99:59:59 THEN system SHALL stop incrementing
2. WHEN user adjusts time to negative value THEN system SHALL set to 00:00
3. WHEN segment duration is 0 THEN system SHALL use count-up timer
4. WHEN timer is running AND user deletes segment THEN system SHALL stop timer

### Segment Edge Cases
1. WHEN user deletes all segments THEN system SHALL allow empty run-of-show
2. WHEN user reorders segment to same position THEN system SHALL ignore operation
3. WHEN user creates segment with duration > 24 hours THEN system SHALL display warning

### Connection Edge Cases
1. WHEN 51st viewer connects THEN system SHALL display "Room at capacity" warning but allow connection
2. WHEN WebSocket connection fails after 10 retries THEN system SHALL display "Cannot connect" error
3. WHEN user opens multiple tabs for same room THEN each tab SHALL maintain independent connection

### Offline Mode Edge Cases
1. WHEN local server port 3000 is in use THEN system SHALL try ports 3001-3010
2. WHEN SQLite database is locked THEN system SHALL retry operation 3 times
3. WHEN user has both cloud and offline rooms THEN system SHALL keep them separate until sync

---

## Requirements Validation Checklist

- [x] All user roles identified (Producer, Viewer, Operator)
- [x] Normal, edge, and error cases covered
- [x] Requirements are testable and measurable
- [x] No conflicting requirements identified
- [x] EARS format used consistently
- [x] Performance requirements specified (<200ms latency, ±100ms accuracy)
- [x] Security requirements defined (JWT, bcrypt, authorization)
- [x] Compatibility requirements stated (browsers, mobile, desktop)
- [x] Offline mode requirements complete
- [x] Real-time sync requirements detailed

---

## Requirements Summary

**Total Epics:** 7
**Total User Stories:** 31
**Total Acceptance Criteria:** 150+

**Coverage:**
- ✅ User Authentication & Authorization
- ✅ Room Management
- ✅ Segment Management
- ✅ Timer Engine
- ✅ Real-Time Synchronization
- ✅ Display Modes (5 types)
- ✅ Offline Mode
- ✅ Non-Functional Requirements
- ✅ Edge Cases

**Next Phase:** Design Documentation