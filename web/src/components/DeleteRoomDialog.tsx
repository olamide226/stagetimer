"use client";

import React, { useState } from 'react';
import { deleteRoom, RoomError, type Room } from '@/lib/rooms';
import { useAuth } from '@/contexts/AuthContext';
import { useRouter } from 'next/navigation';

interface DeleteRoomDialogProps {
  isOpen: boolean;
  room: Room | null;
  onClose: () => void;
  onSuccess?: () => void;
}

export function DeleteRoomDialog({
  isOpen,
  room,
  onClose,
  onSuccess,
}: DeleteRoomDialogProps) {
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const { user } = useAuth();
  const router = useRouter();

  const isOwner = user?.id === room?.owner_id;

  const handleDelete = async () => {
    setError(null);

    if (!room) return;

    if (!isOwner) {
      setError('You do not have permission to delete this room');
      return;
    }

    try {
      setIsLoading(true);
      await deleteRoom(room.id);
      
      // Reset error
      setError(null);
      
      // Call success callback if provided
      if (onSuccess) {
        onSuccess();
      }
      
      // Close dialog
      onClose();
      
      // Redirect to dashboard
      router.push('/dashboard');
    } catch (err) {
      const errorMessage =
        err instanceof RoomError ? err.message : 'Failed to delete room';
      setError(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const handleClose = () => {
    if (!isLoading) {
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

        {/* Dialog */}
        <div className="relative w-full max-w-md transform overflow-hidden rounded-lg bg-white px-4 pb-4 pt-5 text-left shadow-xl transition-all sm:p-6">
          <div>
            <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-red-100">
              <svg
                className="h-6 w-6 text-red-600"
                fill="none"
                viewBox="0 0 24 24"
                strokeWidth="1.5"
                stroke="currentColor"
                aria-hidden="true"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z"
                />
              </svg>
            </div>
            <div className="mt-3 text-center sm:mt-5">
              <h3 className="text-lg font-semibold leading-6 text-gray-900">
                Delete Room
              </h3>
              <div className="mt-2">
                <p className="text-sm text-gray-500">
                  Are you sure you want to delete{' '}
                  <span className="font-semibold text-gray-900">
                    {room.name}
                  </span>
                  ? This action cannot be undone. All segments and timer data associated with this room will be permanently deleted.
                </p>
              </div>
            </div>
          </div>

          {!isOwner && (
            <div className="mt-4 rounded-md bg-yellow-50 p-3">
              <p className="text-sm text-yellow-800">
                You do not have permission to delete this room. Only the owner can delete rooms.
              </p>
            </div>
          )}

          {error && (
            <div className="mt-4 rounded-md bg-red-50 p-3">
              <p className="text-sm text-red-800">{error}</p>
            </div>
          )}

          <div className="mt-5 sm:mt-6 sm:flex sm:flex-row-reverse gap-3">
            <button
              type="button"
              onClick={handleDelete}
              disabled={isLoading || !isOwner}
              className="inline-flex w-full justify-center rounded-md bg-red-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-red-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-red-600 disabled:opacity-50 disabled:cursor-not-allowed sm:w-auto"
            >
              {isLoading ? 'Deleting...' : 'Delete Room'}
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
        </div>
      </div>
    </div>
  );
}
