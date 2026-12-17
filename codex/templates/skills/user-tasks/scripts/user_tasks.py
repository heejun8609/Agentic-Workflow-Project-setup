#!/usr/bin/env python3
"""사용자 할 일(USER_TASKS.md)과 PLAN.md의 `[사용자]` 줄을 읽어 보여 주고 검사한다.
표준 라이브러리만 쓴다 (Python 3.9 이상).

  python3 user_tasks.py list    [--file USER_TASKS.md] [--plan PLAN.md] [--today YYYY-MM-DD] [--summary]
  python3 user_tasks.py check   [--file ...] [--plan ...] [--requests 관리표.md] [--today ...]
  python3 user_tasks.py next-id [--file ...]

USER_TASKS.md 형식
  머리말에 '다음 번호: H-NN' 한 줄
  첫 열이 'ID'이고 '할 일'·'기한' 열이 있는 표 (행 하나가 할 일 하나, ID는 H-NN)
  '유형'·'연결'·'끝나면 AI가 할 일' 열은 있으면 읽음
PLAN.md 형식
  항목은 맨 앞 '- [ ]', '- [~]', '- [!]' 줄. 첫 하위 줄이 '- [사용자] H-03, H-04' 또는 '- [사용자] 없음'

check 판정
  FAIL  할 일 ID 형식이 틀림, 같은 ID가 두 번, ID가 '다음 번호'보다 크거나 같음
  FAIL  PLAN `[사용자]` 줄의 번호가 USER_TASKS에 없음
  FAIL  PLAN `[사용자]` 줄에 번호도 '없음'도 없음 (글을 USER_TASKS로 옮기지 않음)
  FAIL  (--requests) 관리표 1절의 '초안' 묶음에 맞는 발송 할 일이 없음, 발송 할 일의 묶음이 '초안'이 아님
  WARN  PLAN 항목에 `[사용자]` 첫 하위 줄이 없음 (구분 없음)
  WARN  연결에 PLAN이 있는데 그 번호를 적은 PLAN 항목이 없음
  WARN  기한 경과
종료 코드: FAIL이 있으면 1
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

TASK_ID = re.compile(r"^H-(\d{2,})$")
TASK_REF = re.compile(r"\bH-(\d{2,})\b")
NEXT_RE = re.compile(r"다음 번호:\s*`?H-(\d{2,})`?")
DATE_RE = re.compile(r"(\d{4})-(\d{1,2})-(\d{1,2})|(\d{1,2})/(\d{1,2})")
ITEM_RE = re.compile(r"^- \[( |~|!)\] (.*)")
BUNDLE_ID = re.compile(r"^([A-Za-z]{1,4}-?\d+)")
STATE_RE = re.compile(r"^(초안|발송|보류|일부 회신|회신|해소)")


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    if cells and cells[0] == "":
        cells = cells[1:]
    if cells and cells[-1] == "":
        cells = cells[:-1]
    return [c.strip().replace("\\|", "|") for c in cells]


def is_rule(cells):
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c) for c in cells)


def tables(text):
    lines = text.splitlines()
    out, h2, i = [], "", 0
    while i < len(lines):
        m = re.match(r"^##\s+(.*)", lines[i])
        if m:
            h2 = m.group(1).strip()
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and is_rule(split_row(lines[i + 1])):
            header, rows, j = split_row(lines[i]), [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, split_row(lines[j])))
                j += 1
            out.append((h2, header, rows))
            i = j
            continue
        i += 1
    return out


def parse_date(text, today):
    m = DATE_RE.search(text or "")
    if not m:
        return None
    try:
        if m.group(1):
            return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        month, day = int(m.group(4)), int(m.group(5))
        cands = []
        for y in (today.year - 1, today.year, today.year + 1):
            try:
                cands.append(dt.date(y, month, day))
            except ValueError:
                pass
        return min(cands, key=lambda d: abs((d - today).days)) if cands else None
    except ValueError:
        return None


def read_tasks(path, today):
    text = Path(path).read_text(encoding="utf-8")
    nm = NEXT_RE.search(text)
    next_no = int(nm.group(1)) if nm else None
    tasks = []
    for _h2, header, rows in tables(text):
        if not header or header[0] != "ID" or "할 일" not in header or "기한" not in header:
            continue
        idx = {name: header.index(name) for name in header}
        for lineno, cells in rows:
            cells = cells + [""] * (len(header) - len(cells))
            get = lambda n: cells[idx[n]] if n in idx else ""  # noqa: E731
            tasks.append({
                "id": cells[0],
                "line": lineno,
                "task": get("할 일"),
                "kind": get("유형"),
                "due": get("기한"),
                "due_date": parse_date(get("기한"), today),
                "link": get("연결"),
                "after": get("끝나면 AI가 할 일"),
            })
    return tasks, next_no


def read_plan(path):
    """PLAN 항목과 첫 하위 줄의 `[사용자]` 번호를 읽는다."""
    items, prio, cur = [], "", None
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        h = re.match(r"^##\s+(\S+)", line)
        if h:
            prio = h.group(1)
            cur = None
            continue
        m = ITEM_RE.match(line)
        if m:
            title = re.split(r" — |\s\(", m.group(2), maxsplit=1)[0].strip()
            cur = {"line": n, "prio": prio, "state": m.group(1), "title": title[:60], "user": None, "refs": [], "first_sub": None}
            items.append(cur)
            continue
        if cur is not None and cur["first_sub"] is None and re.match(r"^\s+- ", line):
            cur["first_sub"] = n
            s = re.match(r"^\s+- \[사용자\]\s*(.*)", line)
            if s:
                body = s.group(1)
                cur["user"] = body
                cur["refs"] = ["H-" + x for x in TASK_REF.findall(body)]
        elif cur is not None and line.strip() and not line.startswith((" ", "\t")):
            cur = None
    return items


def read_request_bundles(path):
    """관리표 1절(해소 절이 아닌 곳)의 묶음 번호와 상태."""
    out = {}
    for h2, header, rows in tables(Path(path).read_text(encoding="utf-8")):
        if not header or header[0] != "묶음" or "상태" not in header:
            continue
        si = header.index("상태")
        for lineno, cells in rows:
            m = BUNDLE_ID.match(cells[0])
            s = STATE_RE.match(cells[si]) if len(cells) > si else None
            if m:
                out[m.group(1)] = {"state": s.group(1) if s else cells[si], "resolved_zone": "해소" in h2, "line": lineno}
    return out


def bucket(t, today):
    d = t["due_date"]
    if d is None:
        return "날짜 없음"
    if d < today:
        return "기한 지남"
    if d == today:
        return "오늘"
    if (d - today).days <= 7:
        return "7일 안"
    return "그 뒤"


ORDER = ["기한 지남", "오늘", "7일 안", "그 뒤", "날짜 없음"]


def dday(t, today):
    d = t["due_date"]
    if d is None:
        return "-"
    n = (d - today).days
    return "D-day" if n == 0 else (f"D-{n}" if n > 0 else f"D+{-n}")


def do_check(tasks, next_no, items, bundles, today):
    issues = []
    add = lambda lv, where, tid, msg: issues.append({"level": lv, "where": where, "id": tid, "msg": msg})  # noqa: E731
    ids = {}
    for t in tasks:
        m = TASK_ID.match(t["id"])
        if not m:
            add("FAIL", f"USER_TASKS {t['line']}행", t["id"], "ID 형식이 H-NN이 아님")
            continue
        if t["id"] in ids:
            add("FAIL", f"USER_TASKS {t['line']}행", t["id"], f"같은 ID가 {ids[t['id']]}행에도 있음")
        ids[t["id"]] = t["line"]
        if next_no is not None and int(m.group(1)) >= next_no:
            add("FAIL", f"USER_TASKS {t['line']}행", t["id"], f"'다음 번호: H-{next_no:02d}'보다 크거나 같음")
        if not t["task"]:
            add("FAIL", f"USER_TASKS {t['line']}행", t["id"], "할 일 칸이 비어 있음")
        if t["due_date"] is not None and t["due_date"] < today:
            add("WARN", f"USER_TASKS {t['line']}행", t["id"], f"기한 경과: {t['due']}")
    if next_no is None:
        add("WARN", "USER_TASKS 머리말", "-", "'다음 번호: H-NN' 줄이 없음")

    referenced = set()
    for it in items:
        where = f"PLAN {it['line']}행"
        if it["user"] is None:
            add("WARN", where, "-", f"`[사용자]` 첫 하위 줄이 없음 (구분 없음): {it['title']}")
            continue
        referenced.update(it["refs"])
        for r in it["refs"]:
            if r not in ids:
                add("FAIL", where, r, f"USER_TASKS에 없는 번호 (끝났으면 PLAN에서 뺌): {it['title']}")
        if not it["refs"] and not it["user"].startswith("없음"):
            add("FAIL", where, "-", f"`[사용자]` 줄에 번호도 '없음'도 없음 (글을 USER_TASKS로 옮김): {it['title']}")
    for t in tasks:
        if "PLAN" in t["link"] and t["id"] not in referenced:
            add("WARN", f"USER_TASKS {t['line']}행", t["id"], "연결에 PLAN이 있는데 이 번호를 적은 PLAN 항목이 없음")

    if bundles is not None:
        send = [t for t in tasks if "발송" in t["kind"]]
        for bid, b in bundles.items():
            if b["resolved_zone"] or b["state"] != "초안":
                continue
            pat = re.compile(r"(?<![A-Za-z0-9])" + re.escape(bid) + r"(?![0-9])")
            if not any(pat.search(t["link"] + " " + t["task"]) for t in send):
                add("FAIL", f"관리표 {b['line']}행", bid, "'초안' 묶음인데 발송 할 일이 없음 (USER_TASKS에 발송 행 추가)")
        for t in send:
            for bid in re.findall(r"(?<![A-Za-z0-9])([A-Z]{1,4}-?\d+)(?![0-9])", t["link"]):
                if bid.startswith("H-") or bid not in bundles:
                    continue
                if bundles[bid]["state"] != "초안" or bundles[bid]["resolved_zone"]:
                    add("FAIL", f"USER_TASKS {t['line']}행", t["id"], f"발송 할 일의 묶음 {bid}가 '{bundles[bid]['state']}'임 (보냈으면 이 행을 닫음)")
    return issues


def main():
    ap = argparse.ArgumentParser(description="사용자 할 일 보기·검사")
    ap.add_argument("cmd", choices=["list", "check", "next-id"])
    ap.add_argument("--file", default="USER_TASKS.md")
    ap.add_argument("--plan", default="PLAN.md")
    ap.add_argument("--requests", help="요청·회신 관리표 (check에서 발송 할 일 짝 검사)")
    ap.add_argument("--today", help="기준 날짜 YYYY-MM-DD (기본: 오늘)")
    ap.add_argument("--summary", action="store_true", help="list를 한두 줄로")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()

    if not Path(a.file).is_file():
        print(f"사용자 할 일 파일 없음: {a.file}", file=sys.stderr)
        return 2
    tasks, next_no = read_tasks(a.file, today)

    if a.cmd == "next-id":
        used = [int(TASK_ID.match(t["id"]).group(1)) for t in tasks if TASK_ID.match(t["id"])]
        n = max([next_no or 1] + [u + 1 for u in used])
        print(f"H-{n:02d}")
        return 0

    items = read_plan(a.plan) if Path(a.plan).is_file() else []
    waiting = {}
    for it in items:
        for r in it["refs"]:
            waiting.setdefault(r, []).append(it["title"])

    if a.cmd == "list":
        for t in tasks:
            t["bucket"] = bucket(t, today)
            t["dday"] = dday(t, today)
            t["plan"] = waiting.get(t["id"], [])
        tasks.sort(key=lambda t: (ORDER.index(t["bucket"]), t["due_date"] or dt.date.max, t["id"]))
        n_wait = sum(1 for it in items if it["refs"])
        if a.json:
            print(json.dumps([{k: (v.isoformat() if isinstance(v, dt.date) else v) for k, v in t.items()} for t in tasks], ensure_ascii=False, indent=2))
            return 0
        by = {b: [t for t in tasks if t["bucket"] == b] for b in ORDER}
        if a.summary:
            soon = by["기한 지남"] + by["오늘"] + by["7일 안"]
            head = ", ".join(f"{t['id']} {t['due'].split(' ')[0]}" for t in soon[:6])
            print(f"사용자 할 일 ({today.isoformat()}): {len(tasks)}건 — 기한 지남 {len(by['기한 지남'])}, 오늘 {len(by['오늘'])}, 7일 안 {len(by['7일 안'])}, 그 뒤 {len(by['그 뒤'])}, 날짜 없음 {len(by['날짜 없음'])}")
            print(f"가까운 기한: {head or '없음'} / 사용자 일을 기다리는 PLAN 항목 {n_wait}개")
            return 0
        print(f"## 사용자 할 일 ({today.isoformat()} 기준, {len(tasks)}건)\n")
        for b in ORDER:
            if not by[b]:
                continue
            print(f"### {b} ({len(by[b])})\n")
            print("| ID | D | 할 일 | 기한 | 끝나면 AI가 할 일 |\n|---|---|---|---|---|")
            for t in by[b]:
                print(f"| {t['id']} | {t['dday']} | {t['task']} | {t['due']} | {t['after'] or '-'} |")
            print()
        print(f"- 사용자 일을 기다리는 PLAN 항목: {n_wait}개")
        return 0

    bundles = read_request_bundles(a.requests) if a.requests else None
    issues = do_check(tasks, next_no, items, bundles, today)
    n = {lv: sum(1 for i in issues if i["level"] == lv) for lv in ("FAIL", "WARN")}
    verdict = "FAIL" if n["FAIL"] else "PASS"
    if a.json:
        print(json.dumps({"verdict": verdict, "issues": issues}, ensure_ascii=False, indent=2))
    else:
        print(f"## 사용자 할 일 검사 ({today.isoformat()})\n")
        print(f"- 할 일 {len(tasks)}건, PLAN 항목 {len(items)}개 (번호를 적은 항목 {sum(1 for it in items if it['refs'])}개)")
        if bundles is not None:
            print(f"- 관리표 묶음 {len(bundles)}개와 발송 할 일 짝 검사")
        print()
        if issues:
            print("| 수준 | 위치 | ID | 문제 |\n|---|---|---|---|")
            for i in sorted(issues, key=lambda x: ["FAIL", "WARN"].index(x["level"])):
                print(f"| {i['level']} | {i['where']} | {i['id']} | {i['msg']} |")
            print()
        print(f"**판정**: {verdict} (FAIL {n['FAIL']}, WARN {n['WARN']})")
    return 1 if n["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
