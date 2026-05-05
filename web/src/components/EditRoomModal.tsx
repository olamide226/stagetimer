"use client";

import React, { useState, useEffect } from 'react';
import { updateRoom, RoomError, type Room } from '@/lib/rooms';
import { useAuth } from '@/contexts/AuthContext';

interface EditRoomModalProps {
  isOpen: boolean;
  room: Room | null;
  onClose: () => void;
  onSuccess?: () => void;
}

export function EditRoomModal({
  isOpen,
  room,
  onClose,
  onSuccess,
}: EditRoomModalProps) {
  const [name, setName] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const { user } = useAuth();

  // Pre-fill form when room changes
  useEffect(() => {
    if (room) {
      setName(room.name);
    }
  }, [room]);

  const isOwner = user?.id === room?.owner_id;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (!room) return;

    // Validation
    if (!name.trim()) {
      setError('Room name is required');
      return;
    }

    if (name.length > 200) {
      setError('Room name must be 200 characters or less');
      return;
    }

    if (!isOwner) {
      setError('You do not have permission to edit this room');
      return;
    }

    try {
      setIsLoading(true);
      await updateRoom(room.id, { name: name.trim() });
      
      // Reset form
      setName('');
      setError(null);
      
      // Call success callback if provided
      if (onSuccess) {
        onSuccess();
      }
      
      // Close modal
      onClose();
    } catch (err) {
      const errorMessage =
        err instanceof RoomError ? err.message : 'Failed to update room';
      setError(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const handleClose = () => {
    if (!isLoading) {
      setName(room?.name || '');
      setError(null);
      onClose();
    }
  };

  if (!isOpen || !room) return null;

  return (
    <div className="fixed inset-0 z-50 overflow-y-auto">
      <div className="flex min-h-screen items-center justify-center p-4">
        {/* Backdrop */}
        <div
          className="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
          onClick={handleClose}
        />

        {/* Modal */}
        <div className="relative w-full max-w-md transform overflow-hidden rounded-lg bg-white px-4 pb-4 pt-5 text-left shadow-xl transition-all sm:p-6">
          <div>
            <div className="mt-3 text-center sm:mt-0 sm:text-left">
              <h3 className="text-lg font-semibold leading-6 text-gray-900">
                Edit Room
              </h3>
              <div className="mt-4">
                <form onSubmit={handleSubmit}>
                  <div>
                    <label
                      htmlFor="room-name"
                      className="block text-sm font-medium text-gray-700"
                    >
                      Room Name
                    </label>
                    <div className="mt-2">
                      <input
                        type="text"
                        id="room-name"
                        value={name}
                        onChange={(e) => setName(e.target.value)}
                        className="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-blue-600 sm:text-sm sm:leading-6 disabled:bg-gray-100 disabled:cursor-not-allowed"
                        placeholder="Sunday Service"
                        maxLength={200}
                        disabled={isLoading || !isOwner}
                        autoFocus
                      />
                    </div>
                    <p className="mt-1 text-xs text-gray-500">
                      {name.length}/200 characters
                    </p>
                  </div>

                  {!isOwner && (
                    <div className="mt-3 rounded-md bg-yellow-50 p-3">
                      <p className="text-sm text-yellow-800">
                        You do not have permission to edit this room. Only the owner can make changes.
                      </p>
                    </div>
                  )}

                  {error && (
                    <div className="mt-3 rounded-md bg-red-50 p-3">
                      <p className="text-sm text-red-800">{error}</p>
                    </div>
                  )}

                  <div className="mt-5 sm:mt-6 sm:flex sm:flex-row-reverse gap-3">
                    <button
                      type="submit"
                      disabled={isLoading || !name.trim() || !isOwner}
                      className="inline-flex w-full justify-center rounded-md bg-blue-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-blue-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-600 disabled:opacity-50 disabled:cursor-not-allowed sm:w-auto"
                    >
                      {isLoading ? 'Saving...' : 'Save Changes'}
                    </button>
                    <button
                      type="button"
                      onClick={handleClose}
                      disabled={isLoading}
                      className="mt-3 inline-flex w-full justify-center rounded-md bg-white px-3 py-2 text-sm font-semibold text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed sm:mt-0 sm:w-auto"
                    >
                      Cancel
                    </button>
                  </div>
                </form>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
