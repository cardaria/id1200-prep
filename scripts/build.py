#!/usr/bin/env python3
"""Audit sources and build all ID1200 / ID1206 study artifacts.

Usage:
  python scripts/build.py              # build everything
  python scripts/build.py --cards-only # build index.html, .apkg, and Markdown bank
  python scripts/build.py --guide-only # build ID1200_OS_Study_Guide.pdf
"""
import argparse
import html
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
GUIDE_DIR = ROOT / "guide"
SCRIPTS_DIR = ROOT / "scripts"

STUDY_TYP = GUIDE_DIR / "combined.typ"
STUDY_PDF = ROOT / "id1200-study-guide.pdf"
MD_OUT = ROOT / "id1200-question-bank.md"

CARD_FILES = [
    DATA_DIR / "cards_mod1.json",
    DATA_DIR / "cards_mod2.json",
    DATA_DIR / "cards_mod3.json",
    DATA_DIR / "cards_mod4.json",
]

FORBIDDEN_CARDS = re.compile(
    r"\b(Slide[s]?\s*#?\d+|Lecture\s*\d|Lec\s*\d|L[1-4]\s+S\d+|Exam\s+Audit|BUG\s*#|HT26\s+New|New\s+in\s+HT26|Major\s+HT26|5[x×]\s*EXAM\s*REPEAT)\b",
    re.I,
)
FORBIDDEN_GUIDE = re.compile(
    r"\b(Slide[s]?\s*#?\d+|Lecture\s*\d|Lec\s*\d|L[1-4]\s+S\d+|Exam\s+Audit|BUG\s*#|HT26|New\s+in\s+HT26|Major\s+HT26|Quiz\s*\d|Midterm\s+Q\d|MockExam|EXAM\s+TRAP|formula-box|worked-box|trap-box|key-badge)\b",
    re.I,
)
BRIGHT_HEX = re.compile(r"#(?:[0-9a-fA-F]{6})\b")
ALLOWED_MONO_HEX = {
    "#ffffff", "#fafafa", "#f4f4f5", "#f5f5f5", "#f5f5f7", "#e4e4e7", "#d4d4d8",
    "#a1a1aa", "#71717a", "#52525b", "#3f3f46", "#27272a", "#18181b", "#141414",
    "#000000", "#e2e2e6", "#c4c4cc", "#6b6b73", "#2e2e32", "#111111", "#333333",
    "#666666", "#999999", "#cccccc", "#eeeeee", "#f0f0f0", "#f8f8f8", "#d1d5db",
    "#e5e7eb", "#f3f4f6", "#f9fafb", "#9ca3af", "#6b7280", "#4b5563", "#374151",
    "#1f2937", "#111827", "#404040", "#525252", "#737373", "#a3a3a3", "#d4d4d4",
    "#e5e5e5", "#f1f5f9", "#e2e8f0", "#cbd5e1", "#94a3b8", "#64748b", "#475569",
    "#334155", "#1e293b", "#0f172a",
}


def strip_code_blocks(s: str) -> str:
    s = re.sub(r"<pre>.*?</pre>", "CODEBLOCK", s, flags=re.S)
    s = re.sub(r"<code>.*?</code>", "CODE", s, flags=re.S)
    s = re.sub(r"<svg.*?</svg>", "SVG", s, flags=re.S)
    return s


def audit_cards():
    issues = []
    all_cards = []
    for cf in CARD_FILES:
        data = json.loads(cf.read_text(encoding="utf-8"))
        all_cards.extend(data)
        for c in data:
            cid = c["id"]
            fields = [
                ("source", c.get("source", "")),
                ("question", c.get("question", "")),
                ("explanation", c.get("explanation", "")),
                ("short_answer", c.get("short_answer", "")),
                ("hint", c.get("hint", "")),
                ("exam_trap", c.get("exam_trap", "")),
            ]
            for k, v in (c.get("options") or {}).items():
                fields.append((f"opt_{k}", v))
            for fname, val in fields:
                if not val:
                    continue
                m = FORBIDDEN_CARDS.search(val)
                if m:
                    issues.append(f"CARD {cid}.{fname}: forbidden '{m.group(0)}' in {val[:120]!r}")
                if "<svg" in val:
                    for hm in BRIGHT_HEX.finditer(val):
                        hx = hm.group(0).lower()
                        if hx not in ALLOWED_MONO_HEX:
                            issues.append(f"CARD {cid}.{fname}: non-monochrome SVG hex {hx}")
                prose = strip_code_blocks(val)
                if "!" in prose:
                    issues.append(f"CARD {cid}.{fname}: exclamation mark in prose: {prose[:120]!r}")
                if re.search(r"(?<![A-Za-z0-9_])\(\s*\)|Per\s*,|  ", prose):
                    issues.append(f"CARD {cid}.{fname}: punctuation glitch in prose: {prose[:120]!r}")
    return all_cards, issues


def assemble_and_audit_guide():
    parts = [
        GUIDE_DIR / "preamble_intro.typ",
        GUIDE_DIR / "part1.typ",
        GUIDE_DIR / "part2.typ",
        GUIDE_DIR / "part3.typ",
        GUIDE_DIR / "part4.typ",
    ]
    fig_path = GUIDE_DIR / "figures.typ"
    missing = [str(p) for p in parts + [fig_path] if not p.exists()]
    if missing:
        return [f"MISSING guide parts: {missing}"]

    preamble_txt = parts[0].read_text(encoding="utf-8").strip()
    figures_txt = fig_path.read_text(encoding="utf-8").strip()
    marker = "#show: guide-doc"
    assert marker in preamble_txt, "Missing #show: guide-doc marker in preamble_intro.typ"
    preamble_txt = preamble_txt.replace(marker, figures_txt + "\n\n" + marker, 1)
    combined = "\n\n".join([preamble_txt] + [p.read_text(encoding="utf-8").strip() for p in parts[1:]]) + "\n"
    STUDY_TYP.write_text(combined, encoding="utf-8")

    issues = []
    lines = combined.splitlines()
    in_code = False
    in_body = False
    for idx, line in enumerate(lines, 1):
        if line.strip().startswith("= Chapter 1:"):
            in_body = True
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if in_body:
            m = FORBIDDEN_GUIDE.search(line)
            if m:
                issues.append(f"GUIDE L{idx}: forbidden '{m.group(0)}': {line.strip()[:120]}")
        for ltx in (r"\text{", r"\rightarrow", r"\leq", r"\geq", r"\times", r"\approx", r"\infty", r"^{"):
            if ltx in line:
                issues.append(f"GUIDE L{idx}: possible LaTeX '{ltx}': {line.strip()[:120]}")
        no_inline = re.sub(r"`[^`]*`", "", line)
        no_inline = re.sub(r"\$[^$]*\$", "", no_inline)
        if "!" in no_inline and not line.strip().startswith("//"):
            issues.append(f"GUIDE L{idx}: exclamation mark in prose: {line.strip()[:120]}")
    return issues


def html_to_md(s: str) -> str:
    if not s:
        return ""
    tokens = {}

    def stash(text: str) -> str:
        key = f"@@MDTOK{len(tokens)}@@"
        tokens[key] = text
        return key

    s = re.sub(
        r"<svg.*?</svg>",
        lambda _: stash("\n\n*[Diagram omitted in Markdown export]*\n\n"),
        s,
        flags=re.S,
    )

    def _tbl(m):
        rows = re.findall(r"<tr[^>]*>(.*?)</tr>", m.group(0), flags=re.S)
        md_rows = []
        for idx, r in enumerate(rows):
            cells = []
            for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, flags=re.S):
                c_txt = re.sub(
                    r"<code[^>]*>(.*?)</code>",
                    lambda cm: f"`{html.unescape(cm.group(1))}`",
                    c,
                    flags=re.S,
                )
                c_txt = re.sub(r"<sup>(.*?)</sup>", r"^(\1)", c_txt, flags=re.S)
                c_txt = re.sub(r"<sub>(.*?)</sub>", r"_\1", c_txt, flags=re.S)
                c_txt = re.sub(r"<[^>]+>", "", c_txt)
                c_txt = html.unescape(c_txt)
                c_txt = re.sub(r"\s+", " ", c_txt).strip().replace("|", r"\|")
                cells.append(c_txt)
            if not cells:
                continue
            md_rows.append("| " + " | ".join(cells) + " |")
            if idx == 0:
                md_rows.append("| " + " | ".join(["---"] * len(cells)) + " |")
        return stash("\n\n" + "\n".join(md_rows) + "\n\n")

    s = re.sub(r"<table[^>]*>.*?</table>", _tbl, s, flags=re.S)
    s = re.sub(
        r"<pre><code[^>]*>(.*?)</code></pre>",
        lambda m: stash(f"\n\n```c\n{html.unescape(m.group(1)).strip()}\n```\n\n"),
        s,
        flags=re.S,
    )
    s = re.sub(
        r"<pre[^>]*>(.*?)</pre>",
        lambda m: stash(f"\n\n```\n{html.unescape(m.group(1)).strip()}\n```\n\n"),
        s,
        flags=re.S,
    )
    s = re.sub(
        r"<code[^>]*>(.*?)</code>",
        lambda m: stash(f"`{html.unescape(m.group(1))}`"),
        s,
        flags=re.S,
    )

    s = re.sub(r"<sup>(.*?)</sup>", r"^(\1)", s, flags=re.S)
    s = re.sub(r"<sub>(.*?)</sub>", r"_\1", s, flags=re.S)
    s = re.sub(r"<(strong|b)>(.*?)</\1>", r"**\2**", s, flags=re.S)
    s = re.sub(r"<(em|i)>(.*?)</\1>", r"*\2*", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</?[uo]l[^>]*>", "\n\n", s)
    s = re.sub(r"<li[^>]*>", "\n- ", s)
    s = re.sub(r"</li>", "", s)
    s = re.sub(r"</p>\s*<p[^>]*>", "\n\n", s)
    s = re.sub(r"</?p[^>]*>", "\n\n", s)

    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)

    for key, val in tokens.items():
        s = s.replace(key, val)

    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def regenerate_markdown(all_cards):
    by_deck = {}
    for c in all_cards:
        by_deck.setdefault(c["deck"], []).append(c)

    out = [
        "# ID1200 / ID1206 Operating Systems: Question Bank",
        "",
        f"Total questions: **{len(all_cards)}** (synchronized with `index.html` and `id1200-anki-deck.apkg`).",
        "",
    ]
    for deck, cards in by_deck.items():
        short_deck = deck.split("::", 1)[-1]
        out.append(f"## {short_deck} ({len(cards)} questions)")
        out.append("")
        for i, c in enumerate(cards, 1):
            clean_src = (c.get("source", "") or "").replace(" \u00b7 ", ", ").replace("\u00b7", ",")
            src = f" / *{clean_src}*" if clean_src else ""
            out.append(f"### {i}. [{c['qtype']}] {short_deck}{src}")
            out.append("")
            out.append(html_to_md(c["question"]))
            out.append("")
            if c["card_type"] == "mcq":
                corr = {x.strip().upper() for x in str(c["correct"]).split(",") if x.strip()}
                for letter in ("A", "B", "C", "D", "E"):
                    opt = (c.get("options") or {}).get(letter, "")
                    if str(opt).strip():
                        mark = "✓" if letter in corr else " "
                        out.append(f"- **[{mark}] {letter}.** {html_to_md(opt)}")
                out.append("")
                out.append(f"**Answer:** `{c['correct']}`")
                out.append("")
                exp_md = html_to_md(c["explanation"])
                sep = "\n\n" if exp_md.startswith(("|", "```", "- ", "*[Diagram")) else " "
                out.append(f"**Explanation:**{sep}{exp_md}")
            else:
                ans_md = html_to_md(c["short_answer"])
                asep = "\n\n" if ans_md.startswith(("|", "```", "- ", "*[Diagram")) else " "
                out.append(f"**Answer:**{asep}{ans_md}")
                if c.get("explanation"):
                    out.append("")
                    exp_md = html_to_md(c["explanation"])
                    esep = "\n\n" if exp_md.startswith(("|", "```", "- ", "*[Diagram")) else " "
                    out.append(f"**Explanation:**{esep}{exp_md}")
            if c.get("exam_trap"):
                out.append("")
                out.append(f"**Note:** {html_to_md(c['exam_trap'])}")
            out.append("")
            out.append("---")
            out.append("")

    MD_OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote Markdown question bank: {MD_OUT} ({len(all_cards)} questions)")


def verify_outputs(expected_cards: int, check_cards: bool, check_guide: bool):
    if check_cards:
        html_path = ROOT / "index.html"
        apkg_path = ROOT / "id1200-anki-deck.apkg"
        assert html_path.exists() and apkg_path.exists() and MD_OUT.exists(), "Missing built card output"

        h = html_path.read_text(encoding="utf-8")
        assert "/*__DATA_JSON__*/" not in h and "/*__MATH_CSS__*/" not in h, "Unfilled template placeholder in index.html"
        assert "\u00b7" not in h and "&middot;" not in h, "Unexpected middot in index.html"

        m_cards = re.search(r"const CARDS = (\[.*?\]);\n", h, re.S)
        assert m_cards, "Missing CARDS JSON in index.html"
        cards = json.loads(m_cards.group(1))
        assert len(cards) == expected_cards, f"HTML card count mismatch: {len(cards)} != {expected_cards}"
        html_math = sum(
            len(re.findall(r'<span class="math', val))
            for c in cards
            for val in ([c["q"], c["ans"], c["hint"], c["exp"], c["note"]] + list(c["opts"].values()))
        )

        # Check embedded JS syntax when node is installed
        node_bin = shutil.which("node")
        if node_bin:
            m_js = re.search(r"<script>(.*)</script>", h, re.S)
            assert m_js, "Missing <script> in index.html"
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
                tf.write(m_js.group(1))
                js_tmp = Path(tf.name)
            try:
                res = subprocess.run([node_bin, "--check", str(js_tmp)], capture_output=True, text=True)
                assert res.returncode == 0, f"JS syntax check failed:\n{res.stderr}"
            finally:
                js_tmp.unlink(missing_ok=True)

        with tempfile.TemporaryDirectory() as td:
            with zipfile.ZipFile(apkg_path) as zf:
                zf.extractall(td)
            con = sqlite3.connect(Path(td) / "collection.anki2")
            rows = con.execute("SELECT flds FROM notes").fetchall()
            models_raw = con.execute("SELECT models FROM col").fetchone()[0]
            con.close()
            assert len(rows) == expected_cards, f"APKG note count mismatch: {len(rows)} != {expected_cards}"
            assert sum(r[0].count("\u00b7") + r[0].count("&middot;") for r in rows) == 0, "Unexpected middot in APKG notes"
            assert "\u00b7" not in models_raw and "&middot;" not in models_raw, "Unexpected middot in APKG templates"
            apkg_math = sum(len(re.findall(r'<span class="math', r[0])) for r in rows)
            assert html_math == apkg_math, f"Math span parity mismatch: HTML={html_math}, APKG={apkg_math}"

        print(f"Verify cards PASS: {expected_cards} cards, {html_math} math spans (HTML == APKG), 0 middots" + (", node --check PASS" if node_bin else ""))

    if check_guide:
        assert STUDY_PDF.exists() and STUDY_PDF.stat().st_size > 100_000, "Compiled PDF missing or unexpectedly small"
        print(f"Verify guide PASS: {STUDY_PDF.name} ({STUDY_PDF.stat().st_size:,} bytes)")


def main():
    parser = argparse.ArgumentParser(description="Build ID1200 / ID1206 study artifacts.")
    parser.add_argument("--cards-only", action="store_true", help="Only build index.html, .apkg, and Markdown.")
    parser.add_argument("--guide-only", action="store_true", help="Only build Study Guide PDF.")
    parser.add_argument("--verify", action="store_true", help="Run post-build integrity and parity checks.")
    args = parser.parse_args()

    do_cards = not args.guide_only
    do_guide = not args.cards_only
    total_cards = 0

    if do_cards:
        all_cards, c_issues = audit_cards()
        total_cards = len(all_cards)
        print(f"Card audit: {total_cards} cards, {len(c_issues)} issues")
        for iss in c_issues[:40]:
            print("  [CARD]", iss)
        if c_issues:
            sys.exit(1)
        subprocess.run([sys.executable, str(SCRIPTS_DIR / "build_web_flashcards.py")], check=True)
        subprocess.run([sys.executable, str(SCRIPTS_DIR / "build_anki_deck.py")], check=True)
        regenerate_markdown(all_cards)

    if do_guide:
        g_issues = assemble_and_audit_guide()
        print(f"Guide audit: {len(g_issues)} issues")
        for iss in g_issues[:40]:
            print("  [GUIDE]", iss)
        if g_issues:
            sys.exit(1)
        import typst
        try:
            typst.compile(str(STUDY_TYP), output=str(STUDY_PDF))
            print(f"Compiled Study Guide PDF: {STUDY_PDF} ({STUDY_PDF.stat().st_size:,} bytes)")
        except Exception as e:
            print(f"TYPST COMPILE FAILED:\n{e}", file=sys.stderr)
            sys.exit(1)
        finally:
            if STUDY_TYP.exists():
                STUDY_TYP.unlink()

    if args.verify:
        verify_outputs(total_cards, do_cards, do_guide)


if __name__ == "__main__":
    main()
