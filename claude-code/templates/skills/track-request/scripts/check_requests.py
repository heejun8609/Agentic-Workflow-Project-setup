#!/usr/bin/env python3
"""요청·회신 관리표를 기계적으로 검사한다 (표준 라이브러리만, Python 3.9 이상).

  python3 check_requests.py <관리표.md> [--today YYYY-MM-DD] [--base DIR ...] [--summary | --json]

표는 머리글로 찾는다.
  묶음 표: 첫 열이 '묶음'이고 '메시지'·'상태' 열이 있음
  항목 표: 첫 열이 'ID'이고 '묶음'·'상태' 열이 있음
'## ' 제목에 '해소'가 들어간 절과 그 아래 절을 해소 절로 본다 (예: '## 4. 해소된 항목').

검사
  FAIL  상태 값이 범례(초안·발송·보류·일부 회신·회신·해소)에 없음
  FAIL  보류가 아닌 상태에 날짜 '(M/D)'가 없음
  FAIL  해소 행이 해소 절 밖에 있음, 해소 절에 해소가 아닌 행이 있음
  FAIL  같은 묶음 번호·항목 ID가 두 번 나옴
  FAIL  묶음 상태가 항목 상태 규칙과 다름 (항목이 있는 묶음만)
  WARN  기한이 지났는데 초안·발송 (기한 경과)
  WARN  물을 시점이 지났는데 보류 (시점 경과)
  WARN  메시지 칸의 파일이 없음
  INFO  초안·발송인데 기한에서 날짜를 읽지 못함
종료 코드: FAIL이 있으면 1, 없으면 0
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

STATES = ["초안", "발송", "보류", "일부 회신", "회신", "해소"]
STATE_RE = re.compile(r"^(초안|발송|보류|일부 회신|회신|해소)\s*(?:\((\d{1,2}/\d{1,2})\))?$")
ID_RE = re.compile(r"^([A-Za-z]{1,4}-?\d+)")  # 묶음 번호 (M13, REQ-3)
DATE_RE = re.compile(r"(\d{4})-(\d{1,2})-(\d{1,2})|(\d{1,2})/(\d{1,2})")
PATH_RE = re.compile(r"`([^`]+\.(?:md|txt|eml|docx|xlsx|pptx))`")


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    if cells and cells[0] == "":
        cells = cells[1:]
    if cells and cells[-1] == "":
        cells = cells[:-1]
    return [c.strip().replace("\\|", "|") for c in cells]


def is_rule(cells):
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c) for c in cells)


def parse_tables(text):
    """(제목 경로, 해소 절 여부, 머리글, 행 목록[(행 번호, 칸)]) 목록을 낸다."""
    tables = []
    h2 = ""
    heading = ""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^(#{2,6})\s+(.*)", line)
        if m:
            if len(m.group(1)) == 2:
                h2 = m.group(2).strip()
            heading = m.group(2).strip()
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and is_rule(split_row(lines[i + 1])):
            header = split_row(line)
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, split_row(lines[j])))
                j += 1
            tables.append({"heading": heading, "resolved": "해소" in h2, "header": header, "rows": rows})
            i = j
            continue
        i += 1
    return tables


def parse_date(text, today):
    """칸에서 첫 날짜를 읽는다. M/D는 오늘과 가장 가까운 해로 본다."""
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


def col(header, *names):
    for n in names:
        if n in header:
            return header.index(n)
    return None


def expected_bundle_state(item_states):
    if all(s == "해소" for s in item_states):
        return "해소"
    if all(s in ("회신", "해소") for s in item_states):
        return "회신"
    if any(s in ("일부 회신", "회신", "해소") for s in item_states):
        return "일부 회신"
    return None  # 초안·발송·보류 가운데 묶음의 진행 상태


def check(path, today, bases):
    text = Path(path).read_text(encoding="utf-8")
    issues = []
    bundles, items = [], []
    for t in parse_tables(text):
        h = t["header"]
        if not h:
            continue
        kind = None
        if h[0] == "묶음" and "상태" in h and "메시지" in h:
            kind = "bundle"
        elif h[0] == "ID" and "상태" in h and "묶음" in h:
            kind = "item"
        if not kind:
            continue
        c_state = col(h, "상태")
        c_due = col(h, "회신 기한", "기한")
        c_msg = col(h, "메시지")
        c_bundle = col(h, "묶음")
        for lineno, cells in t["rows"]:
            if len(cells) < len(h):
                cells = cells + [""] * (len(h) - len(cells))
            first = cells[0]
            rid = first
            if kind == "bundle":
                m = ID_RE.match(first)
                rid = m.group(1) if m else first
            rec = {
                "kind": kind,
                "id": rid,
                "line": lineno,
                "section": t["heading"],
                "resolved_zone": t["resolved"],
                "state_raw": cells[c_state] if c_state is not None else "",
                "due": cells[c_due] if c_due is not None else "",
                "msg": cells[c_msg] if c_msg is not None else "",
                "bundle": "",
            }
            if kind == "item" and c_bundle is not None:
                m = ID_RE.match(cells[c_bundle])
                rec["bundle"] = m.group(1) if m else ""
            sm = STATE_RE.match(rec["state_raw"])
            rec["state"] = sm.group(1) if sm else None
            rec["state_date"] = sm.group(2) if sm else None
            (bundles if kind == "bundle" else items).append(rec)

    def add(level, rec, msg):
        issues.append({"level": level, "line": rec["line"], "id": rec["id"], "msg": msg})

    seen = {}
    for rec in bundles + items:
        key = (rec["kind"], rec["id"])
        if key in seen:
            add("FAIL", rec, f"같은 ID가 {seen[key]}행에도 있음")
        else:
            seen[key] = rec["line"]
        st = rec["state"]
        if st is None:
            add("FAIL", rec, f"상태 값이 범례에 없음: '{rec['state_raw']}'")
            continue
        if st != "보류" and not rec["state_date"]:
            add("FAIL", rec, f"'{st}' 뒤에 날짜 (M/D)가 없음")
        if st == "해소" and not rec["resolved_zone"]:
            add("FAIL", rec, "해소 행이 해소 절 밖에 있음 (해소 절로 옮김)")
        if st != "해소" and rec["resolved_zone"]:
            add("FAIL", rec, f"해소 절에 '{st}' 행이 있음")
        due = parse_date(rec["due"], today)
        if st in ("초안", "발송"):
            if due is None:
                add("INFO", rec, f"기한에서 날짜를 읽지 못함: '{rec['due']}'")
            elif due < today:
                add("WARN", rec, f"기한 경과: {rec['due']} (오늘 {today.isoformat()})")
        if st == "보류" and due is not None and due < today:
            add("WARN", rec, f"물을 시점 경과: {rec['due']}")
        for p in PATH_RE.findall(rec["msg"]):
            if not any((b / p).exists() for b in bases):
                add("WARN", rec, f"메시지 파일 없음: {p}")

    for b in bundles:
        if b["state"] is None:
            continue
        states = [i["state"] for i in items if i["bundle"] == b["id"] and i["state"]]
        if not states:
            continue
        exp = expected_bundle_state(states)
        if exp is None:
            if b["state"] in ("일부 회신", "회신", "해소"):
                add("FAIL", b, f"묶음 상태 '{b['state']}'인데 항목은 초안·발송·보류뿐임")
        elif b["state"] != exp:
            add("FAIL", b, f"묶음 상태 '{b['state']}' → 항목 상태로는 '{exp}'")

    def counts(recs):
        out = {s: 0 for s in STATES}
        for r in recs:
            if r["state"]:
                out[r["state"]] += 1
        return out

    return {
        "file": str(path),
        "today": today.isoformat(),
        "bundles": counts(bundles),
        "items": counts(items),
        "open_bundles": [
            {"id": b["id"], "state": b["state"], "due": b["due"]}
            for b in bundles
            if b["state"] and b["state"] != "해소"
        ],
        "issues": sorted(issues, key=lambda x: (["FAIL", "WARN", "INFO"].index(x["level"]), x["line"])),
    }


def fmt_counts(c):
    open_parts = [f"{s} {c[s]}" for s in STATES if s != "해소" and c[s]]
    return f"남은 {sum(v for k, v in c.items() if k != '해소')} ({', '.join(open_parts) or '없음'}), 해소 {c['해소']}"


def main():
    ap = argparse.ArgumentParser(description="요청·회신 관리표 기계 검사")
    ap.add_argument("table", help="관리표 Markdown 경로")
    ap.add_argument("--today", help="기준 날짜 YYYY-MM-DD (기본: 오늘)")
    ap.add_argument("--base", action="append", default=[], help="메시지 파일 경로의 기준 폴더 (여러 번 가능)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--summary", action="store_true", help="건수와 기한 경과만")
    g.add_argument("--json", action="store_true", help="JSON으로 출력")
    a = ap.parse_args()

    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    table = Path(a.table)
    if not table.is_file():
        print(f"관리표 없음: {table}", file=sys.stderr)
        return 2
    bases = [Path(b) for b in a.base]
    cur = table.resolve().parent
    cwd = Path.cwd().resolve()
    while True:  # 관리표 폴더부터 현재 폴더까지 올라가며 기준 폴더로 씀
        bases.append(cur)
        if cur == cwd or cur.parent == cur:
            break
        cur = cur.parent
    r = check(table, today, bases)
    n = {lv: sum(1 for i in r["issues"] if i["level"] == lv) for lv in ("FAIL", "WARN", "INFO")}
    verdict = "FAIL" if n["FAIL"] else "PASS"

    if a.json:
        r["verdict"] = verdict
        print(json.dumps(r, ensure_ascii=False, indent=2))
    elif a.summary:
        overdue = [i["id"] for i in r["issues"] if i["msg"].startswith("기한 경과")]
        print(f"요청·회신 ({r['today']}): 묶음 {fmt_counts(r['bundles'])} / 항목 {fmt_counts(r['items'])}")
        print(f"기한 경과 {len(overdue)}건{': ' + ', '.join(overdue) if overdue else ''} / 검사 {verdict} (FAIL {n['FAIL']}, WARN {n['WARN']})")
    else:
        print(f"## 요청·회신 관리표 검사 ({r['today']})\n")
        print(f"- 파일: `{r['file']}`")
        print(f"- 묶음: {fmt_counts(r['bundles'])}")
        print(f"- 항목: {fmt_counts(r['items'])}\n")
        if r["issues"]:
            print("| 수준 | 행 | ID | 문제 |\n|---|---|---|---|")
            for i in r["issues"]:
                print(f"| {i['level']} | {i['line']} | {i['id']} | {i['msg']} |")
            print()
        print(f"**판정**: {verdict} (FAIL {n['FAIL']}, WARN {n['WARN']}, INFO {n['INFO']})")
    return 1 if n["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
