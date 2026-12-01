# 0054. 휴대폰으로 웹 첫 화면에 오면 /app(앱 웹 빌드)으로 보낸다

- 상태: 제안
- 날짜: 2026-12-02
- 변경 작업자: 조준형 (jcmaker), Claude(AI)
- 관련 PR: (이 PR)

## 작업 내용
- 웹 Docker 빌드가 앱(`apps/app`)을 `expo export -p web`으로 빌드해 웹의 `public/app`에 넣는다(`apps/web/Dockerfile`). 앱 빌드에는 웹과 같은 `NEXT_PUBLIC_API_URL`, `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`를 넘긴다.
- 그래서 빌드 위치가 레포 루트가 된다. Railway web 서비스는 Root Directory를 `/`로, `RAILWAY_DOCKERFILE_PATH=apps/web/Dockerfile`로 바꾼다. 레포 루트 `.dockerignore`는 `apps/web`, `apps/app`만 넘긴다.
- 앱은 `/app` 아래에서 돈다(`app.json`의 `experiments.baseUrl`). `next.config.ts`는 파일이 없는 `/app/...` 주소를 앱의 `index.html`로 넘긴다.
- `proxy.ts`: 휴대폰(User-Agent, `lib/phone.ts`)이 첫 화면 `/`에 오면 `/app`으로 보낸다. 상품·결제 같은 다른 웹 주소는 그대로 둔다. `/app` 아래는 Clerk 미들웨어를 거치지 않는다.
- 웹 소셜 로그인 팝업은 `/app/callback`으로 돌아오게 한다(`SocialButtons.tsx`).

## 변경 사유
판넬 QR 주소(aigo.up.railway.app)는 이미 인쇄됐다. 같은 주소로 들어와도 휴대폰이면 앱과 같은 경험을 줘야 한다(요청: 조준형). 서브도메인은 Railway 기본 주소에 붙일 수 없고, 별도 주소는 Clerk·API·버킷 허용 목록을 늘리고 로그인이 웹과 따로 놀아서, 같은 주소의 `/app`을 골랐다(조준형 결정).

## 영향
- 같은 주소라 Clerk 허용 주소, API CORS, 버킷 CORS를 바꾸지 않아도 된다. 웹에서 로그인한 상태가 `/app`에서도 이어진다(로컬에서 확인).
- 웹 배포 빌드 시간이 앱 웹 빌드만큼 늘어난다.
- Railway 설정 변경은 이 PR이 main에 들어가는 때에 맞춰야 한다. 먼저 바꾸면 옛 Dockerfile이 루트에서 빌드되어 실패하고, 늦게 바꾸면 새 Dockerfile이 `apps/web`에서 빌드되어 실패한다(실패해도 이전 배포는 그대로 돈다).
- 확인한 것: 로컬에서 같은 단계(앱 export → `public/app` → `next build`/`start`)로 데스크톱 `/`는 웹 그대로, 휴대폰 `/`는 `/app`으로 이동, `/app/home`·`/app/analyses/12` 새로고침 OK, 휴대폰 폭에서 앱 홈이 로그인 상태로 뜸.
- 운영 주소에서 업로드·레포트·소셜 로그인은 배포 뒤 확인한다.
