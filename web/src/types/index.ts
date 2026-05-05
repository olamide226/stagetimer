/**
 * Type definitions for StagePresenter
 */

// ============================================================================
// WebSocket Message Types
// ============================================================================

export enum WebSocketMessageType {
  TIMER_UPDATE = 'timer_update',
  SEGMENT_CHANGE = 'segment_change',
  MESSAGE_ALERT = 'message_alert',
  ROOM_UPDATE = 'room_update',
  SYNC_STATE = 'sync_state',
  ERROR = 'error',
}

export interface TimerUpdateMessage {
  type: WebSocketMessageType.TIMER_UPDATE;
  data: {
    roomId: string;
    segmentId: string | null;
    state: TimerState;
    remainingSeconds: number;
    startedAt: string | null;
  };
}

export interface SegmentChangeMessage {
  type: WebSocketMessageType.SEGMENT_CHANGE;
  data: {
    roomId: string;
    segment: Segment;
  };
}

export interface MessageAlertMessage {
  type: WebSocketMessageType.MESSAGE_ALERT;
  data: {
    roomId: string;
    text: string;
    createdAt: string;
  };
}

export interface RoomUpdateMessage {
  type: WebSocketMessageType.ROOM_UPDATE;
  data: {
    room: Room;
  };
}

export interface SyncStateMessage {
  type: WebSocketMessageType.SYNC_STATE;
  data: {
    room: Room;
    timer: TimerState | null;
    segments: Segment[];
  };
}

export interface ErrorMessage {
  type: WebSocketMessageType.ERROR;
  data: {
    message: string;
    code?: string;
  };
}

export type WebSocketMessage =
  | TimerUpdateMessage
  | SegmentChangeMessage
  | MessageAlertMessage
  | RoomUpdateMessage
  | SyncStateMessage
  | ErrorMessage;

// ============================================================================
// Domain Models
// ============================================================================

export interface User {
  id: string;
  email: string;
  createdAt: string;
  updatedAt: string;
}

export interface Room {
  id: string;
  ownerId: string;
  name: string;
  createdAt: string;
  updatedAt: string;
}

export interface Segment {
  id: string;
  roomId: string;
  title: string;
  durationSeconds: number | null;
  lyrics: string | null;
  notes: string | null;
  position: number;
  createdAt: string;
  updatedAt: string;
}

export enum TimerState {
  STOPPED = 'STOPPED',
  RUNNING = 'RUNNING',
  PAUSED = 'PAUSED',
  COMPLETED = 'COMPLETED',
}

export interface Timer {
  id: string;
  roomId: string;
  segmentId: string | null;
  state: TimerState;
  remainingSeconds: number;
  startedAt: string | null;
  updatedAt: string;
}

export interface Message {
  id: string;
  roomId: string;
  text: string;
  createdAt: string;
}

// ============================================================================
// API Request/Response Types
// ============================================================================

export interface RegisterRequest {
  email: string;
  password: string;
}

export interface RegisterResponse {
  user: User;
  token: string;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  user: User;
  token: string;
}

export interface CreateRoomRequest {
  name: string;
}

export interface CreateRoomResponse {
  room: Room;
}

export interface UpdateRoomRequest {
  name: string;
}

export interface UpdateRoomResponse {
  room: Room;
}

export interface CreateSegmentRequest {
  title: string;
  durationSeconds?: number | null;
  lyrics?: string | null;
  notes?: string | null;
}

export interface CreateSegmentResponse {
  segment: Segment;
}

export interface UpdateSegmentRequest {
  title?: string;
  durationSeconds?: number | null;
  lyrics?: string | null;
  notes?: string | null;
}

export interface UpdateSegmentResponse {
  segment: Segment;
}

export interface ReorderSegmentsRequest {
  segmentIds: string[];
}

export interface ReorderSegmentsResponse {
  segments: Segment[];
}

export interface SendMessageRequest {
  text: string;
}

export interface SendMessageResponse {
  message: Message;
}

export interface AdjustTimerRequest {
  seconds: number;
}

export interface TimerResponse {
  timer: Timer;
}

// ============================================================================
// UI State Types
// ============================================================================

export interface ConnectionStatus {
  isConnected: boolean;
  isReconnecting: boolean;
  lastConnectedAt: string | null;
}

export interface TimerDisplay {
  timeRemaining: number;
  state: TimerState;
  type: 'countdown' | 'countup' | 'clock';
  size: 'small' | 'medium' | 'large';
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}
