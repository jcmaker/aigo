import type { useIncomingShare as UseIncomingShare } from 'expo-sharing';

// 웹(모바일 브라우저)은 다른 앱의 공유 대상이 될 수 없다. 늘 "받은 것 없음"으로 본다 (ADR 0053).
export const getSharedPayloads = () => [];

export const useIncomingShare = (): ReturnType<typeof UseIncomingShare> => ({
  sharedPayloads: [],
  resolvedSharedPayloads: [],
  isResolving: false,
  error: null,
  clearSharedPayloads: () => {},
  refreshSharePayloads: async () => {},
});
