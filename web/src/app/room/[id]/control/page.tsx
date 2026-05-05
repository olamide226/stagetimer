"use client";

import { ProtectedRoute } from '@/components/ProtectedRoute';
import { RoomLinks } from '@/components/RoomLinks';
import { useAuth } from '@/contexts/AuthContext';
import { useRouter, useParams } from 'next/navigation';
import { useState, useEffect } from 'react';
import { getRoom, type Room } from '@/lib/rooms';

export default function ControlPanelPage() {
  const { user } = useAuth();
  const router = useRouter();
  const params = useParams();
  const roomId = params.id as string;

  const [room, setRoom] = useState<Room | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadRoom = async () => {
      try {
        setIsLoading(true);
        setError(null);
        const data = await getRoom(roomId);
        setRoom(data);
      } catch (err) {
        setError('Failed to load room');
        console.error('Error loading room:', err);
      } finally {
        setIsLoading(false);
      }
    };

    if (roomId) {
      loadRoom();
    }
  }, [roomId]);

  if (isLoading) {
    return (
      <ProtectedRoute>
        <div className="min-h-screen bg-gray-50 flex items-center justify-center">
          <div className="text-center">
            <div className="inline-block h-8 w-8 animate-spin rounded-full border-4 border-solid border-blue-600 border-r-transparent"></div>
            <p className="mt-4 text-sm text-gray-600">Loading room...</p>
          </div>
        </div>
      </ProtectedRoute>
    );
  }

  if (error || !room) {
    return (
      <ProtectedRoute>
        <div className="min-h-screen bg-gray-50 flex items-center justify-center">
          <div className="text-center">
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Room Not Found</h2>
            <p className="text-gray-600 mb-6">{error || 'The room you are looking for does not exist.'}</p>
            <button
              onClick={() => router.push('/dashboard')}
              className="rounded-md bg-blue-600 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-500"
            >
              Back to Dashboard
            </button>
          </div>
        </div>
      </ProtectedRoute>
    );
  }

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gray-50">
        {/* Header */}
        <header className="bg-white shadow">
          <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
            <div className="flex items-center justify-between">
              <div>
                <button
                  onClick={() => router.push('/dashboard')}
                  className="mb-2 text-sm text-blue-600 hover:text-blue-500 flex items-center gap-1"
                >
                  <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" strokeWidth="1.5" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" d="M10.5 19.5L3 12m0 0l7.5-7.5M3 12h18" />
                  </svg>
                  Back to Dashboard
                </button>
                <h1 className="text-3xl font-bold tracking-tight text-gray-900">
                  {room.name}
                </h1>
                <p className="mt-1 text-sm text-gray-600">Control Panel</p>
              </div>
              <div className="flex items-center gap-4">
                <span className="text-sm text-gray-600">
                  {user?.email}
                </span>
              </div>
            </div>
          </div>
        </header>

        {/* Main Content */}
        <main className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
          <div className="grid gap-6 lg:grid-cols-3">
            {/* Left Column - Timer and Controls */}
            <div className="lg:col-span-2 space-y-6">
              {/* Timer Display Placeholder */}
              <div className="rounded-lg bg-white p-6 shadow">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">
                  Timer Display
                </h2>
                <div className="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center">
                  <p className="text-gray-500">Timer controls coming in Epic 5</p>
                </div>
              </div>

              {/* Segment List Placeholder */}
              <div className="rounded-lg bg-white p-6 shadow">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">
                  Run of Show
                </h2>
                <div className="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center">
                  <p className="text-gray-500">Segment management coming in Epic 4</p>
                </div>
              </div>

              {/* Message Input Placeholder */}
              <div className="rounded-lg bg-white p-6 shadow">
                <h2 className="text-lg font-semibold text-gray-900 mb-4">
                  Broadcast Message
                </h2>
                <div className="border-2 border-dashed border-gray-300 rounded-lg p-12 text-center">
                  <p className="text-gray-500">Message broadcasting coming in Epic 7</p>
                </div>
              </div>
            </div>

            {/* Right Column - Room Links */}
            <div className="lg:col-span-1">
              <div className="rounded-lg bg-white p-6 shadow">
                <RoomLinks roomId={roomId} />
              </div>
            </div>
          </div>
        </main>
      </div>
    </ProtectedRoute>
  );
}
