/**
 * Room API client functions
 */

import { getToken } from './auth';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface Room {
  id: string;
  owner_id: string;
  name: string;
  created_at: string;
  updated_at: string;
}

export interface CreateRoomRequest {
  name: string;
}

export interface UpdateRoomRequest {
  name: string;
}

export class RoomError extends Error {
  constructor(
    message: string,
    public statusCode?: number,
    public details?: unknown
  ) {
    super(message);
    this.name = 'RoomError';
  }
}

/**
 * Get all rooms for the authenticated user
 */
export async function getRooms(): Promise<Room[]> {
  const token = getToken();
  if (!token) {
    throw new RoomError('Not authenticated', 401);
  }

  const response = await fetch(`${API_BASE_URL}/api/rooms`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({
      detail: 'Failed to fetch rooms',
    }));
    throw new RoomError(
      error.detail || 'Failed to fetch rooms',
      response.status,
      error
    );
  }

  const data = await response.json();
  // Backend returns { rooms: [...], total: number }
  return data.rooms || [];
}

/**
 * Get a specific room by ID
 */
export async function getRoom(roomId: string): Promise<Room> {
  const token = getToken();
  if (!token) {
    throw new RoomError('Not authenticated', 401);
  }

  const response = await fetch(`${API_BASE_URL}/api/rooms/${roomId}`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({
      detail: 'Failed to fetch room',
    }));
    throw new RoomError(
      error.detail || 'Failed to fetch room',
      response.status,
      error
    );
  }

  return response.json();
}

/**
 * Create a new room
 */
export async function createRoom(data: CreateRoomRequest): Promise<Room> {
  const token = getToken();
  if (!token) {
    throw new RoomError('Not authenticated', 401);
  }

  const response = await fetch(`${API_BASE_URL}/api/rooms`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({
      detail: 'Failed to create room',
    }));
    throw new RoomError(
      error.detail || 'Failed to create room',
      response.status,
      error
    );
  }

  return response.json();
}

/**
 * Update a room
 */
export async function updateRoom(
  roomId: string,
  data: UpdateRoomRequest
): Promise<Room> {
  const token = getToken();
  if (!token) {
    throw new RoomError('Not authenticated', 401);
  }

  const response = await fetch(`${API_BASE_URL}/api/rooms/${roomId}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({
      detail: 'Failed to update room',
    }));
    throw new RoomError(
      error.detail || 'Failed to update room',
      response.status,
      error
    );
  }

  return response.json();
}

/**
 * Delete a room
 */
export async function deleteRoom(roomId: string): Promise<void> {
  const token = getToken();
  if (!token) {
    throw new RoomError('Not authenticated', 401);
  }

  const response = await fetch(`${API_BASE_URL}/api/rooms/${roomId}`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({
      detail: 'Failed to delete room',
    }));
    throw new RoomError(
      error.detail || 'Failed to delete room',
      response.status,
      error
    );
  }
}
