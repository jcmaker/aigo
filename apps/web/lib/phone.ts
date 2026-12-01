/**
 * 휴대폰 브라우저인지 User-Agent로 본다. 휴대폰으로 첫 화면(/)에 오면 앱과 같은 화면(/app)으로 보낸다 (ADR 0054).
 * 태블릿(iPad 등)은 데스크톱 웹을 그대로 쓴다.
 */
export function isPhone(userAgent: string | null): boolean {
  if (!userAgent) return false;
  return /iPhone|iPod|Android.+Mobile|Mobile.+Android|Windows Phone/i.test(userAgent);
}
