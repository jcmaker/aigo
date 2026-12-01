# 빌드 위치는 레포 루트다(Railway: Root Directory "/", RAILWAY_DOCKERFILE_PATH=apps/web/Dockerfile).
# 앱(apps/app)을 Expo 웹으로 빌드해 웹의 /app에 넣는다. 휴대폰으로 들어오면 /app에서 앱과 같은 화면을 쓴다 (ADR 0054).

# 1) 앱 웹 빌드
FROM node:22-slim AS app
RUN npm install -g pnpm@10.33.0
WORKDIR /app
COPY apps/app/package.json apps/app/pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile
COPY apps/app/ ./
# 웹과 같은 API·Clerk 값을 앱 빌드에 넘긴다(EXPO_PUBLIC_* 는 빌드 때 번들에 들어간다).
ARG NEXT_PUBLIC_API_URL
ARG NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY
RUN EXPO_PUBLIC_API_URL=$NEXT_PUBLIC_API_URL EXPO_PUBLIC_CLERK_PUBLISHABLE_KEY=$NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY \
    npx expo export -p web --output-dir /out

# 2) 웹
FROM node:22-slim
RUN npm install -g pnpm@10.33.0
WORKDIR /app
COPY apps/web/package.json apps/web/pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile
COPY apps/web/ ./
COPY --from=app /out ./public/app
# NEXT_PUBLIC_* 값은 빌드 때 번들에 들어간다. Railway는 ARG로 선언한 서비스 변수만 빌드에 넘긴다.
ARG NEXT_PUBLIC_API_URL
ARG NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY
ARG NEXT_PUBLIC_TOSS_CLIENT_KEY
RUN pnpm build
CMD ["pnpm", "start"]
