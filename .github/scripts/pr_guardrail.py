"""PR 가드레일 (ADR 0001, 0003).

관리자(jcmaker)가 아닌 사람의 PR에서 확인한다.
1. apps/api/ 와 가드레일 파일(.github/, AGENTS.md, CLAUDE.md, .gitleaks.toml)을 바꾸지 않았다.
2. PR 본문의 배경(변경 사유), 할 일, 한 일(작업 내용), 검증, 작업자 칸이 비어 있지 않다.
3. docs/adr/ 에 ADR 파일을 하나 이상 추가했다.

판넬 PR(바뀐 파일이 모두 panel/ 아래)은 관리자 PR도 확인한다(ADR 0048).
- docs/adr/ 대신 panel/adr/ 에 ADR을 추가하고, 그 ADR의 레퍼런스, 넣기로 한 내용, 근거와 이유 칸을 구체적으로 채웠다.

입력은 환경 변수로 받는다: PR_AUTHOR, PR_BODY, CHANGED_FILES(줄바꿈 구분, "상태\t경로", 상태는 GitHub API 값 added/modified/removed/renamed),
PANEL_ADR_DIR(판넬 PR에서 새로 추가된 panel/adr/ 파일 내용을 받아 둔 폴더. 파일 이름은 원래 이름).
"""
import os
import re
import sys

OWNER = "jcmaker"
REQUIRED = ["배경", "할 일", "한 일", "검증", "작업자"]
GUARDED = (".github/", "AGENTS.md", "CLAUDE.md", ".gitleaks.toml")
PANEL_REQUIRED = ["레퍼런스", "넣기로 한 내용", "근거와 이유"]
PANEL_ADR = re.compile(r"panel/adr/\d{4}-[^/]+\.md")
VAGUE = {"그냥", "몰라요", "모름", "없음", "없어요", "예뻐서", "알아서", "-", "."}


def section(body: str, title: str) -> str:
    # "## 제목" 또는 "## 제목 (설명)" 다음부터 다음 "## " 전까지. HTML 주석은 빼고 본다.
    m = re.search(rf"^##\s*{re.escape(title)}(?:\s*\([^)\n]*\))?\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S)
    if not m:
        return ""
    return re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S).strip()


def is_panel(changed: list[tuple[str, str]]) -> bool:
    return bool(changed) and all(p.startswith("panel/") for _, p in changed)


def panel_adrs(changed: list[tuple[str, str]]) -> list[str]:
    return [p for s, p in changed if s in ("added", "renamed") and PANEL_ADR.fullmatch(p)
            and not p.endswith("0000-template.md")]


def check_panel(changed: list[tuple[str, str]], texts: dict[str, str]) -> list[str]:
    adrs = panel_adrs(changed)
    if not adrs:
        return ["판넬 PR은 panel/adr/ 에 ADR 파일을 하나 추가해야 합니다. 양식: panel/adr/0000-template.md (ADR 0048)"]
    errors = []
    for p in adrs:
        for title in PANEL_REQUIRED:
            text = section(texts.get(p.rsplit("/", 1)[-1], ""), title)
            if len(text) < 10 or text.strip(" .!~") in VAGUE:
                errors.append(f"{p}의 '{title}' 칸이 비었거나 너무 짧습니다. 작업자에게 무엇을 참고했고 무엇을 왜 넣기로 했는지 다시 물어 구체적으로 적어 주세요(ADR 0048).")
    return errors


def check(author: str, body: str, changed: list[tuple[str, str]], panel_texts: dict[str, str] | None = None) -> list[str]:
    panel = is_panel(changed)
    errors = check_panel(changed, panel_texts or {}) if panel else []
    if author == OWNER:
        return errors
    api = [p for _, p in changed if p.startswith("apps/api/")]
    if api:
        errors.append(
            "백엔드(apps/api)는 조준형(jcmaker)만 고칠 수 있습니다(ADR 0003). 이 파일들의 변경을 빼 주세요: "
            + ", ".join(api[:10]))
    guarded = [p for _, p in changed if p.startswith(GUARDED)]
    if guarded:
        errors.append("가드레일 파일(.github/, AGENTS.md, CLAUDE.md, .gitleaks.toml)은 조준형(jcmaker)만 고칠 수 있습니다: " + ", ".join(guarded[:10]))
    for title in REQUIRED:
        if not section(body, title):
            errors.append(f"PR 본문의 '{title}' 칸이 비어 있습니다. 조준형(jcmaker)이 작업 내용, 변경 사유, 작업자를 남기라고 했습니다. 쓰는 법: CONTRIBUTING.md의 'PR 쓰는 법'")
    if panel:
        return errors
    added_adr = [p for s, p in changed if s in ("added", "renamed") and re.fullmatch(r"docs/adr/\d{4}-[^/]+\.md", p)
                 and not p.endswith("0000-template.md")]
    if not added_adr:
        errors.append("docs/adr/ 에 ADR 파일을 하나 추가해 주세요. 양식: docs/adr/0000-template.md (ADR 0001)")
    return errors


def main() -> int:
    changed = [tuple(line.split("\t", 1)) for line in os.environ.get("CHANGED_FILES", "").splitlines() if "\t" in line]
    d = os.environ.get("PANEL_ADR_DIR", "")
    texts = {f: open(os.path.join(d, f), encoding="utf-8").read() for f in os.listdir(d)} if d and os.path.isdir(d) else {}
    errors = check(os.environ.get("PR_AUTHOR", ""), os.environ.get("PR_BODY", ""), changed, texts)
    for e in errors:
        print(f"::error::{e}")
    if not errors:
        print("PR 가드레일 통과")
    return 1 if errors else 0


def _selftest() -> None:
    ok_body = ("## 배경 (변경 사유)\n오타 지적\n## 할 일\n오타 없음\n## 한 일 (작업 내용)\n문구 수정\n"
               "## 검증\nCI 통과\n## 작업자\n홍길동 (gildong)\n## ADR\n")
    adr = [("added", "docs/adr/0005-x.md"), ("modified", "apps/web/a.tsx")]
    assert check("jcmaker", "", [("modified", "apps/api/x.py")]) == []
    assert check("gildong", ok_body, adr) == []
    assert len(check("gildong", ok_body, adr + [("modified", "apps/api/app/main.py")])) == 1
    empty = "## 배경 (변경 사유)\n<!-- 설명 -->\n\n## 할 일\n\n## 한 일 (작업 내용)\n\n## 검증\n<!-- x -->\n## 작업자\n"
    assert len(check("gildong", empty, adr)) == 5
    assert len(check("gildong", "", adr)) == 5
    assert len(check("gildong", ok_body, [("modified", "docs/adr/0001-record-decisions.md")])) == 1
    assert len(check("gildong", ok_body, [("added", "docs/adr/0000-template.md")])) == 1
    assert len(check("gildong", ok_body, adr + [("modified", ".github/scripts/pr_guardrail.py"), ("modified", "AGENTS.md")])) == 1
    # 판넬 PR: panel/adr ADR의 세 칸을 관리자 PR까지 확인한다. docs/adr ADR은 요구하지 않는다.
    good = ("## 레퍼런스\nMIT CommLab #evenbetterposter 예시\n## 넣기로 한 내용\n핵심 영역에 단말기 실물 사진을 크게 넣는다\n"
            "## 근거와 이유\n핵심 문장만 있으면 광고처럼 보여서 증거 사진이 필요함(요청: 조준형)\n")
    pnl = [("added", "panel/adr/0001-photo.md"), ("modified", "panel/v6/panel.html")]
    assert check("gildong", ok_body, pnl, {"0001-photo.md": good}) == []
    assert check("jcmaker", "", pnl, {"0001-photo.md": good}) == []
    assert len(check("jcmaker", "", [("modified", "panel/v6/panel.html")])) == 1
    vague = "## 레퍼런스\n그냥\n## 넣기로 한 내용\n<!-- x -->\n## 근거와 이유\n몰라요\n"
    assert len(check("jcmaker", "", pnl, {"0001-photo.md": vague})) == 3
    assert len(check("gildong", "", pnl, {"0001-photo.md": good})) == 5
    assert not is_panel(pnl + [("modified", "apps/web/a.tsx")])


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        _selftest()
        print("selftest ok")
        sys.exit(0)
    sys.exit(main())
