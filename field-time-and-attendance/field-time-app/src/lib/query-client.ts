import { createAsyncStoragePersister } from '@tanstack/query-async-storage-persister';
import { QueryClient } from '@tanstack/react-query';
import { storage } from '@/lib/storage';

const asyncStorage = {
  getItem: async (key: string): Promise<string | null> => {
    try {
      return storage.getString(key) ?? null;
    }
    catch {
      return null;
    }
  },
  setItem: async (key: string, value: string): Promise<void> => {
    try {
      storage.set(key, value);
    }
    catch (error) {
      console.warn('Failed to persist query cache (setItem):', error);
    }
  },
  removeItem: async (key: string): Promise<void> => {
    try {
      storage.remove(key);
    }
    catch (error) {
      console.warn('Failed to persist query cache (removeItem):', error);
    }
  },
};

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      gcTime: 1000 * 60 * 60 * 24,
      staleTime: 1000 * 60 * 5,
    },
  },
});

export const asyncStoragePersister = createAsyncStoragePersister({
  storage: asyncStorage,
});
