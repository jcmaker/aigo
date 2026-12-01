# 0050. 웹의 DashPi 프로 상품 사진을 지금 단말기(v2) 사진으로 바꿀 준비를 한다

- 상태: 채택
- 날짜: 2026-11-29
- 변경 작업자: 최혜지 (marong9087), Claude(AI). 상품 정보 연결과 번호 정리: 조준형 (jcmaker)
- 관련 PR: #107

## 작업 내용
- `apps/web/public/products/dashpi-pro.webp`(1000 × 1000 px, 흰 바탕)를 추가했다. 판넬에 쓰는 v2 단말기 사진(`panel/assets/dashpi-hero.png`, 아크릴 케이스 · 손잡이 · 5인치 화면)을 정사각형으로 맞추고, 사진 바탕의 회색빛을 흰색으로 정리했다.
- 기존 `apps/web/public/products/dashpi.webp`(v1 큐브형)는 그대로 둔다. DashPi 스탠다드는 계속 이 사진을 쓴다.

## 변경 사유
웹 상품 목록의 프로 제품 사진이 지금은 쓰지 않는 v1 큐브형 단말기라, 실제로 만든 v2 단말기 사진으로 바꾸기로 했다(최혜지 요청). 스탠다드는 이번에 바꾸지 않는다(최혜지 결정).

## 영향
- 관리자(조준형)가 이어지는 PR(#120)에서 `apps/api/data/products.json`의 `dashpi-pro` `image_url`을 `/products/dashpi.webp` → `/products/dashpi-pro.webp`로 바꿨다. API는 시작할 때 `app.seed`로 slug 기준 상품 정보를 갱신하므로, 배포되면 데이터베이스 값도 같이 바뀐다.
- ADR 번호는 먼저 들어간 0049(dev 자동 맞추기)와 겹쳐 0050으로 옮겼다.
- 확인 필요: 프로 설명에는 "후방 카메라 포함"이라고 적혀 있지만 새 사진에는 후방 카메라가 보이지 않는다.
