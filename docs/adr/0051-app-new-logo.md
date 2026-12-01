# 0051. 앱 아이콘·시작 모션·밝은 화면 로고를 새 로고(남색 + 흰 AIGO + 빨간 점)로 바꾼다

- 상태: 채택
- 날짜: 2026-12-01
- 변경 작업자: 조준형 (jcmaker), Claude(AI)
- 관련 PR: #117

## 작업 내용
- 원본: `apps/app/assets/brand/source/logo.png`(새 로고 1024px) 하나. 예전 원본 3개와 생성물(`icon-dark`, `layer-*`, `wordtext-light`, `wordmark-dark`)은 지운다.
- `apps/app/scripts/brand.py`를 새로 써서 원본에서 아래를 만든다.
  - `app-icon.png`: 가운데 navy(#25437C) → 가장자리 navyNight(#0E1C40) 원형 그라데이션 위에 심볼(O 고리 + 빨간 점)만 지름 60%
  - `adaptive-background/foreground/monochrome.png`: 안드로이드 적응형. 심볼은 보이는 원(가운데 66%) 안에 지름 40%
  - `splash-a/i/g/o.png`: 시작 모션용 흰 글자 레이어(같은 캔버스)
  - `logo-navy.png`: 밝은 바탕용 navyDeep 글자 + 빨간 점
- 시작 모션(`Splash`)을 "포착"으로 바꾼다: A·I·G·O가 0.09초 간격으로 떠오르고, O 안에 빨간 점이 찍힌 뒤 고리가 O 안쪽까지 한 번 퍼진다. 전체 1.4초 + 멈춤 0.8초(2.2초)는 그대로다.
- 시작 화면 바탕은 navyNight 위에 원형 그라데이션이 0.4초 동안 밝아진다. 로딩 막대는 흰색으로 바꾼다. 네이티브 스플래시 바탕은 #0E1C40.
- `Wordmark`(로그인·회원가입·홈)는 `logo-navy.png`를 쓴다.
- `theme.ts`에 navy, navyDeep, navyNight, signal 토큰을 더한다.

## 변경 사유
로고를 새 로고로 바꿨고(조준형), 디자인 시스템 문서(`docs/design-system`, v1.0) 기준에 맞춘다. 문서는 앱 아이콘에 워드마크 대신 심볼만 두고 토큰 색을 쓰라고 한다. PR #102(글자 전체 아이콘, 다른 그라데이션 색)는 이 PR로 대체한다.

## 영향
- 아이콘과 네이티브 스플래시는 새 APK를 빌드해야 기기에 보인다.
- 화면 전체 색(민트 → 남색) 교체는 이 PR에 넣지 않았다. 새 토큰은 로고·아이콘·시작 화면에만 쓴다.
