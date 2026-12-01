import type { NotificationResponse } from 'expo-notifications';

// 웹(모바일 브라우저)에는 푸시 알림이 없다. 분석이 끝난 것은 진행 화면에서 본다 (ADR 0053).
export const useLastNotificationResponse = (): NotificationResponse | null => null;
