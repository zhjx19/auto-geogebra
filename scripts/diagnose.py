#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""diagnose.py —— 答疑倒排检索器（现象 → 根因 → 修法）

把用户的一句话现象（"我的滑块拖不动""按钮点了没反应"）映射到
`data/diagnosis-index.json` 里的候选根因、该问的三句话、该查的地方与可替换片段。

用法：
    python scripts/diagnose.py "滑块拖不动"
    python scripts/diagnose.py --list                 # 列全部条目（id / 桶 / 症状）
    python scripts/diagnose.py --id D05               # 看单条完整内容
    python scripts/diagnose.py --bucket 图不对         # 按桶过滤
    python scripts/diagnose.py --md "复选框不见了"     # 人读版输出
    echo "大分母分数" | python scripts/diagnose.py     # 从 stdin 读现象

输出：JSON（默认）或 Markdown（--md）。无命中时返回空 matches + 引导语，
不要把它当成"没答案"，而是"现象还不够具体，先补一句"。

只读脚本：不改任何文件、不联网、不调用 GeoGebra。
"""
import argparse
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INDEX_CANDIDATES = [
    os.path.join(ROOT, "data", "diagnosis-index.json"),
    os.path.join(HERE, "..", "data", "diagnosis-index.json"),
]

PUNCT = re.compile(r"[\s，。、；：？！,.;:?!~～…\-—_/\\|()（）\[\]【】{}<>《》\"'`]+")

GUIDE = (
    "没有命中。先按 7 个桶定位一下再问："
    "① 图不对（该出现没出现/拖不动/关系散了）② 命令报错（未定义/参数错/命令不可用）"
    "③ 界面属性（标签、字号、颜色、显示条件、控件消失）④ 脚本交互（按钮/脚本怎么加）"
    "⑤ 环境版本（打不开/乱码/黑屏/版本差异）⑥ 导出分享（PPT/网页/分享后样式丢）"
    "⑦ 概念口径（定义、教材、考纲）。"
    "补一句具体现象（哪个对象、哪一步、什么版本）命中率会高很多。"
)


def load_index():
    for p in INDEX_CANDIDATES:
        if os.path.exists(p):
            with io.open(p, "r", encoding="utf-8") as f:
                return json.load(f), p
    raise SystemExit("找不到 data/diagnosis-index.json（技能目录结构被改动过？）")


def tokens(text):
    return [t for t in PUNCT.split(text or "") if t]


def _bigrams(s):
    return {s[i:i + 2] for i in range(len(s) - 1)}


def kw_score(kw, q):
    """单个症状词与用户现象的匹配分。

    中文现象常夹着口语填充（"按钮**点了**没反应"），整串包含匹配会漏，
    因此用三层：整串包含 → 字符二元组覆盖率 → 公共子串长度。
    """
    kw = kw.strip()
    if not kw or not q:
        return 0
    if kw in q:
        return max(2, len(kw))
    bg_kw, bg_q = _bigrams(kw), _bigrams(q)
    if bg_kw:
        ratio = len(bg_kw & bg_q) / float(len(bg_kw))
        if ratio >= 0.6:
            return max(2, int(len(kw) * ratio))
    # 兜底：最长公共子串，至少 2 字且覆盖词的一半
    best = 0
    for i in range(len(kw)):
        for j in range(i + 2, len(kw) + 1):
            sub = kw[i:j]
            if sub in q:
                best = max(best, len(sub))
    if best >= 2 and best >= 0.5 * len(kw):
        return best - 1
    return 0


def score_entry(entry, toks, raw):
    q = "".join(toks) if toks else raw
    score = 0
    hits = []
    for kw in entry.get("symptom", []):
        s = kw_score(kw, q)
        if s:
            score += s
            hits.append(kw)
    # 轻量加权：命中根因/修法里的词，也算相关（只加分，不单独构成命中）
    for field in ("cause", "fix"):
        v = entry.get(field, [])
        blob = " ".join(v if isinstance(v, list) else [v])
        for t in toks:
            if len(t) >= 2 and t in blob:
                score += 1
    return score, sorted(set(hits))


def pick(index, query, bucket=None, top=3, min_score=2):
    raw = (query or "").strip()
    toks = tokens(raw)
    results = []
    for e in index.get("entries", []):
        if bucket and e.get("bucket") != bucket:
            continue
        s, hits = score_entry(e, toks, raw)
        if hits and s >= min_score:
            results.append((s, hits, e))
    results.sort(key=lambda x: (-x[0], x[2]["id"]))
    out = []
    for s, hits, e in results[:top]:
        out.append({
            "id": e["id"],
            "bucket": e["bucket"],
            "score": s,
            "matched": hits,
            "cause": e.get("cause", ""),
            "ask": e.get("ask", []),
            "check": e.get("check", []),
            "fix": e.get("fix", []),
            "verify": e.get("verify", ""),
            "ref": e.get("ref", ""),
            "status": e.get("status", ""),
        })
    return out, toks


def to_markdown(query, matches):
    if not matches:
        return "**现象**：%s\n\n%s\n" % (query, GUIDE)
    lines = ["**现象**：%s" % query, ""]
    for m in matches:
        lines.append("### %s（%s，score=%d）" % (m["id"], m["bucket"], m["score"]))
        lines.append("- 根因：%s" % m["cause"])
        if m["matched"]:
            lines.append("- 命中：%s" % "、".join(m["matched"]))
        lines.append("- 先问：%s" % "；".join(m["ask"]))
        for c in m["check"]:
            lines.append("- 查：%s" % c)
        for f in m["fix"]:
            lines.append("- 改：`%s`" % f)
        lines.append("- 自检：%s" % m["verify"])
        lines.append("- 依据：%s ｜ 验证状态：%s" % (m["ref"], m["status"]))
        lines.append("")
    return "\n".join(lines)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser(description="auto-geogebra 答疑倒排检索器（现象 → 根因 → 修法）")
    ap.add_argument("query", nargs="*", help="现象描述（中文一句话），省略则读 stdin")
    ap.add_argument("--list", action="store_true", help="列出全部条目")
    ap.add_argument("--id", help="查看单条（如 D05）")
    ap.add_argument("--bucket", help="只在该桶内检索（如 图不对 / 命令报错 / 导出分享）")
    ap.add_argument("--top", type=int, default=3, help="返回条数，默认 3")
    ap.add_argument("--md", action="store_true", help="输出人读版 Markdown")
    args = ap.parse_args()

    index, path = load_index()

    if args.list:
        rows = [{"id": e["id"], "bucket": e["bucket"], "symptom": e.get("symptom", []),
                 "status": e.get("status", "")} for e in index.get("entries", [])]
        if args.md:
            print("\n".join("- **%s**（%s，%s）：%s" % (r["id"], r["bucket"], r["status"], "、".join(r["symptom"])) for r in rows))
        else:
            print(json.dumps({"count": len(rows), "buckets": index.get("buckets", []), "entries": rows},
                             ensure_ascii=False, indent=2))
        return 0

    if args.id:
        for e in index.get("entries", []):
            if e["id"].lower() == args.id.lower():
                if args.md:
                    print(to_markdown("（单条）", [dict(e, score=0, matched=[])]) )
                else:
                    print(json.dumps(e, ensure_ascii=False, indent=2))
                return 0
        print(json.dumps({"error": "no such id", "id": args.id}, ensure_ascii=False))
        return 0

    query = " ".join(args.query).strip()
    if not query:
        query = sys.stdin.read().strip()
    if not query:
        print(json.dumps({"query": "", "matches": [], "hint": GUIDE}, ensure_ascii=False, indent=2))
        return 0

    matches, toks = pick(index, query, bucket=args.bucket, top=args.top)
    if args.md:
        print(to_markdown(query, matches))
        return 0

    payload = {
        "query": query,
        "tokens": toks,
        "index": os.path.relpath(path, ROOT),
        "matches": matches,
        "hint": "" if matches else GUIDE,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
