import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  agentRules: false,
  // /app은 앱(Expo) 웹 빌드다(public/app, ADR 0054). 파일이 없는 주소(/app/home 등)는 앱의 index.html이 받아 앱 라우터가 그린다.
  async rewrites() {
    return {
      beforeFiles: [],
      afterFiles: [],
      fallback: [
        { source: "/app", destination: "/app/index.html" },
        { source: "/app/:path*", destination: "/app/index.html" },
      ],
    };
  },
};

export default nextConfig;
