// Core types for StagePresenter

export interface User {
  id: string;
  email: string;
  createdAt: string;
}

export interface Room {
  id: string;
  ownerId: string;
  name: string;
  createdAt: string;
}

export interface Segment {
  id: string;
  roomId: string;
  title: string;
  durationSeconds: number;
  lyrics?: string;
  notes?: string;
  position: number;
}

export type TimerState = "stopped" | "running" | "paused" | "finished";

export interface Timer {
  id: string;
  roomId: string;
  segmentId?: string;
  state: TimerState;
  remainingSeconds: number;
  startedAt?: string;
}

export interface Message {
  id: string;
  roomId: string;
  message: string;
  createdAt: string;
}

export type DeviceType = "control" | "viewer" | "lyrics" | "agenda" | "overlay";

export interface DeviceConnection {
  id: string;
  roomId: string;
  deviceType: DeviceType;
  connectedAt: string;
}

// WebSocket message types
export type WSMessageType =
  | "timer_update"
  | "segment_change"
  | "message_alert"
  | "room_update";

export interface WSMessage {
  type: WSMessageType;
  payload: any;
  timestamp: string;
}
