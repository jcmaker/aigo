# 0003. 판넬을 A1 세로 홍보 판넬로 바꾸고, 완제품 Dashpi와 AIGO 앱을 크게 보여 주기

- 상태: 채택
- 날짜: 2026-11-29
- 변경 작업자: 최혜지 (marong9087), Claude Code 사용
- 관련 PR: #116

## 레퍼런스
- TPV Mirror Cam (https://www.behance.net/gallery/58113979/TPV-Mirror-Cam): 블랙박스 기기와 화면 UI를 함께 소개하는 구성, 대비가 강한 단순한 색을 참고함.
- Proof Z-4K 블랙박스 빌보드 (https://10turtle.ae/work/billboard-design-proof-z4k-dashcam-billboard-design): 제품 하나를 크게, 문구는 짧게 해서 멀리서도 보이게 하는 방식을 가져옴.
- 70mai Dash Cam, Red Dot (https://www.red-dot.org/project/70mai-dash-cam-39459): 흰 바탕에 제품을 크게 두고 크기 · 핵심만 짧게 적는 방식을 가져옴.
- BRIVI (https://www.behance.net/gallery/240174835/BRIVI-), Philips NutriU (https://infinum.com/news/philips-nutriu-if-design-award/): 기기와 앱을 한 판넬에서 함께 보여 주고, 앱 화면을 휴대폰 화면 여러 장으로 크게 나열하는 방식을 가져옴.
- 이전 판넬 v7(A2)과 adr/0002: 로고, 단말기 사진, 앱 화면 4장, AI 6단계, QR, 색(앱 남색 + 민트)을 그대로 씀.

## 넣기로 한 내용
- `panel/a1/` 추가: `panel.html`(A1 세로 594 × 841 mm, 2245 × 3179 px), `panel-a1.png`(렌더), `panel-a1-figma.svg`(Figma 편집용, 글자 그대로), `dashpi-a1.png`(단말기 사진 바탕을 흰색으로 정리), `aigo-logo-navy.png`, `qr-web.svg`.
- 위에서 아래로: AIGO 로고 · "AI 기반 지능형 교통사고 분석 플랫폼" · 핵심 문장 "사고 영상을 올리면 / AI가 과실 범위와 근거를 / 알려줍니다"(오른쪽에 Dashpi 단말기 사진, "Dashpi AIGO 전용 블랙박스 단말기 145 × 95 × 33 mm") → "Dashpi가 기록하고, AIGO가 이해합니다" → "사고 직후, 앱 하나로" 앱 화면 4장(홈 · 영상 선택, AI 분석 중, 리포트 · 과실 범위, 사고 현장 모드)과 AI 6단계 → "지금 바로 체험해 보세요" QR, AIGO팀, 앵커 사업단 로고, 면책 문구.
- 뺀 것: 01 배경 및 목적, 02 작동 원리, 사업화, 성과(특허 · 수상), 제작 과정, 단말기 부품 표시, QR 옆 웹 주소 글자.
- `panel/README.md`의 현재 버전과 크기를 A1로, `panel/VERSIONS.md`에 A1 줄을 추가. A2 v7은 비교용으로 남김.

## 근거와 이유
작업자(최혜지)와 팀원이 말한 내용 그대로 적습니다.

- 크기와 목적: "흥보 a1사이즈 판넬이 필요한거야. 자랑해야한데" → A2 대회 판넬을 "A1로 교체", 세로(594 × 841 mm).
- 보여 줄 것: 가장 자랑할 것으로 "AIGO 앱 화면, 완제품 Dashpi 단말기"를 고름. 글 양은 "짧고 크게".
- 뺀 섹션: "성과랑 제작과정 필요없대"(팀 의견), "제작과정이 흥보에 도움?은 안되는것 같아서". 심사위원이 "미리 오셔서 검사 후 (책자 있었는데 없음) 완제품 자랑"이라 완제품과 앱이 먼저 보여야 함.
- 레이아웃: 휴대폰을 단말기 사진 앞에 겹친 안과 비교한 뒤, 팀이 겹치지 않은 안을 "이 시안이 깔끔해서 좋데"라고 고름.
- QR: "QR 옆에 railway url 제거해줘" → 주소 글자를 빼고 QR만 둠(QR은 그대로 aigo.up.railway.app로 열림).
