import { expect, test } from "vitest";
import { isPhone } from "./phone";

test("휴대폰만 앱 화면으로 보낸다", () => {
  expect(isPhone("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148")).toBe(true);
  expect(isPhone("Mozilla/5.0 (Linux; Android 15; SM-S928N) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36")).toBe(true);
  // 안드로이드 태블릿은 Mobile이 없다
  expect(isPhone("Mozilla/5.0 (Linux; Android 14; SM-X710) AppleWebKit/537.36 Chrome/131.0 Safari/537.36")).toBe(false);
  expect(isPhone("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/18.0 Safari/605.1.15")).toBe(false);
  expect(isPhone(null)).toBe(false);
});
