#!/usr/bin/env python3
"""Read-only audit of an agent-skill library.

Scans directories for SKILL.md files, extracts name/description from
frontmatter, flags scripts/references/API-key mentions, and suggests
merge candidate pairs by description keyword overlap.

Stdlib only. Never modifies anything.

Usage:
    python3 audit_skills.py <dir> [<dir> ...] [--md audit.md] [--json audit.json]
"""
import argparse
import json
import re
import sys
from pathlib import Path

STOP = set(
    "the a an and or of to for in on with when use using used user users "
    "skill skills agent agents ai via from into this that it is are be "
    "的 了 和 与 或 在 是 为 用 使用 用户 技能 时 一个 可以 需要".split()
)


def parse_frontmatter(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].splitlines():
                m = re.match(r"^([\w-]+):\s*(.*)$", line)
                if m:
                    meta[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return meta


def keywords(text):
    words = re.findall(r"[a-z][a-z0-9-]{2,}|[\u4e00-\u9fff]{2,4}", text.lower())
    return {w for w in words if w not in STOP}


def scan(root):
    skills = []
    for skill_md in sorted(Path(root).expanduser().rglob("SKILL.md")):
        # only top-level skill dirs: parent dir is the skill, avoid nested refs
        if "references" in skill_md.parts or "node_modules" in skill_md.parts:
            continue
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        meta = parse_frontmatter(text)
        d = skill_md.parent
        skills.append(
            {
                "name": meta.get("name") or d.name,
                "dir": str(d),
                "description": meta.get("description", ""),
                "skill_md_bytes": skill_md.stat().st_size,
                "has_scripts": (d / "scripts").is_dir(),
                "has_references": (d / "references").is_dir(),
                "mentions_api_key": bool(re.search(r"api[_ -]?key", text, re.I)),
                "mentions_paid": bool(re.search(r"付费|paid|pricing|credits", text, re.I)),
                "_kw": keywords(meta.get("name", "") + " " + meta.get("description", "")),
            }
        )
    return skills


def merge_candidates(skills, threshold=0.18):
    pairs = []
    for i, a in enumerate(skills):
        for b in skills[i + 1 :]:
            if not a["_kw"] or not b["_kw"]:
                continue
            jaccard = len(a["_kw"] & b["_kw"]) / len(a["_kw"] | b["_kw"])
            if jaccard >= threshold:
                pairs.append(
                    {
                        "a": a["name"],
                        "b": b["name"],
                        "overlap": round(jaccard, 3),
                        "shared": sorted(a["_kw"] & b["_kw"])[:12],
                    }
                )
    return sorted(pairs, key=lambda p: -p["overlap"])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dirs", nargs="+", help="skill library directories to scan")
    ap.add_argument("--md", help="write a markdown report to this path")
    ap.add_argument("--json", help="write JSON to this path")
    ap.add_argument("--threshold", type=float, default=0.18)
    args = ap.parse_args()

    skills = []
    for d in args.dirs:
        skills.extend(scan(d))
    pairs = merge_candidates(skills, args.threshold)

    lines = [f"# Skill audit — {len(skills)} skills", ""]
    lines.append("| Skill | KB | scripts | refs | API key | paid |")
    lines.append("|---|---|---|---|---|---|")
    for s in skills:
        lines.append(
            f"| {s['name']} | {s['skill_md_bytes']//1024} | "
            f"{'yes' if s['has_scripts'] else '-'} | "
            f"{'yes' if s['has_references'] else '-'} | "
            f"{'yes' if s['mentions_api_key'] else '-'} | "
            f"{'yes' if s['mentions_paid'] else '-'} |"
        )
    lines += ["", f"## Merge candidates (overlap ≥ {args.threshold})", ""]
    if pairs:
        for p in pairs:
            lines.append(
                f"- **{p['a']}** × **{p['b']}** — overlap {p['overlap']}, "
                f"shared: {', '.join(p['shared'])}"
            )
    else:
        lines.append("- none above threshold; lower --threshold to see weaker pairs")
    lines += [
        "",
        "Overlap is a hint, not a verdict: merge by job and trigger,",
        "not by keyword similarity alone. See SKILL.md cluster step.",
    ]
    report = "\n".join(lines) + "\n"
    print(report)
    if args.md:
        Path(args.md).write_text(report, encoding="utf-8")
    if args.json:
        out = [{k: v for k, v in s.items() if k != "_kw"} for s in skills]
        Path(args.json).write_text(
            json.dumps({"skills": out, "merge_candidates": pairs},
                       ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
