"""원본 로고(assets/brand/source/logo.png, 남색 바탕 + 흰 AIGO + 빨간 점) -> 아이콘, 모션 레이어, 밝은 바탕 로고. 결정적이다.
색과 크기 규칙은 docs/design-system(AIGO 디자인 시스템 v1.0) 4~5쪽을 따른다."""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent / "assets" / "brand"
NAVY, NAVY_DEEP, NAVY_NIGHT, SIGNAL, WHITE = "#25437C", "#162A58", "#0E1C40", "#F04438", "#FFFFFF"


def hexc(h):
    return np.array([int(h[i : i + 2], 16) for i in (1, 3, 5)], float)


def layer(alpha, color):
    out = np.zeros((*alpha.shape, 4))
    out[..., :3] = hexc(color)
    out[..., 3] = alpha * 255
    return out


def img(arr):
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


src = np.asarray(Image.open(ROOT / "source" / "logo.png").convert("RGB")).astype(float)
R, G, B = src[..., 0], src[..., 1], src[..., 2]
# 바탕 남색은 G 30~80, 글자 흰색은 G 240 근처, 점 빨강은 R-B 180 근처. 가장자리 안티앨리어싱이 알파로 남는다.
white = ((G - 90) / 150).clip(0, 1)
red = ((R - B - 20) / 160).clip(0, 1) * (1 - white)

# 로고 영역(흰 글자 bbox)에 여백 8px을 두고 자른다. 모든 레이어가 같은 캔버스라 겹쳐 놓으면 원래 로고가 된다.
ys, xs = np.where(white > 0.5)
y0, y1, x0, x1 = ys.min() - 8, ys.max() + 9, xs.min() - 8, xs.max() + 9
white, red = white[y0:y1, x0:x1], red[y0:y1, x0:x1]

# 글자 사이 빈 세로줄로 A, I, G, O를 나눈다.
cols = (white > 0.05).any(0)
edges = np.flatnonzero(np.diff(cols.astype(int)))
spans = list(zip(edges[::2] + 1, edges[1::2] + 1))
assert len(spans) == 4, spans
for name, (a, b) in zip("aigo", spans):
    m = np.zeros_like(white)
    m[:, a:b] = white[:, a:b]
    img(layer(m, WHITE)).save(ROOT / f"splash-{name}.png")
# 점은 앱에서 원(View)으로 그린다(제자리에서 커져야 해서). 캔버스 756x237 기준 중심 (633.4, 117.0), 지름 64.4.

# 밝은 바탕 로고: 남색 글자 + 빨간 점(디자인 시스템 '흰 바탕' 변형)
navy = layer(white, NAVY_DEEP)
navy[..., :3] = navy[..., :3] * (1 - red[..., None]) + hexc(SIGNAL) * red[..., None]
navy[..., 3] = (white + red).clip(0, 1) * 255
img(navy).save(ROOT / "logo-navy.png")

# 심볼: O 고리 + 빨간 점. O 안쪽은 투명이라 아이콘 바탕 남색이 비친다.
a, b = spans[3]
o_white, o_red = white[:, a:b], red[:, a:b]
oy = np.flatnonzero((o_white > 0.05).any(1))
o_white, o_red = o_white[oy[0] : oy[-1] + 1], o_red[oy[0] : oy[-1] + 1]


def symbol(size, ratio, ring=WHITE, dot=SIGNAL):
    """심볼을 size 캔버스 가운데에 지름 size*ratio로 놓는다."""
    s = layer(o_white, ring)
    s[..., :3] = s[..., :3] * (1 - o_red[..., None]) + hexc(dot) * o_red[..., None]
    s[..., 3] = (o_white + o_red).clip(0, 1) * 255
    im = img(s)
    d = round(size * ratio)
    im = im.resize((d, round(d * im.height / im.width)), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(im, ((size - im.width) // 2, (size - im.height) // 2), im)
    return out


def gradient(size):
    """가운데 navy -> 모서리 navyNight 원형 그라데이션."""
    yy, xx = np.mgrid[0:size, 0:size] + 0.5
    t = (np.hypot(xx - size / 2, yy - size / 2) / (size / 2 * 2**0.5)).clip(0, 1)[..., None]
    rgb = hexc(NAVY) * (1 - t) + hexc(NAVY_NIGHT) * t
    return img(np.concatenate([rgb, np.full((size, size, 1), 255.0)], -1))


# 앱 아이콘(1024, iOS·웹 파비콘): 바탕 + 심볼 지름 60%
icon = gradient(1024)
icon.alpha_composite(symbol(1024, 0.60))
icon.convert("RGB").save(ROOT / "app-icon.png")

# 안드로이드 적응형: 보이는 원(가운데 66%) 안에 심볼 지름 40%(보이는 원의 약 60%)
gradient(1024).convert("RGB").save(ROOT / "adaptive-background.png")
symbol(1024, 0.40).save(ROOT / "adaptive-foreground.png")
symbol(1024, 0.40, WHITE, WHITE).save(ROOT / "adaptive-monochrome.png")
