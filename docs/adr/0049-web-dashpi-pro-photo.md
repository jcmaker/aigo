# 0049. 웹의 DashPi 프로 상품 사진을 지금 단말기(v2) 사진으로 바꿀 준비를 한다

- 상태: 제안
- 날짜: 2026-11-29
- 변경 작업자: 최혜지 (marong9087), Claude(AI)
- 관련 PR: (올린 뒤 적음)

## 작업 내용
- `apps/web/public/products/dashpi-pro.webp`(1000 × 1000 px, 흰 바탕)를 추가했다. 판넬에 쓰는 v2 단말기 사진(`panel/assets/dashpi-hero.png`, 아크릴 케이스 · 손잡이 · 5인치 화면)을 정사각형으로 맞추고, 사진 바탕의 회색빛을 흰색으로 정리했다.
- 기존 `apps/web/public/products/dashpi.webp`(v1 큐브형)는 그대로 둔다. DashPi 스탠다드는 계속 이 사진을 쓴다.

## 변경 사유
웹 상품 목록의 프로 제품 사진이 지금은 쓰지 않는 v1 큐브형 단말기라, 실제로 만든 v2 단말기 사진으로 바꾸기로 했다(최혜지 요청). 스탠다드는 이번에 바꾸지 않는다(최혜지 결정).

## 영향
- 웹 화면은 아직 바뀌지 않는다. 상품 사진 주소는 `apps/api/data/products.json`의 `image_url`에서 오는데, `apps/api/`는 이 작업에서 고치지 않는 폴더다.
- 관리자(조준형) 요청 필요: `apps/api/data/products.json`에서 `dashpi-pro`의 `image_url`을 `/products/dashpi.webp` → `/products/dashpi-pro.webp`로 바꾸고, 이미 데이터베이스에 들어간 상품 정보도 같은 값으로 고쳐야 한다.
- 확인 필요: 프로 설명에는 "후방 카메라 포함"이라고 적혀 있지만 새 사진에는 후방 카메라가 보이지 않는다.
