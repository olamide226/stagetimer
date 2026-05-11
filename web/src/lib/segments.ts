/**
 * Segments API Module
 * Handles all segment-related API calls
 */

import { apiClient } from './api-client';
import type {
  Segment,
  CreateSegmentRequest,
  UpdateSegmentRequest,
  ReorderSegmentsRequest,
} from '@/types';

export interface SegmentListResponse {
  segments: Segment[];
  total: number;
}

/**
 * List all segments in a room
 */
export async function listSegments(roomId: string): Promise<SegmentListResponse> {
  return apiClient.get<SegmentListResponse>(`/api/rooms/${roomId}/segments`);
}

/**
 * Create a new segment in a room
 */
export async function createSegment(
  roomId: string,
  data: CreateSegmentRequest
): Promise<Segment> {
  return apiClient.post<Segment>(`/api/rooms/${roomId}/segments`, data);
}

/**
 * Update a segment
 */
export async function updateSegment(
  segmentId: string,
  data: UpdateSegmentRequest
): Promise<Segment> {
  return apiClient.put<Segment>(`/api/segments/${segmentId}`, data);
}

/**
 * Delete a segment
 */
export async function deleteSegment(segmentId: string): Promise<void> {
  return apiClient.delete<void>(`/api/segments/${segmentId}`);
}

/**
 * Reorder segments in a room
 */
export async function reorderSegments(
  roomId: string,
  data: ReorderSegmentsRequest
): Promise<SegmentListResponse> {
  return apiClient.post<SegmentListResponse>(
    `/api/rooms/${roomId}/segments/reorder`,
    data
  );
}
