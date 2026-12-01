# 0056. 앱(apps/app)이나 루트 .dockerignore가 바뀌어도 web을 배포한다

- 상태: 채택
- 날짜: 2026-12-02
- 변경 작업자: 조준형 (jcmaker), Claude(AI)
- 관련 PR: (이 PR)

## 작업 내용
- `.github/workflows/deploy.yml`: web 배포 조건을 `^apps/web/`에서 `^(apps/(web|app)/|\.dockerignore$)`로 넓힌다.

## 변경 사유
web 이미지가 앱의 웹 빌드(`/app`)를 함께 담게 됐다(ADR 0054). 그런데 배포는 `apps/web/`이 바뀔 때만 web을 올려서, 앱만 고치면 휴대폰 웹(`/app`)이 옛 화면으로 남는다(요청: 조준형).

## 영향
- 앱만 바뀐 머지에도 web이 다시 빌드·배포된다(앱 웹 빌드만큼 시간이 든다). api·worker 조건은 그대로다.
- 앱(APK) 릴리즈 방식은 바뀌지 않는다.
