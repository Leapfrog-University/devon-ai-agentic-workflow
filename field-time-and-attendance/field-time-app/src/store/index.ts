import { create } from 'zustand';
import { createSelectors } from '@/lib/utils';

type AppState = {
  isOnline: boolean;
  setIsOnline: (online: boolean) => void;
};

const _useAppStore = create<AppState>(set => ({
  isOnline: true,
  setIsOnline: online => set({ isOnline: online }),
}));

export const useAppStore = createSelectors(_useAppStore);
