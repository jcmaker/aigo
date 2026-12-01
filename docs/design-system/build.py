# AIGO 디자인 시스템 문서(HTML)를 만든다. PDF까지 다시 만들려면: sh render.sh
from html import escape as esc

GROUPS = ["시작하기", "브랜드", "파운데이션", "컴포넌트", "패턴", "가이드라인"]
pages = []

ICON = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "chev": '<path d="m9 18 6-6-6-6"/>',
    "back": '<path d="m15 18-6-6 6-6"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    "alert": '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0zM12 9v4M12 17h.01"/>',
    "video": '<path d="M2 7a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1zM16 10l6-3v10l-6-3"/>',
    "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/><circle cx="9" cy="7" r="4"/>',
    "trash": '<path d="M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6M10 11v6M14 11v6"/>',
    "camera": '<path d="M3 8h3l2-3h8l2 3h3v11H3z"/><circle cx="12" cy="13" r="3.5"/>',
    "image": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-5-5L5 21"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "dots": '<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h6"/>',
    "logout": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>',
    "play": '<path d="m7 4 13 8-13 8z"/>',
    "ok": '<circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
    "no": '<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
    "thumb": '<path d="M7 11v9H4a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1zM7 11l4-8a2.5 2.5 0 0 1 2.5 2.5V9h5a2 2 0 0 1 2 2.3l-1.2 7a2 2 0 0 1-2 1.7H7"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.5" fill="currentColor"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
}


def ic(name, size=20, color="currentColor", sw=2):
    return f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>'


def page(group, title, *body, wide=False):
    pages.append((group, title, "".join(body)))


def lead(text, detail=""):
    return f'<div class="lead"><p class="lead-main">{text}</p>' + (f'<p class="muted">{detail}</p>' if detail else "") + "</div>"


def sec(title, desc="", *children):
    return f'<section><h2>{title}</h2>' + (f'<p class="muted desc">{desc}</p>' if desc else "") + "".join(children) + "</section>"


def ex(label, inner, canvas=False, cls="", dark=False):
    c = "ex-box" + (" canvas" if canvas else "") + (" dark" if dark else "") + (" " + cls if cls else "")
    return '<div class="ex">' + (f'<p class="ex-label">{label}</p>' if label else "") + f'<div class="{c}">{inner}</div></div>'


def bullets(items):
    return "<ul class='bullets'>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def dodont(dos, donts):
    def col(t, items, icon, c):
        return f'<div class="card"><p class="dd-title">{ic(icon, 16, c)} {t}</p>{bullets(items)}</div>'
    return '<div class="grid2">' + col("이렇게 써요", dos, "ok", "#067647") + col("이렇게 쓰지 않아요", donts, "no", "#D92D20") + "</div>"


def spec(head, rows, widths=None):
    cg = "<colgroup>" + "".join(f'<col style="width:{w}">' for w in widths) + "</colgroup>" if widths else ""
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="tbl"><table>{cg}<thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


def principles(items):
    return '<div class="grid2">' + "".join(
        f'<div class="card"><span class="p-ic">{ic(i, 18)}</span><p class="p-title">{t}</p><p class="p-desc">{d}</p></div>' for i, t, d in items
    ) + "</div>"


def code(text):
    return f"<pre>{esc(text)}</pre>"


def states(items, cols=4):
    return f'<div class="states" style="grid-template-columns:repeat({cols},1fr)">' + "".join(
        f'<div class="card st"><p class="st-label">{l}</p><div class="st-node">{n}</div></div>' for l, n in items
    ) + "</div>"


def grade(r):
    return "AAA" if r >= 7 else "AA" if r >= 4.5 else "큰 글자·그래픽" if r >= 3 else "미달"


def swatches(rows):
    out = ""
    for token, hx, usage, ratio in rows:
        badge = ""
        if ratio:
            bad = " bad" if ratio < 4.5 else ""
            badge = f'<span class="ratio{bad}">{ratio:.2f}:1<small>{grade(ratio)}</small></span>'
        out += f'<li><span class="chip-sw" style="background:{hx}"></span><div class="sw-t"><p><b class="mono">{token}</b> <span class="mono muted">{hx}</span></p><p class="muted">{usage}</p></div>{badge}</li>'
    return f'<ul class="swl">{out}</ul>'


def focus(size, ring="#fff", dot="#F04438", bg="transparent"):
    """로고 O의 비율 그대로: 바깥지름 1, 링 굵기 0.25, 점 지름 0.28."""
    return f'<span class="focus" style="width:{size}px;height:{size}px;border:{size*0.25:.1f}px solid {ring};background:{bg}"><i style="width:{size*0.28:.1f}px;height:{size*0.28:.1f}px;background:{dot}"></i></span>'


def btn(label, v="primary", size="", icon=None, extra=""):
    return f'<span class="btn {v} {size}" {extra}>{ic(icon, 18) if icon else ""}{label}</span>'


def chip(label, v="neutral", dot=False):
    return f'<span class="chip {v}">{"<i></i>" if dot else ""}{label}</span>'


def phone(caption, inner, bar="light"):
    status = f'<div class="p-status {bar}"><span>9:41</span><span class="p-cam"></span><span>5G ▮</span></div>'
    return f'<figure class="phone-fig"><div class="phone"><div class="screen">{status}{inner}</div></div><figcaption>{caption}</figcaption></figure>'


def tabbar(active):
    items = [("home", "홈"), ("list", "내 분석"), ("alert", "사고 현장"), ("video", "분석하기"), ("user", "계정")]
    cells = "".join(
        f'<span class="tb-cell{" on" if n == active else ""}{" scene" if n == "alert" else ""}">{ic(n, 20)}<em>{l}</em></span>' for n, l in items
    )
    return f'<div class="tabbar">{cells}</div>'


def header(title, sub="", back=False, right=""):
    return f'<div class="hdr">{"<span class=hdr-circle>" + ic("back", 18) + "</span>" if back else ""}<div class="hdr-t"><b>{title}</b>{"<span>" + sub + "</span>" if sub else ""}</div>{right}</div>'


WM_W = '<img src="assets/wordmark-white.png" alt="AIGO">'
WM_N = '<img src="assets/wordmark-navy.png" alt="AIGO">'

# ───────────────────────── 시작하기
page("시작하기", "개요",
    lead("AIGO 화면을 같은 기준으로 만들기 위한 로고·토큰·컴포넌트·패턴이에요.",
         "AIGO는 블랙박스 사고 영상을 올리면 AI가 과실 범위와 근거 장면을 정리해 주고, 사고가 난 자리에서는 지금 할 일을 순서대로 안내하는 Android 앱이에요. 이 문서는 새 로고(남색 바탕, 흰 워드마크, O 안의 빨간 점)에서 색·형태·규칙을 뽑아 앱의 다섯 화면에 맞춰 정리했어요."),
    sec("디자인 원칙", "",
        principles([
            ("target", "빨간 점은 지금 봐야 할 한 곳에만", "로고의 빨간 점은 '포착한 순간'이에요. 화면에서도 충돌 시점, 분석 중 표시, 112·119처럼 지금 봐야 할 한 곳에만 써요. 한 화면에 빨간 요소가 둘 이상 겹치지 않게 해요."),
            ("moon", "남색이 바탕, 흰색이 목소리", "머리글·핵심 카드·하단 메뉴는 깊은 남색 면이고, 그 위 글자와 아이콘은 흰색이에요. 본문은 밝은 회색 바탕에 흰 카드로 쉬어 가요."),
            ("thumb", "급할 때는 엄지로", "사고 직후에는 손이 떨리고 한 손만 써요. 중요한 버튼은 화면 아래에 고정하고 높이 48px 이상, 글자는 15px 이상으로 둬요. 되돌릴 수 없는 행동은 확인 창을 한 번 거쳐요."),
            ("search", "단정하지 않고 근거를 보여 줘요", "과실은 한 숫자가 아니라 범위(예: 20~30%)로 보여 주고, 근거 장면·법규·판례를 함께 둬요. 결과는 AI 추정이며 법적 판단이 아니라는 안내를 늘 붙여요."),
        ])),
    sec("앱이 하는 일과 화면 구성", "하단 메뉴 다섯 칸이 앱의 전부예요. 디자인 시스템의 패턴도 이 다섯 화면을 기준으로 해요.",
        spec(["화면", "하는 일", "핵심 부품", "분위기"], [
            ["홈", "최근 분석 1건(2주 안), 영상 분석 시작, 사고 현장 모드 진입", "남색 핵심 카드, 최근 분석 줄", "차분함"],
            ["내 분석", "분석 목록, 여러 개 골라 지우기", "AnalysisRow, 탭, 선택 막대", "정돈됨"],
            ["사고 현장", "질문 카드 → 지금 할 일, 112·119, 현장 사진", "질문 카드, 긴급 버튼, 도구 타일", "긴급하지만 침착함"],
            ["분석하기", "① 영상 고르기 ② 동의 ③ 올리고 분석 시작", "단계 제목, 동의 스위치, 진행 막대", "안내"],
            ["계정", "프로필, 상품 보기, 로그아웃, 탈퇴", "MenuRow, 확인 창", "조용함"],
        ], ["13%", "37%", "30%", "20%"])),
    sec("참고한 기준", "",
        bullets([
            "<b>WCAG 2.2 AA</b> — 글자 대비 4.5:1, 큰 글자·아이콘·경계 3:1, 터치 영역 48×48px",
            "<b>토스 UX 라이팅 원칙</b> — 해요체, 쉬운 말, 한 문장에 한 가지",
            "<b>erp--quest-on 디자인 시스템</b> — 이 문서의 양식(한 줄 요약 → 구획 → 예시 → 사용 기준 → 토큰 표)",
        ])),
)

page("시작하기", "사용 방법",
    lead("색·간격·모서리는 <span class='mono'>theme.ts</span> 토큰으로만 정하고, 부품은 <span class='mono'>components/ui</span>에서 가져와요.",
         "새 부품이 필요하면 화면 파일 안에 만들지 말고 components/ui에 두고 이 문서에도 올려요."),
    sec("구조", "",
        code("""apps/app/src/
├─ theme.ts               # 토큰의 유일한 원천 (color · space · radius · type)
├─ components/ui/         # 기본 부품 (Button, Card, Chips, ConfirmDialog, FloatingTabBar…)
├─ components/            # 화면 부품 (AnalysisRow, SceneGuide, report-sections…)
├─ app/(tabs)/            # 하단 메뉴 다섯 화면 (home · analyses · emergency · upload · account)
└─ app/analyses/[id].tsx  # 분석 진행 · 리포트""")),
    sec("가져와서 쓰기", "",
        code("""import { Button, Card, useConfirm } from '@/components/ui';
import { color, radius, space, type } from '@/theme';

<View style={{ backgroundColor: color.navyDeep, borderRadius: radius.card, padding: space[5] }}>
  <Text style={[type.title, { color: color.white }]}>어떤 영상을 분석할까요?</Text>
  <Button label="갤러리에서 영상 고르기" variant="onDark" icon="image" onPress={pick} />
</View>""")),
    sec("지켜 주세요", "",
        bullets([
            "<span class='mono'>'#25437C'</span> 같은 원시 값을 화면에 직접 쓰지 않고 <span class='mono'>color.navy</span>처럼 토큰을 써요.",
            "흰 바탕 위 빨간 <b>글자</b>는 <span class='mono'>signalText</span>(#D92D20)를 써요. 로고 빨강 <span class='mono'>signal</span>(#F04438)은 흰 바탕 대비 3.76:1이라 점·면·큰 아이콘에만 써요.",
            "남색 면 위에 빨간 <b>글자</b>를 올리지 않아요(대비 2.57:1). 남색 위 빨강은 흰 링으로 둘러싼 점만 돼요.",
            "되돌릴 수 없는 행동(분석 삭제, 탈퇴, 112·119 전화)은 <span class='mono'>useConfirm</span> 확인 창을 거쳐요.",
            "문구는 해요체를 따라요(가이드라인 › UX 라이팅).",
        ])),
    sec("아직 맞추지 못한 것", "지금 앱(v0.3.8)과 이 문서가 다른 곳이에요. 고칠 때 이 목록에서 지워요.",
        bullets([
            "앱의 포인트 색은 아직 민트(<span class='mono'>mint #3FCF8E</span>, <span class='mono'>mintDeep #0B7A4D</span>)예요. 새 로고에는 민트가 없어 포인트를 남색으로 옮기고, 초록은 '완료' 상태에만 남겨요. 옮길 값은 부록의 토큰 표에 있어요.",
            "앱의 남색 <span class='mono'>ink #1A2B4C</span>는 로고 남색보다 회색 기운이 많아요. <span class='mono'>navyDeep #162A58</span>로 바꿔요. 로고 토큰(navy·navyDeep·navyNight·signal)은 v0.3.8에서 <span class='mono'>theme.ts</span>에 들어갔지만 아직 로고·아이콘·시작 화면에만 써요.",
            "로고는 1024px PNG 한 장뿐이에요. 워드마크 벡터(SVG)가 없어 이 문서의 변형은 PNG에서 뽑았어요. 인쇄·큰 간판 전에 벡터로 다시 그려야 해요.",
            "한글 글꼴은 기기 기본 글꼴이에요. Pretendard를 앱에 넣을지는 APK 크기를 보고 정해요.",
        ])),
)

# ───────────────────────── 브랜드
page("브랜드", "로고",
    lead("굵고 둥근 흰 글자 네 개, 그리고 O 안의 빨간 점 하나예요.",
         "사고가 났을 때 나오는 말 '아이고'와 소리가 같아요. O는 블랙박스 렌즈이자 초점이고, 빨간 점은 AI가 포착한 사고의 순간을 뜻해요."),
    sec("구성", "",
        ex("", f'<div class="logo-hero">{WM_W}</div>', cls="nopad brandbg"),
        '<div class="grid3">'
        '<div class="card"><p class="p-title">워드마크</p><p class="p-desc">A·I·G·O 네 글자. 획 굵기가 같고 끝이 모두 둥글어요. 직접 그린 글자라 글꼴로 대신 치지 않아요.</p></div>'
        '<div class="card"><p class="p-title">포착점</p><p class="p-desc">O 안의 빨간 점(#F04438). 지름은 글자 높이의 28%예요. 색이 있는 로고에서는 늘 빨강이에요.</p></div>'
        '<div class="card"><p class="p-title">바탕</p><p class="p-desc">가운데가 밝은 남색(#25437C)에서 가장자리 깊은 남색(#0E1C40)으로 번지는 원형 그라데이션이에요.</p></div>'
        '</div>'),
    sec("여백", "I 글자의 획 굵기를 x라고 해요(워드마크 너비의 약 7.6%). 로고 둘레로 최소 1x를 비우고, 2x를 권해요.",
        ex("", f'<div class="clear"><div class="clear-in">{WM_W}<span class="cx t">x</span><span class="cx b">x</span><span class="cx l">x</span><span class="cx r">x</span></div></div>', cls="nopad brandflat")),
    sec("최소 크기", "이보다 작으면 포착점이 뭉개져요. 더 작은 자리에는 심볼(O)만 써요.",
        f'<div class="grid3">'
        f'<div class="card minsz"><div class="mini navy" style="width:96px">{WM_W}</div><p class="p-desc"><b>화면</b> 너비 96px 이상</p></div>'
        f'<div class="card minsz"><div class="mini navy" style="width:76px">{WM_W}</div><p class="p-desc"><b>인쇄</b> 너비 20mm 이상</p></div>'
        f'<div class="card minsz"><div class="mini navy sym"><img src="assets/symbol-white.png"></div><p class="p-desc"><b>심볼</b> 24px 이상(파비콘 16px는 점만 크게)</p></div>'
        f'</div>'),
)

page("브랜드", "로고 변형과 금지",
    lead("남색 바탕 위 흰 워드마크가 기본이에요. 바탕을 못 고를 때만 다른 변형을 써요."),
    sec("변형", "",
        '<div class="grid2">'
        f'<figure class="var"><div class="var-box brandbg">{WM_W}</div><figcaption><b>기본</b> 남색 그라데이션 + 흰 워드마크 + 빨간 점. 스플래시, 발표 표지, 스토어 이미지</figcaption></figure>'
        f'<figure class="var"><div class="var-box" style="background:#162A58">{WM_W}</div><figcaption><b>단색 남색</b> 그라데이션을 못 쓰는 곳(앱 머리글, 인쇄 1도+별색)</figcaption></figure>'
        f'<figure class="var"><div class="var-box" style="background:#fff;border:1px solid var(--line)">{WM_N}</div><figcaption><b>흰 바탕</b> 남색 워드마크 + 빨간 점. 문서, README, 영수증</figcaption></figure>'
        f'<figure class="var"><div class="var-box" style="background:#101828"><img src="assets/wordmark-mono-white.png"></div><figcaption><b>한 가지 색</b> 흰색 또는 남색만. 각인, 팩스, 워터마크. 점도 같은 색이에요</figcaption></figure>'
        '</div>'),
    sec("앱 아이콘과 심볼", "작은 자리에서는 O와 빨간 점만 남겨요. 앱 아이콘은 Android 적응형 아이콘의 안전 영역(가운데 66%) 안에 심볼을 둬요.",
        '<div class="icons-row">'
        '<figure><div class="appicon brandbg"><img src="assets/symbol-white.png"></div><figcaption>앱 아이콘 (둥근 네모)</figcaption></figure>'
        '<figure><div class="appicon brandbg round"><img src="assets/symbol-white.png"></div><figcaption>앱 아이콘 (원)</figcaption></figure>'
        '<figure><div class="appicon" style="background:#fff;border:1px solid var(--line)"><img src="assets/symbol-navy.png"></div><figcaption>흰 바탕 심볼</figcaption></figure>'
        '<figure><div class="appicon sm brandbg"><img src="assets/symbol-white.png"></div><figcaption>알림 · 48px</figcaption></figure>'
        '<figure><div class="appicon xs brandbg"><img src="assets/symbol-white.png"></div><figcaption>파비콘 · 24px</figcaption></figure>'
        '</div>'),
    sec("이렇게 쓰지 않아요", "",
        '<div class="grid4 donts">'
        f'<figure><div class="var-box sm" style="background:#162A58"><img src="assets/wordmark-white.png" style="transform:scaleX(1.35)"></div><figcaption>{ic("no",13,"#D92D20")} 늘이거나 눌러요</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:#162A58"><img src="assets/wordmark-white.png" style="filter:hue-rotate(120deg) saturate(1.5)"></div><figcaption>{ic("no",13,"#D92D20")} 점 색을 바꿔요</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:#F04438"><img src="assets/wordmark-white.png"></div><figcaption>{ic("no",13,"#D92D20")} 빨간 바탕에 올려요</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:linear-gradient(135deg,#9bd,#fc9 60%,#6a8)"><img src="assets/wordmark-white.png"></div><figcaption>{ic("no",13,"#D92D20")} 복잡한 사진·무늬 위</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:#162A58"><img src="assets/wordmark-white.png" style="transform:rotate(-12deg) scale(.85)"></div><figcaption>{ic("no",13,"#D92D20")} 기울여요</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:#162A58"><img src="assets/wordmark-white.png" style="filter:drop-shadow(0 4px 3px #000) drop-shadow(0 0 6px #6cf)"></div><figcaption>{ic("no",13,"#D92D20")} 그림자·빛 효과</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:#162A58"><span style="font:800 30px Pretendard;color:#fff;letter-spacing:-1px">AIGO</span></div><figcaption>{ic("no",13,"#D92D20")} 글꼴로 다시 쳐요</figcaption></figure>'
        f'<figure><div class="var-box sm" style="background:#E9EEF8"><img src="assets/wordmark-white.png"></div><figcaption>{ic("no",13,"#D92D20")} 밝은 바탕에 흰 로고</figcaption></figure>'
        '</div>'),
)

# ───────────────────────── 파운데이션: 색
page("파운데이션", "색상",
    lead("남색으로 면을 만들고, 흰색으로 말하고, 빨강은 지금 봐야 할 한 곳에만 써요.",
         "모든 색은 로고에서 나왔어요. 남색 두 단계는 로고 바탕의 가운데와 가장자리, 빨강은 포착점, 흰색은 워드마크예요. 대비 값은 표시된 바탕 기준으로 계산했어요."),
    sec("토큰 구조", "",
        code("""export const color = {
  navy: '#25437C',       // 로고 바탕 가운데. 기본 버튼, 링크, 선택됨
  navyDeep: '#162A58',   // 머리글, 핵심 카드, 하단 메뉴
  navyNight: '#0E1C40',  // 로고 바탕 가장자리. 스플래시, 그라데이션 끝
  signal: '#F04438',     // 로고 포착점. 점·면·큰 아이콘 전용
} as const;""")),
    sec("면", "화면 바탕은 남색 기운이 도는 밝은 회색이고, 그 위에 흰 카드를 올려요. 남색 면은 화면마다 한두 곳이에요.",
        swatches([
            ("bg", "#F4F6FB", "화면 바탕", None),
            ("white", "#FFFFFF", "카드, 목록 행, 입력, 확인 창", None),
            ("navyDeep", "#162A58", "머리글, 핵심 카드, 질문 카드, 하단 메뉴", None),
            ("navy", "#25437C", "기본 버튼 면, 선택된 칸, 진행 막대", None),
            ("navySoft", "#E9EEF8", "선택된 행, 번호 동그라미, 아이콘 바탕", None),
            ("navyNight", "#0E1C40", "스플래시, 로고 그라데이션 가장자리", None),
        ])),
    sec("글자", "흰 바탕 기준 대비예요. 마지막 두 줄은 남색 면(navyDeep) 위 대비예요.",
        swatches([
            ("text", "#101828", "제목, 본문", 17.75),
            ("textSub", "#475467", "보조 설명, 날짜", 7.69),
            ("textMuted", "#667085", "메타, 자리 표시 글자", 4.97),
            ("navy", "#25437C", "링크, 카드 오른쪽 행동, 선택된 탭", 9.67),
            ("signalText", "#D92D20", "오류, 탈퇴, 삭제 글자", 4.83),
            ("white · navyDeep 위", "#FFFFFF", "남색 면 위 제목·본문", 13.94),
            ("onNavySub · navyDeep 위", "#A9BBE0", "남색 면 위 보조 설명", 7.22),
        ])),
)

page("파운데이션", "색상 · 신호와 상태",
    lead("빨강은 로고의 점에서 온 신호색이에요. 초록·주황은 상태를 말할 때만 써요."),
    sec("신호 빨강", "쓰임은 세 가지뿐이에요: ① 포착(충돌 시점, 녹화·분석 중) ② 긴급(112·119) ③ 되돌릴 수 없음(삭제, 탈퇴, 오류).",
        swatches([
            ("signal", "#F04438", "로고 점, 충돌 시점 마커, 분석 중 점. 글자에는 쓰지 않아요", 3.76),
            ("signalText", "#D92D20", "빨간 글자, 긴급·삭제 버튼 면(흰 글자 대비 4.83:1)", 4.83),
            ("signalDeep", "#B42318", "연한 빨강 면 위 글자, 눌렸을 때", 6.57),
            ("signalSoft", "#FEF3F2", "오류 안내 면, 위험 버튼(연한) 면", None),
        ]),
        ex("남색 면 위에서는 흰 링으로 둘러싸야 보여요 (빨강/남색 2.57:1 → 흰 링/남색 9.67:1)",
           f'<div class="row gap24">{focus(56)}{focus(40)}{focus(28)}<span class="live"><i></i>분석 중</span><span style="color:#F04438;font-weight:700;font-size:15px;text-decoration:line-through;opacity:.9">빨간 글자</span></div>', dark=True)),
    sec("상태 색", "색만으로 구분하지 않고 늘 글자나 아이콘과 함께 써요.",
        spec(["상태", "보기", "글자 · 면", "쓰는 곳"], [
            ["완료", chip("분석 완료", "ok", True), "<span class='mono'>#067647 · #ECFDF3</span> 5.40:1", "분석 상태, 끝난 단계 체크, 저장 알림"],
            ["진행", chip("분석 중", "run", True), "<span class='mono'>#25437C · #E9EEF8</span> 8.31:1", "대기·분석 중, 지금 단계"],
            ["주의", chip("영상이 길어요", "warn", True), "<span class='mono'>#B54708 · #FFFAEB</span> 5.20:1", "한도 임박, 연결 불안정"],
            ["실패·위험", chip("분석 실패", "bad", True), "<span class='mono'>#B42318 · #FEF3F2</span> 6.05:1", "분석 실패, 오류, 다친 사람 있음"],
        ], ["13%", "24%", "30%", "33%"])),
    sec("남색 단계와 사용 비율", "한 화면에서 밝은 면 60%, 남색 30%, 신호·상태 색 10% 안쪽이에요. 빨강은 그 10% 가운데서도 한 점이에요.",
        '<div class="scale">' + "".join(
            f'<div style="background:{h};color:{"#fff" if i < 6 else "#162A58"}"><b>{n}</b><span>{h}</span></div>'
            for i, (n, h) in enumerate([("950", "#0B1633"), ("900", "#0E1C40"), ("800", "#162A58"), ("700", "#1D3669"), ("600", "#25437C"), ("500", "#3A5FA8"), ("400", "#6F8CC8"), ("300", "#A9BBE0"), ("200", "#D3DCF0"), ("100", "#E9EEF8"), ("50", "#F4F6FB")])
        ) + '</div>'
        '<div class="ratio-bar"><span style="flex:60;background:#F4F6FB;color:#475467">밝은 면 60</span><span style="flex:30;background:#162A58;color:#fff">남색 30</span><span style="flex:8;background:#E9EEF8;color:#25437C">상태 8</span><span style="flex:2;background:#F04438"></span></div>'),
    sec("사용 기준", "",
        dodont([
            "한 화면의 결론 행동 하나만 남색 버튼으로.",
            "충돌 시점·분석 중처럼 '지금 여기'를 가리킬 때 빨간 점.",
        ], [
            "장식으로 빨강 쓰기. 빨간 글자를 남색 면 위에 올리기.",
            "민트·하늘색 같은 로고에 없는 포인트 색 더하기.",
        ])),
)

# ───────────────────────── 타이포
page("파운데이션", "타이포그래피",
    lead("굵은 제목과 또렷한 숫자예요. 본문은 15px 아래로 내려가지 않아요.",
         "로고의 굵고 둥근 획에 맞춰 제목은 800 굵기를 써요. 글꼴은 Pretendard를 기준으로 하고, 앱에 넣기 전까지는 기기 기본 글꼴로 보여요. 숫자는 폭이 같은 tabular-nums로 써서 과실 %와 경과 시간이 흔들리지 않게 해요."),
    sec("크기 단계", "",
        '<div class="tbl"><table class="type-tbl"><thead><tr><th>토큰</th><th>크기 / 굵기</th><th>보기</th><th>쓰는 곳</th></tr></thead><tbody>'
        '<tr><td>display</td><td>34 / 800 · −1</td><td><span style="font-size:34px;font-weight:800;letter-spacing:-1px;line-height:1.1">20~30%</span></td><td>리포트의 내 과실 범위</td></tr>'
        '<tr><td>title</td><td>24 / 800 · −0.5</td><td><span style="font-size:24px;font-weight:800;letter-spacing:-.5px">어떤 사고인가요?</span></td><td>화면 제목, 질문 카드 제목, 확인 창 제목(21)</td></tr>'
        '<tr><td>headline</td><td>17 / 700</td><td><span style="font-size:17px;font-weight:700">지금 할 일</span></td><td>카드 제목, 단계 제목, 목록 행 제목(16)</td></tr>'
        '<tr><td>body</td><td>15 / 400 · 줄 22</td><td><span style="font-size:15px;line-height:22px">화면을 닫아도 분석은 계속돼요.</span></td><td>본문, 안내, 선택지 설명</td></tr>'
        '<tr><td>label</td><td>15 / 600</td><td><span style="font-size:15px;font-weight:600">갤러리에서 영상 고르기</span></td><td>버튼(16), 링크, 탭</td></tr>'
        '<tr><td>caption</td><td>13 / 400</td><td><span style="font-size:13px;color:#475467">11월 24일 · 내 차 사고</span></td><td>날짜, 메타, 보조 설명</td></tr>'
        '<tr><td>micro</td><td>12 / 500</td><td><span style="font-size:12px;font-weight:500;color:#667085">AIGO 앱 v0.3.7</span></td><td>하단 메뉴 글자, 버전. 이보다 작게 쓰지 않아요</td></tr>'
        '</tbody></table></div>'),
    sec("숫자", "과실 범위는 앱에서 가장 중요한 글자예요. 가장 크게, 남색으로, 물결표(~)로 범위를 잇고 % 는 숫자 크기의 60%로 써요.",
        ex("", '<div class="row gap24" style="align-items:flex-end">'
               '<div><p class="cap">내 과실 범위</p><p class="num">20~30<small>%</small></p></div>'
               '<div><p class="cap">경과</p><p class="num sm">1:25</p></div>'
               '<div><p class="cap">단계</p><p class="num sm">3<small>/6</small></p></div>'
               '<div class="on-navy"><p class="cap" style="color:#A9BBE0">남색 면 위</p><p class="num" style="color:#fff">20~30<small>%</small></p></div>'
               '</div>')),
    sec("사용 기준", "",
        dodont([
            "한 화면에 800 굵기는 제목과 핵심 숫자 둘까지.",
            "사고 현장 모드의 설명 글자는 15px 이상.",
            "긴 사고 이름은 두 줄까지 보이고 단어 단위로 줄바꿈.",
        ], [
            "12px보다 작은 글자.",
            "회색 글자(textMuted)로 꼭 읽어야 하는 안내 쓰기.",
            "과실을 '25%'처럼 한 숫자로 단정하기.",
        ])),
)

# ───────────────────────── 간격·모서리
page("파운데이션", "간격 · 모서리 · 그림자 · 모션",
    lead("4px 단위로 띄우고, 크게 둥글리고, 그림자는 떠 있는 것에만 써요.",
         "로고의 획 끝이 모두 둥글어서 화면의 모서리도 크게 둥글어요. 다만 완전한 원(pill)은 칩, 긴급 버튼, 하단 메뉴처럼 '떠 있거나 눌러야 하는 것'에만 써요."),
    sec("간격", "화면 좌우 여백 16, 카드 안쪽 16~20, 카드 사이 12예요.",
        '<div class="space-row">' + "".join(
            f'<div><span class="sp" style="width:{v}px;height:{v}px"></span><b class="mono">space[{k}]</b><em>{v}px</em></div>' for k, v in [(1, 4), (2, 8), (3, 12), (4, 16), (5, 20), (6, 24), (8, 32)]
        ) + '</div>'),
    sec("모서리", "",
        '<div class="radius-row">' + "".join(
            f'<div><span class="rd" style="border-radius:{v}px"></span><b class="mono">{k}</b><em>{t}</em><small>{u}</small></div>' for k, v, t, u in [
                ("icon", 12, "12px", "아이콘 바탕, 사진"), ("input", 14, "14px", "입력, 스위치 줄"), ("row", 16, "16px", "버튼, 목록 행, 타일"),
                ("video", 20, "20px", "영상, 확인 창"), ("card", 24, "24px", "카드, 질문 카드"), ("pill", 60, "999px", "칩, 긴급 버튼, 하단 메뉴")]
        ) + '</div>'),
    sec("크기", "누를 수 있는 것은 모두 48px 이상이에요.",
        spec(["대상", "값", "이유"], [
            ["버튼 높이", "<span class='mono'>lg 56 · md 48 · sm 40</span>", "sm은 카드 안 보조 행동에만. 터치 영역은 hitSlop으로 48을 채워요"],
            ["목록 행 · 선택지", "<span class='mono'>최소 64</span>", "사고 현장 모드에서 한 손으로 누르기"],
            ["하단 메뉴 칸", "<span class='mono'>62 × 54</span>", "아이콘 22 + 글자 12"],
            ["머리글 동그라미 버튼", "<span class='mono'>40 × 40</span>", "뒤로, 더 보기(⋯). hitSlop 4"],
            ["긴급 버튼(아래 고정)", "<span class='mono'>높이 48~56, 가로 반반</span>", "112·119가 엄지 닿는 곳에 늘 보이게"],
        ], ["24%", "30%", "46%"])),
    sec("그림자와 모션", "면은 테두리(line #E4E7EC 1px)로 나누고, 그림자는 화면 위에 떠 있는 세 가지에만 써요.",
        '<div class="grid3">'
        '<div class="card sh1"><p class="p-title">떠 있는 버튼</p><p class="p-desc mono">0 4 10 rgba(14,28,64,.18)</p><p class="p-desc">긴급 버튼, 선택 막대</p></div>'
        '<div class="card sh2"><p class="p-title">하단 메뉴</p><p class="p-desc mono">0 8 24 rgba(14,28,64,.28)</p><p class="p-desc">FloatingTabBar</p></div>'
        '<div class="card sh3"><p class="p-title">확인 창</p><p class="p-desc mono">뒤 가림 rgba(0,0,0,.45)</p><p class="p-desc">ConfirmDialog, 메뉴</p></div>'
        '</div>',
        spec(["움직임", "시간 · 곡선", "쓰는 곳"], [
            ["누름", "<span class='mono'>100ms · scale 0.97</span>", "카드형 버튼, 타일"],
            ["나타남·사라짐", "<span class='mono'>200ms · ease-out</span>", "확인 창, 메뉴, 토스트(2초 뒤 400ms로 사라짐)"],
            ["자리 이동", "<span class='mono'>250ms · spring</span>", "하단 메뉴 선택 동그라미"],
            ["살아 있음", "<span class='mono'>1.2s 반복</span>", "분석 중 링 회전, 진행 막대 반짝임. '동작 줄이기'를 켜면 꺼요"],
        ], ["20%", "32%", "48%"])),
)

# ───────────────────────── 아이콘·데이터
gauge = '<div class="gauge">' + "".join(f'<i class="{"on" if i == 2 else ""}"></i>' for i in range(10)) + '</div>'
page("파운데이션", "아이콘 · 포착점 · 데이터 시각화",
    lead("아이콘은 굵은 둥근 선, 강조는 로고의 링과 점이에요."),
    sec("아이콘", "24px 격자, 선 굵기 2px, 끝과 모서리는 둥글게(로고의 획과 같은 성격). 채운 아이콘과 섞지 않아요.",
        '<div class="icon-grid">' + "".join(f'<div>{ic(n, 22)}<em>{l}</em></div>' for n, l in [
            ("home", "홈"), ("list", "내 분석"), ("alert", "사고 현장"), ("video", "영상"), ("user", "계정"), ("camera", "촬영"), ("image", "사진"),
            ("phone", "전화"), ("users", "알릴 사람"), ("bell", "알림"), ("upload", "올리기"), ("file", "PDF"), ("trash", "삭제"), ("check", "완료")]) + '</div>',
        spec(["자리", "크기", "색"], [
            ["하단 메뉴", "22px", "흰색 / 선택되면 남색(흰 동그라미 위)"],
            ["목록 행 · 타일 아이콘 바탕(40~44px)", "20~22px", "navy, 바탕 navySoft"],
            ["버튼 안", "18px", "버튼 글자색과 같게"],
            ["머리글 동그라미(40px)", "20px", "흰색, 바탕 rgba(255,255,255,.12)"],
        ], ["44%", "16%", "40%"])),
    sec("포착점 (링과 점)", "로고 O의 비율을 그대로 쓰는 강조 표시예요. 바깥지름 1 : 링 굵기 0.25 : 점 지름 0.28. '지금 여기'를 가리킬 때만 써요.",
        '<div class="grid2">' +
        ex("남색 면 위", f'<div class="row gap24">{focus(64)}{focus(44)}{focus(28)}{focus(18)}</div>', dark=True) +
        ex("밝은 면 위", f'<div class="row gap24">{focus(64, "#162A58")}{focus(44, "#162A58")}{focus(28, "#162A58")}{focus(18, "#162A58")}</div>') +
        '</div>',
        spec(["쓰임", "모양", "뜻"], [
            ["충돌 시점 마커", f'{focus(20, "#fff", "#F04438", "#162A58")}', "근거 영상 재생 막대에서 AI가 잡은 충돌 순간"],
            ["지금 단계", f'{focus(20, "#25437C", "#F04438")}', "분석 진행 단계 목록에서 돌고 있는 단계(링이 회전)"],
            ["분석 중 표시", '<span class="live lt"><i></i>분석 중</span>', "목록 행·머리글의 살아 있는 상태. 점만 깜빡여요"],
        ], ["24%", "22%", "54%"])),
    sec("데이터 시각화", "숫자를 그림으로 보일 때도 남색 한 가지와 빨간 점 하나만 써요.",
        '<div class="grid2">' +
        ex("과실 범위 막대 — 10칸, 범위에 걸친 칸만 남색", f'<div class="col" style="width:100%"><div class="row" style="justify-content:space-between;width:100%"><span class="cap">내 과실</span><b style="font-size:20px;font-weight:800;color:#25437C">20~30%</b></div>{gauge}<div class="row" style="justify-content:space-between;width:100%"><span class="cap">0</span><span class="cap">50</span><span class="cap">100</span></div></div>') +
        ex("근거 영상 재생 막대 — 충돌 시점에 포착점", f'<div class="col" style="width:100%"><div class="scrub"><i class="played"></i><span class="mark" style="left:62%">{focus(20, "#fff", "#F04438", "#162A58")}</span><span class="tick" style="left:28%"></span><span class="tick" style="left:81%"></span></div><div class="row" style="justify-content:space-between;width:100%"><span class="cap">0:00</span><span class="cap" style="color:#D92D20;font-weight:600">0:14 충돌</span><span class="cap">0:23</span></div></div>') +
        '</div>'),
)

# ───────────────────────── 컴포넌트: 버튼
page("컴포넌트", "Button",
    lead("한 화면의 결론 행동은 남색 버튼 하나예요.",
         "모서리는 16px, 긴급 버튼만 완전한 원(pill)이에요. 글자는 16px 700, 아이콘은 글자 왼쪽 18px."),
    sec("종류", "",
        ex("밝은 면 위", '<div class="row wrap gap12">' + btn("분석 시작", "primary") + btn("다른 영상 고르기", "secondary") + btn("분석 삭제", "danger", icon="trash") + btn("이전 질문", "text", icon="back") + '</div>'),
        ex("남색 면 위", '<div class="row wrap gap12">' + btn("갤러리에서 영상 고르기", "onDark", icon="image") + btn("나중에 하기", "ghostDark") + '</div>', dark=True),
        ex("긴급 — 사고 현장 모드 아래 고정, 확인 창의 되돌릴 수 없는 행동", '<div class="row gap8" style="width:100%">' + btn("112 경찰 신고", "emergency", icon="alert", extra='style="flex:1"') + btn("119 구급·소방", "emergency", icon="phone", extra='style="flex:1"') + '</div>', canvas=True)),
    sec("상태와 크기", "높이는 lg 56 · 기본 52 · md 48 · sm 40이에요. sm은 카드 안 보조 행동에만 써요.",
        states([
            ("기본", btn("분석 시작", "primary", "md")),
            ("누름 · navyDeep", btn("분석 시작", "primary pressed", "md")),
            ("끔 · 이유를 위에 한 줄", btn("분석 시작", "primary disabled", "md")),
            ("진행 중", btn('<span class="spin"></span>올리는 중', "primary", "md")),
        ])),
    sec("속성", "",
        spec(["variant", "면 · 글자", "쓰는 곳"], [
            ["primary", "<span class='mono'>navy · white</span>", "화면의 결론 행동 하나(분석 시작, 가입하기, 번호 저장)"],
            ["secondary", "<span class='mono'>white · navyDeep · line 테두리</span>", "취소, 다른 선택, 로그아웃"],
            ["onDark", "<span class='mono'>white · navyDeep</span>", "남색 카드 안의 행동"],
            ["danger", "<span class='mono'>signalSoft · signalDeep</span>", "되돌릴 수 있는 위험, 메뉴 속 삭제"],
            ["emergency", "<span class='mono'>signalText · white · pill</span>", "112·119, 확인 창의 삭제·탈퇴"],
            ["text", "<span class='mono'>투명 · text</span>", "이전 질문, 닫기 같은 가벼운 이동"],
        ], ["18%", "36%", "46%"])),
    sec("사용 기준", "",
        dodont([
            "버튼 이름은 누르면 일어나는 일로: '3건 삭제', '112에 전화 걸기'.",
            "꺼진 버튼 위에는 이유 한 줄: '2번에서 동의하면 누를 수 있어요'.",
        ], [
            "남색 버튼 두 개를 나란히.",
            "'확인', '예' 같은 이름. 빨간 버튼을 확인 창 없이 바로 실행.",
        ])),
)

# ───────────────────────── 컴포넌트: 입력·칩
page("컴포넌트", "입력 · 동의 스위치 · 칩",
    lead("입력은 흰 면에 회색 테두리, 켜짐과 선택은 남색이에요."),
    sec("TextField", "높이 52, 모서리 14, 글자 16. 포커스는 남색 2px 테두리, 오류는 빨간 테두리와 아래 한 줄이에요.",
        states([
            ("비어 있음", '<span class="field"><em>보험사 전화번호</em></span>'),
            ("포커스", '<span class="field focus-on">1588-<u></u></span>'),
            ("채움", '<span class="field">1588-2504</span>'),
            ("오류", '<span class="field err">15</span><small class="errline">번호를 끝까지 적어 주세요</small>'),
        ])),
    sec("CodeInput", "이메일 인증번호 6칸. 칸 44×52, 지금 칸은 남색 테두리.",
        ex("", '<div class="row gap8">' + "".join(f'<span class="codebox{" on" if i == 3 else ""}">{d}</span>' for i, d in enumerate(["4", "8", "2", "", "", ""])) + '</div>')),
    sec("ConsentSwitch", "영상 분석 동의. 줄 높이 56 이상, 스위치 52×30. 켜지면 남색이고 줄 전체를 눌러도 바뀌어요.",
        '<div class="grid2">' +
        ex("꺼짐", '<div class="consent"><span>위 내용을 확인했고 영상 분석에 동의합니다.</span><i class="sw"></i></div>') +
        ex("켜짐", '<div class="consent on"><span>위 내용을 확인했고 영상 분석에 동의합니다.</span><i class="sw on"></i></div>') +
        '</div>'),
    sec("칩", "높이 28, 완전한 원, 글자 13px 600. 상태 칩은 점과 글자를 함께 써요.",
        ex("상태 칩", '<div class="row wrap gap8">' + chip("분석 완료", "ok", True) + chip("분석 중", "run", True) + chip("대기 중", "run", True) + chip("분석 실패", "bad", True) + chip("업로드 안 끝남", "neutral", True) + '</div>'),
        ex("요약 칩 — 사고 현장 모드 답 요약, 리포트 사고 유형", '<div class="row wrap gap8">' + chip("일반 도로") + chip("차 대 차") + chip("뒤에서 받힘") + chip("부상 가능성 있음", "bad") + chip("DashPi", "navy") + '</div>'),
        ex("탭 — 내 분석 필터, 리포트 탭", '<div class="tabs"><span class="on">요약</span><span>근거</span><span>법규·판례</span></div>', cls="nopad")),
    sec("사용 기준", "",
        dodont([
            "자리 표시 글자는 예시가 아니라 무엇을 적는지: '보험사 전화번호'.",
            "칩 한 줄에 빨간 칩은 하나까지.",
        ], [
            "오류를 테두리 색으로만 알리기(아래 한 줄을 함께).",
            "칩을 버튼처럼 쓰기. 누를 수 있으면 탭이나 버튼으로.",
        ])),
)

# ───────────────────────── 컴포넌트: 카드·행·내비
def arow(title, status, cls, date, rng="", icon="video", sel=None):
    left = (f'<span class="ck{" on" if sel else ""}">{ic("check", 14, "#fff") if sel else ""}</span>' if sel is not None
            else f'<span class="ar-ic {cls}">{ic(icon, 20)}</span>')
    return (f'<div class="arow{" picked" if sel else ""}">{left}<div class="ar-t"><b>{title}</b><p>{chip(status, cls, True)}<em>{date}</em></p></div>'
            + (f'<div class="ar-r"><small>내 과실</small><b>{rng}</b></div>' if rng else "") + ("" if sel is not None else ic("chev", 16, "#98A2B3")) + '</div>')


page("컴포넌트", "카드 · 목록 행 · 머리글 · 하단 메뉴",
    lead("흰 카드는 정보를 담고, 남색 카드는 화면의 핵심 하나를 말해요."),
    sec("Card", "모서리 24, 안쪽 16~20. 흰 카드는 line 테두리 1px로 바탕과 나눠요. 남색 카드는 화면마다 하나예요.",
        '<div class="grid2">' +
        ex("흰 카드 — 제목 17/700, 오른쪽 행동은 남색 글자", '<div class="ucard"><div class="row" style="justify-content:space-between"><b class="h17">지금 할 일</b><span class="link">2/6 완료</span></div><p class="body15">안전한 곳으로 옮기고 비상등을 켜요.</p></div>', canvas=True) +
        ex("남색 카드 — 리포트 요약, 영상 고르기, 질문", f'<div class="ucard navy"><span class="cap" style="color:#A9BBE0">사고 분석 요약</span><p class="num" style="color:#fff;font-size:30px">20~30<small>%</small></p><p class="body15" style="color:#A9BBE0">뒤차가 안전거리를 지키지 않은 추돌로 보여요.</p></div>', canvas=True) +
        '</div>'),
    sec("AnalysisRow", "높이 76 이상, 모서리 16. 왼쪽 아이콘 바탕 44, 제목 16/700 두 줄까지, 오른쪽에 내 과실 범위. 고르는 중에는 아이콘 자리에 체크 동그라미가 와요.",
        ex("", '<div class="col gap8" style="width:100%">' +
           arow("신호 없는 교차로 측면 충돌", "분석 완료", "ok", "11월 24일", "20~30%") +
           arow("영상을 분석하고 있어요", "분석 중", "run", "방금") +
           arow("주차장 후진 접촉", "분석 완료", "ok", "11월 18일", "60~70%", sel=True) +
           '</div>', canvas=True)),
    sec("머리글과 탭", "화면 맨 위는 상태바까지 남색(navyDeep)이에요. 제목 22/800 흰색, 아래 줄 13 onNavySub. 양옆 버튼은 40px 동그라미예요.",
        ex("", '<div class="hdr-demo">' + header("분석 리포트", "내 차 사고 · 11월 24일", True, f'<span class="hdr-circle">{ic("dots", 18)}</span>') + '<div class="tabs"><span class="on">요약</span><span>근거</span><span>법규·판례</span></div></div>', cls="nopad")),
    sec("FloatingTabBar", "화면 아래에 떠 있는 남색 알약이에요. 칸 62×54, 아이콘 22 + 글자 12. 선택된 칸은 흰 동그라미 면에 남색 아이콘, 사고 현장 칸만 아이콘이 신호 빨강이에요.",
        ex("사고 현장 칸은 늘 가운데에 둬요. 여섯 번째 칸을 더하거나 다른 칸 아이콘에 빨강을 쓰지 않아요.", tabbar("home"), canvas=True)),
)

# ───────────────────────── 컴포넌트: 오버레이·피드백
def step(n, title, sub, st):
    mark = {"done": f'<span class="sdot done">{ic("check", 13, "#fff")}</span>', "now": f'<span class="sdot now">{focus(24, "#25437C", "#F04438")}</span>', "todo": f'<span class="sdot todo">{n}</span>'}[st]
    return f'<div class="step {st}">{mark}<div><b>{title}</b>{"<p>" + sub + "</p>" if sub else ""}</div>{"<em>0:25</em>" if st == "now" else ""}</div>'


dialog = lambda title, body, confirm, v="emergency", icon=None: (
    f'<div class="dialog"><b>{title}</b><p>{body}</p>{btn(confirm, v, "md", icon)}{btn("취소", "secondary", "md")}</div>')

page("컴포넌트", "확인 창 · 토스트 · 진행 단계 · 빈 상태",
    lead("되돌릴 수 없으면 묻고, 끝났으면 짧게 알리고, 기다릴 때는 살아 있음을 보여 줘요."),
    sec("ConfirmDialog", "모서리 24, 안쪽 20. 제목은 질문으로(21/800), 본문은 일어나는 일(15), 버튼 이름은 그 행동이에요. 되돌릴 수 없으면 빨간 버튼, 아니면 남색 버튼.",
        '<div class="grid2">' +
        ex("되돌릴 수 없음", dialog("분석 3건을 지울까요?", "분석과 영상 파일을 지워요. 되돌릴 수 없어요.", "3건 삭제", icon="trash"), cls="scrim") +
        ex("긴급 전화", dialog("112 경찰에 전화할까요?", "누르면 전화 앱이 112 번호로 열려요.", "112에 전화 걸기", icon="alert"), cls="scrim") +
        '</div>'),
    sec("토스트", "확인을 누를 필요가 없는 짧은 알림. 화면 아래(고정 버튼 위)에 2초 떴다 사라져요. 남색 알약에 초록 체크예요.",
        ex("", f'<span class="toast">{ic("check", 16, "#32D583")}사진을 저장했어요</span>', canvas=True)),
    sec("진행 단계 (StepList)", "분석은 몇 분 걸려요. 지금 단계에는 포착점 링이 돌고, 그 단계에서 몇 초째인지 보여요. 끝난 단계는 초록 체크예요.",
        '<div class="grid2">' +
        ex("", '<div class="col" style="width:100%">' + step(1, "영상 확인", "", "done") + step(2, "장면 나누기", "", "done") + step(3, "차량·신호 찾기", "신호등과 차선을 확인하고 있어요", "now") + step(4, "충돌 시점 찾기", "", "todo") + '</div>') +
        ex("진행 막대와 안내", '<div class="col gap12" style="width:100%"><div class="row" style="justify-content:space-between;width:100%"><b style="color:#25437C;font-size:13px">3/6 단계</b><span class="cap">경과 0:25</span></div><div class="pbar"><i style="width:46%"></i></div><div class="note ok">' + ic("check", 16, "#067647") + '<span>화면을 닫아도 분석은 계속돼요. 끝나면 내 분석에서 볼 수 있어요.</span></div></div>') +
        '</div>'),
    sec("빈 상태와 오류", "빈 화면은 다음에 할 일 하나를 알려 줘요. 오류는 무슨 일인지와 어떻게 하면 되는지를 함께 말해요.",
        '<div class="grid2">' +
        ex("빈 상태", f'<div class="empty"><span class="e-ic">{ic("video", 26, "#25437C")}</span><b>아직 분석이 없어요</b><p>사고 앞뒤가 담긴 2분 이하 영상을 올려 보세요.</p>{btn("영상 올리기", "primary", "md", "upload")}</div>') +
        ex("실패 안내", f'<div class="col gap12" style="width:100%"><div class="note bad">{ic("alert", 16, "#B42318")}<div><b>영상이 너무 길어요</b><span>2분 이하로 잘라서 다시 올려 주세요.</span></div></div>{btn("영상 다시 올리기", "secondary", "md", "upload")}</div>') +
        '</div>'),
)

# ───────────────────────── 패턴
home = (
    '<div class="scr">'
    '<div class="row" style="justify-content:space-between;padding:6px 0 2px"><img src="assets/wordmark-navy.png" style="height:22px"><span class="circle-btn">' + ic("bell", 20, "#162A58") + '<i class="badge-dot"></i></span></div>'
    '<div class="strip"><div><em>최근 분석 · 11월 24일</em><b>신호 없는 교차로 측면 충돌</b></div><div class="ar-r"><small>내 과실</small><b>20~30%</b></div></div>'
    '<div class="hero"><span class="hero-ic">' + focus(54) + '</span><b>사고 영상,<br>바로 분석해요</b><p>과실 범위와 근거 장면을 알려 드려요</p>' + btn("갤러리에서 영상 고르기", "onDark", "", "image", 'style="align-self:stretch"') + '</div>'
    '<div class="scene-cta"><span class="ar-ic bad">' + ic("alert", 22) + '</span><div><b>사고 현장 모드</b><p>지금 사고가 났다면 여기부터</p></div>' + ic("chev", 18, "#B42318") + '</div>'
    '</div>' + tabbar("home"))

upload = (
    header("영상 분석하기", "과실 범위와 근거 장면을 알려 드려요") +
    '<div class="scr">'
    '<div class="stitle"><span class="sdot done">' + ic("check", 13, "#fff") + '</span><b>영상 고르기</b></div>'
    '<div class="vid"><span class="vplay">' + ic("play", 18, "#fff") + '</span><em>0:23 · 48MB</em></div>'
    '<div class="stitle"><span class="sdot done">' + ic("check", 13, "#fff") + '</span><b>확인하고 동의하기</b></div>'
    '<div class="consent on"><span>위 내용을 확인했고 영상 분석에 동의합니다.</span><i class="sw on"></i></div>'
    '<div class="stitle"><span class="sdot todo n">3</span><b>올리고 분석 시작</b></div>'
    + btn("올리고 분석 시작", "primary", "", "upload", 'style="align-self:stretch"') +
    '</div>' + tabbar("video"))

progress = (
    header("영상을 분석하고 있어요", "11월 24일", True) +
    '<div class="scr">'
    '<div class="ucard"><div class="row" style="justify-content:space-between"><b style="color:#25437C;font-size:13px">3/6 단계</b><span class="cap">경과 0:25</span></div><b class="h20">신호등과 차선을<br>확인하고 있어요</b><div class="pbar"><i style="width:46%"></i></div></div>'
    '<div class="note ok">' + ic("check", 16, "#067647") + '<span>화면을 닫아도 분석은 계속돼요.</span></div>'
    '<div class="ucard"><b class="h17">진행 단계</b>' + step(1, "영상 확인", "", "done") + step(2, "장면 나누기", "", "done") + step(3, "차량·신호 찾기", "", "now") + step(4, "충돌 시점 찾기", "", "todo") + step(5, "과실 판단", "", "todo") + '</div>'
    '</div>')

report = (
    header("분석 리포트", "내 차 사고 · 11월 24일", True, f'<span class="hdr-circle">{ic("dots", 18)}</span>') +
    '<div class="tabs"><span class="on">요약</span><span>근거</span><span>법규·판례</span></div>'
    '<div class="scr">'
    '<div class="ucard navy"><span class="cap" style="color:#A9BBE0">내 과실 범위</span><p class="num" style="color:#fff">20~30<small>%</small></p>'
    '<div class="gauge dark">' + "".join(f'<i class="{"on" if i == 2 else ""}"></i>' for i in range(10)) + '</div>'
    '<p class="body15" style="color:#A9BBE0">신호 없는 교차로 측면 충돌. 상대 차가 먼저 들어온 것으로 보여요.</p></div>'
    '<div class="ucard"><div class="row" style="justify-content:space-between"><b class="h17">근거 장면</b><span class="link">모두 보기</span></div>'
    '<div class="scrub"><i class="played"></i><span class="mark" style="left:62%">' + focus(20, "#fff", "#F04438", "#162A58") + '</span></div>'
    '<div class="row gap8"><span class="chip navy">0:11 진입</span><span class="chip bad">0:14 충돌</span></div></div>'
    '<div class="note">' + ic("alert", 16, "#475467") + '<span>영상 기반 AI 추정이며 법적 판단이 아니에요.</span></div>'
    '</div>')

scene = (
    header("사고 현장 모드", "로그인·인터넷 없이 쓸 수 있어요") +
    '<div class="scr">'
    '<div class="ucard navy q"><div class="row" style="justify-content:space-between"><span class="hdr-circle sm">' + ic("back", 16) + '</span><span style="color:#fff;font-size:14px;font-weight:600">2 / 5</span></div>'
    '<div class="pbar dark"><i style="width:40%"></i></div><b class="h24" style="color:#fff">다친 사람이 있나요?</b>'
    '<div class="opt"><span class="ar-ic bad">' + ic("alert", 20) + '</span><div><b>다친 사람이 있어요</b><p>119 안내부터 보여 드려요</p></div>' + ic("chev", 16, "#98A2B3") + '</div>'
    '<div class="opt"><span class="ar-ic">' + ic("check", 20) + '</span><div><b>다친 사람은 없어요</b><p>사진과 연락처부터 챙겨요</p></div>' + ic("chev", 16, "#98A2B3") + '</div></div>'
    '<b class="h17">현장 도구</b>'
    '<div class="tiles"><div class="tile dark"><span>' + ic("camera", 20, "#fff") + '</span><b>현장 사진 촬영</b><p>시각·위치가 함께 남아요</p></div><div class="tile"><span>' + ic("phone", 20, "#25437C") + '</span><b>보험사 전화</b><p>1588-2504</p></div></div>'
    '</div>'
    '<div class="emer">' + btn("112 경찰 신고", "emergency", "md", "alert", 'style="flex:1"') + btn("119 구급·소방", "emergency", "md", "phone", 'style="flex:1"') + '</div>'
    + tabbar("alert"))

analyses = (
    header("2개 선택됨", "지울 분석을 눌러 고르세요") +
    '<div class="tabs"><span class="on">전체</span><span>완료</span></div>'
    '<div class="scr">' +
    arow("영상을 분석하고 있어요", "분석 중", "run", "방금", sel=False).replace('class="arow"', 'class="arow dim"') +
    arow("신호 없는 교차로 측면 충돌", "분석 완료", "ok", "11월 24일", "20~30%", sel=True) +
    arow("주차장 후진 접촉", "분석 완료", "ok", "11월 18일", "60~70%", sel=True) +
    arow("분석을 끝내지 못했어요", "분석 실패", "bad", "11월 12일", sel=False) +
    '</div>'
    '<div class="emer">' + btn("취소", "secondary", "md", None, 'style="flex:1"') + btn("2개 지우기", "emergency", "md", "trash", 'style="flex:2"') + '</div>'
    + tabbar("list"))

page("패턴", "홈 · 영상 분석하기 · 분석 진행",
    lead("영상을 올려 결과를 받기까지의 세 화면이에요.", "화면마다 남색 면은 머리글과 핵심 카드, 빨간 점은 한 곳이에요."),
    '<div class="phones">' + phone("<b>홈</b> 로고, 최근 분석 한 줄(2주 안), 남색 핵심 카드, 사고 현장 모드 진입. 핵심 카드의 포착점이 이 화면의 유일한 빨간 점이에요.", home) +
    phone("<b>영상 분석하기</b> 번호 단계 셋. 끝난 단계는 초록 체크, 남은 단계는 남색 번호. 결론 버튼은 맨 아래 하나.", upload, "dark") +
    phone("<b>분석 진행</b> 지금 하는 일을 제목으로, 지금 단계에 포착점 링. 기다리지 않아도 된다는 안내를 진행 카드 바로 아래에.", progress, "dark") + '</div>',
    sec("구성 기준", "",
        spec(["자리", "규칙"], [
            ["화면 여백", "좌우 16, 위 12, 부품 사이 12. 하단 메뉴가 가리는 높이(86 + 안전 영역)만큼 아래를 비워요"],
            ["머리글", "홈만 흰 바탕에 로고. 나머지 화면은 남색 머리글(제목 + 한 줄 설명)"],
            ["핵심 카드", "남색 카드는 화면에 하나. 그 안의 버튼은 onDark"],
            ["결론 버튼", "화면 맨 아래 하나. 꺼져 있으면 바로 위에 이유 한 줄"],
        ], ["20%", "80%"])),
)

page("패턴", "리포트 · 사고 현장 모드 · 내 분석",
    lead("결과를 읽는 화면과 급할 때 쓰는 화면이에요.", "리포트는 과실 범위가 맨 위, 사고 현장 모드는 112·119가 맨 아래에 늘 있어요."),
    '<div class="phones">' + phone("<b>리포트</b> 남색 요약 카드에 내 과실 범위와 10칸 막대. 근거 영상 재생 막대의 충돌 시점에 포착점. 맨 아래에 AI 추정 안내.", report, "dark") +
    phone("<b>사고 현장 모드</b> 남색 질문 카드에 큰 선택지(64px 이상). 112·119는 아래에 고정되고 확인 창을 거쳐요. 로그인 없이 열려요.", scene, "dark") +
    phone("<b>내 분석 · 고르는 중</b> 고른 행은 남색 테두리와 연한 남색 면. 분석 중인 행은 흐리게, 고를 수 없어요. 아래에 취소와 빨간 '2개 지우기'.", analyses, "dark") + '</div>',
    sec("구성 기준", "",
        spec(["화면", "규칙"], [
            ["리포트", "순서: 내 과실 범위 → 근거 장면 → 지금 먼저 할 일 → 법규·판례. 분석이 끝나기 전에는 ⋯ 메뉴를 숨겨요"],
            ["사고 현장 모드", "질문은 한 화면에 하나, 선택지는 네 개까지. 빨강은 아래 고정 112·119와 '다친 사람' 선택지뿐. 설명 글자 15px 이상"],
            ["내 분석", "진행 중인 분석은 목록 맨 위. 여러 개 지우기는 머리글 ⋯ → 선택 → 아래 막대 → 확인 창 순서"],
        ], ["20%", "80%"])),
)

# ───────────────────────── 가이드라인
page("가이드라인", "접근성",
    lead("사고 직후의 사람도, 저시력 사용자도, 화면 낭독기 사용자도 같은 일을 할 수 있어야 해요."),
    sec("대비", "",
        spec(["대상", "기준", "이 시스템에서"], [
            ["본문 글자", "4.5:1 이상", "text 17.75 · textSub 7.69 · textMuted 4.97 (흰 바탕)"],
            ["남색 면 위 글자", "4.5:1 이상", "white 13.94 · onNavySub 7.22 (navyDeep 위)"],
            ["빨간 글자", "4.5:1 이상", "signalText 4.83 (흰 바탕). signal(#F04438)은 3.76이라 글자 금지"],
            ["아이콘·경계·점", "3:1 이상", "signal 점은 흰 바탕 3.76, 남색 위에서는 흰 링(9.67)으로 둘러쌈"],
        ], ["24%", "18%", "58%"])),
    sec("누르기", "",
        bullets([
            "누를 수 있는 것은 48×48px 이상. 작게 보이는 글자 버튼('이전 질문', '탈퇴하기')은 hitSlop으로 채워요.",
            "긴급 버튼과 결론 버튼은 화면 아래 엄지 닿는 곳에. 오른쪽 위에는 되돌릴 수 있는 것만 둬요.",
            "길게 누르기·밀기처럼 숨은 동작만으로 되는 일은 두지 않아요. 같은 일을 메뉴로도 할 수 있어야 해요.",
        ])),
    sec("화면 낭독기", "",
        bullets([
            "아이콘만 있는 버튼에는 accessibilityLabel('더 보기', '뒤로'). 장식 아이콘은 읽지 않게 해요.",
            "목록 행은 '제목, 상태, 내 과실 20~30%, 날짜'를 한 번에 읽어요.",
            "선택·켜짐·펼침은 accessibilityState로 알려요(checked, selected, expanded, disabled).",
            "토스트와 진행 문구는 accessibilityLiveRegion='polite'로 읽어 줘요.",
        ])),
    sec("색과 움직임", "",
        dodont([
            "상태는 색 + 글자 + 아이콘 모양으로 함께 전하기.",
            "'동작 줄이기'가 켜져 있으면 회전·반짝임 끄기.",
        ], [
            "빨간 점만으로 '실패'를 알리기.",
            "3초 넘게 저절로 사라지는 중요한 안내.",
        ])),
)

page("가이드라인", "UX 라이팅",
    lead("놀란 사람에게 말하듯, 짧고 분명하게, 해요체로 써요."),
    sec("원칙", "",
        principles([
            ("check", "해요체로 통일", "'~습니다' 대신 '~어요'. 버튼과 메뉴는 명사나 '~하기'로 끝내요."),
            ("search", "무슨 일이 일어나는지 말해요", "'확인' 대신 '3건 삭제'. '오류' 대신 '영상이 너무 길어요'."),
            ("thumb", "다음에 할 일을 함께", "문제만 말하지 않고 해결을 붙여요: '2분 이하로 잘라서 다시 올려 주세요.'"),
            ("alert", "단정하지 않아요", "과실과 부상은 '~로 보여요', '가능성 있음'. 법적 판단처럼 들리는 말을 피해요."),
        ])),
    sec("바꿔 쓰기", "",
        spec(["이렇게 쓰지 않아요", "이렇게 써요", "이유"], [
            ["분석을 끝내지 못했습니다", "분석을 끝내지 못했어요", "해요체"],
            ["분석 삭제 / 확인", "분석을 지울까요? / 삭제", "제목은 질문, 버튼은 행동"],
            ["레포트", "리포트", "표기 통일"],
            ["과실 비율 25%", "내 과실 범위 20~30%", "범위로 보여 주기"],
            ["다친 사람 있음 (없다고 답했을 때)", "부상 가능성 있음", "답과 어긋나지 않게"],
            ["전화 연결", "112에 전화 걸기", "누르면 일어나는 일"],
            ["업로드 실패 (E413)", "영상이 너무 커요. 200MB 이하로 올려 주세요", "쉬운 말 + 다음 행동"],
        ], ["34%", "38%", "28%"])),
    sec("용어", "",
        spec(["용어", "뜻", "쓰지 않는 말"], [
            ["분석", "영상 한 개를 AI가 살펴본 결과 한 건", "건, 케이스, 요청"],
            ["리포트", "분석이 끝난 뒤 보는 결과 화면과 PDF", "레포트, 보고서"],
            ["내 과실 범위", "AI가 추정한 내 쪽 과실의 최소~최대", "과실 비율, 책임 %"],
            ["근거 장면", "판단의 이유가 된 영상의 시각", "증거, 하이라이트"],
            ["사고 현장 모드", "사고 난 자리에서 쓰는 안내(하단 메뉴는 '사고 현장')", "긴급 모드, SOS"],
            ["DashPi", "AIGO의 블랙박스 기기 이름", "대시파이, 기기"],
        ], ["22%", "48%", "30%"])),
)

# ───────────────────────── 부록
page("가이드라인", "부록 · 토큰 표",
    lead("지금 <span class='mono'>theme.ts</span>(v0.3.8)에서 이 문서의 값으로 옮기는 표예요.", "이름을 그대로 두고 값만 바꾸면 되는 것과, 쓰임을 옮겨야 하는 것을 나눴어요."),
    sec("색", "",
        spec(["지금 토큰 · 값", "", "새 토큰 · 값", "옮기는 법"], [
            ["ink <span class='sw-i' style='background:#1A2B4C'></span> #1A2B4C", "→", "navyDeep <span class='sw-i' style='background:#162A58'></span> #162A58", "값만 바꿈. 머리글·핵심 카드·하단 메뉴"],
            ["brand <span class='sw-i' style='background:#3A64C4'></span> #3A64C4", "→", "navy <span class='sw-i' style='background:#25437C'></span> #25437C", "기본 버튼은 이미 ink라, 링크·선택에만 남음"],
            ["mintDeep <span class='sw-i' style='background:#0B7A4D'></span> #0B7A4D", "→", "navy <span class='sw-i' style='background:#25437C'></span> #25437C", "진행 막대·링크·번호·켜진 스위치"],
            ["mintSoft <span class='sw-i' style='background:#E3F8EE'></span> #E3F8EE", "→", "navySoft <span class='sw-i' style='background:#E9EEF8'></span> #E9EEF8", "선택된 행, 아이콘 바탕"],
            ["mint <span class='sw-i' style='background:#3FCF8E'></span> #3FCF8E", "→", "white <span class='sw-i' style='background:#fff;border:1px solid #D0D5DD'></span> / success", "남색 위 포인트는 흰색, 완료 체크만 초록"],
            ["(끝난 단계 체크)", "→", "success <span class='sw-i' style='background:#067647'></span> #067647 · successSoft #ECFDF3", "'완료' 상태에만"],
            ["danger <span class='sw-i' style='background:#E54D2E'></span> #E54D2E", "→", "signal <span class='sw-i' style='background:#F04438'></span> #F04438", "점·면·아이콘"],
            ["danger600 <span class='sw-i' style='background:#CA3214'></span> #CA3214", "→", "signalText <span class='sw-i' style='background:#D92D20'></span> #D92D20", "빨간 글자, 긴급 버튼 면"],
            ["danger300 <span class='sw-i' style='background:#FFF0EE'></span> #FFF0EE", "→", "signalSoft <span class='sw-i' style='background:#FEF3F2'></span> #FEF3F2", "오류 안내 면"],
            ["sceneIcon <span class='sw-i' style='background:#FF7A5C'></span> #FF7A5C", "→", "signal <span class='sw-i' style='background:#F04438'></span> #F04438", "하단 메뉴 사고 현장 아이콘"],
            ["brand400 <span class='sw-i' style='background:#9DB4E6'></span> #9DB4E6", "→", "onNavySub <span class='sw-i' style='background:#A9BBE0'></span> #A9BBE0", "남색 면 위 보조 글자"],
            ["bg <span class='sw-i' style='background:#F3F5F8'></span> #F3F5F8", "→", "bg <span class='sw-i' style='background:#F4F6FB'></span> #F4F6FB", "값만 바꿈"],
            ["line <span class='sw-i' style='background:#E6E9EF'></span> #E6E9EF", "→", "line <span class='sw-i' style='background:#E4E7EC'></span> #E4E7EC", "값만 바꿈"],
            ["gray12 · gray11 · gray9", "→", "text #101828 · textSub #475467 · textMuted #667085", "gray9(#8D8D8D)는 대비 3.3:1이라 글자에서 뺌"],
            ["warning600 · warning300", "→", "warnText #B54708 · warnSoft #FFFAEB", "값만 바꿈"],
        ], ["29%", "3%", "33%", "35%"])),
    sec("그대로 두는 것", "",
        spec(["토큰", "값", "비고"], [
            ["space", "<span class='mono'>4 · 8 · 12 · 16 · 20 · 24 · 32</span>", "그대로"],
            ["radius", "<span class='mono'>icon 12 · input 14 · row 16 · video 20 · card 24 · pill 999</span>", "그대로"],
            ["type", "<span class='mono'>display 34 · title 24 · headline 17 · body 15 · caption 13</span>", "label 13 → 15, micro 11.5 → 12"],
            ["tabBarSpace", "<span class='mono'>86</span>", "칸 54 + 위 14 + 아래 18"],
        ], ["18%", "56%", "26%"])),
    '<p class="muted" style="margin-top:6px">색을 바꾸면 ADR 0026~0042(남색·민트)의 결정을 새 로고 기준으로 고치는 것이므로, 적용할 때 새 ADR을 한 건 남겨요.</p>',
)

# ───────────────────────── 조립
CSS = open("style.css").read()
toc = "".join(f'<li><span>{g}</span><b>{t}</b><em>{i + 2:02d}</em></li>' for i, (g, t, _) in enumerate(pages))
cover = f'''<div class="page cover brandbg"><div class="cover-top"><span>디자인 시스템</span><span>v1.0 · 2026-11-25</span></div>
<div class="cover-mid">{WM_W}<p>사고 영상 AI 분석 앱 AIGO의 화면을<br>같은 기준으로 만들기 위한 로고 · 토큰 · 컴포넌트 · 패턴</p></div>
<ol class="toc">{toc}</ol></div>'''
out = cover
for i, (g, t, body) in enumerate(pages):
    tabs = "".join(f'<span class="{"on" if x == g else ""}">{x}</span>' for x in GROUPS)
    out += f'''<div class="page"><header class="top"><img src="assets/wordmark-navy.png"><span class="top-sub">디자인 시스템</span><nav>{tabs}</nav><span class="top-v">v1.0</span></header>
<main><h1>{t}</h1>{body}</main><footer><span>AIGO 디자인 시스템 · {g}</span><span>{i + 2:02d}</span></footer></div>'''
open("index.html", "w").write(f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>AIGO 디자인 시스템 v1.0</title><style>{CSS}</style><body>{out}</body></html>')
print(len(pages) + 1, "pages")
