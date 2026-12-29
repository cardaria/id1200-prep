#!/usr/bin/env python3
"""Build the ID1200 Operating Systems Anki deck (.apkg).

Usage:
  python scripts/build_anki_deck.py
  python scripts/build_anki_deck.py --previews
"""
import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

import genanki

SCRIPTS_DIR = Path(__file__).resolve().parent
ROOT = SCRIPTS_DIR.parent
DATA_DIR = ROOT / "data"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
from inline_math import MATH_CSS, format_inline_math, tighten_prose_hyphens
APKG_PATH = ROOT / "id1200-anki-deck.apkg"
PREVIEW_DIR = ROOT / "anki_previews"

CARD_FILES = [
    DATA_DIR / "cards_mod1.json",
    DATA_DIR / "cards_mod2.json",
    DATA_DIR / "cards_mod3.json",
    DATA_DIR / "cards_mod4.json",
]

DECK_ORDER = [
    "ID1200 Operating Systems::01 OS Intro, Processes & IPC",
    "ID1200 Operating Systems::02 Threads & Concurrency",
    "ID1200 Operating Systems::03 CPU Scheduling",
    "ID1200 Operating Systems::04 Main Memory & NUMA",
    "ID1200 Operating Systems::05 Virtual Memory & Demand Paging",
    "ID1200 Operating Systems::06 Synchronization",
    "ID1200 Operating Systems::07 Deadlocks",
    "ID1200 Operating Systems::08 I/O Subsystem & Mass Storage",
    "ID1200 Operating Systems::09 File Systems & Implementation",
]


def stable_int_id(name: str) -> int:
    h = hashlib.sha256(name.encode("utf-8")).digest()
    return int.from_bytes(h[:4], "big") % 1_900_000_000 + 100_000_000


SHARED_CSS = r"""
/* Theme tokens */
:root {
  --paper: #FFFFFF;
  --paper-tint: #FAFAFA;
  --code-bg: #F5F5F7;
  --ink: #141414;
  --ink-soft: #2E2E32;
  --ink-muted: #6B6B73;
  --ink-faint: #9A9AA2;
  --rule: #E2E2E6;
  --rule-strong: #26262A;
  --rule-mid: #C4C4CC;

  --ok-bg: #F4F8F5;
  --ok-border: #86AD94;
  --ok-badge-bg: #E2EFE6;
  --ok-subborder: #D4E3D9;
  --ok-ink: #24573A;

  --pick-bg: #F4F4F6;
  --pick-border: #18181B;
  --pick-badge-ink: #FFFFFF;

  --err-bg: #FAF4F5;
  --err-border: #C78F9B;
  --err-badge-bg: #F3E2E6;
  --err-ink: #8A3A4A;
}

.nightMode, .card.nightMode, .night_mode {
  --paper: #121214;
  --paper-tint: #1A1A1E;
  --code-bg: #1E1E24;
  --ink: #ECECEF;
  --ink-soft: #C8C8CE;
  --ink-muted: #8E8E98;
  --ink-faint: #686872;
  --rule: #2A2A30;
  --rule-strong: #D4D4DC;
  --rule-mid: #3E3E48;

  --ok-bg: #151F19;
  --ok-border: #2F5B42;
  --ok-badge-bg: #1E3528;
  --ok-subborder: #223B2D;
  --ok-ink: #9AC7AC;

  --pick-bg: #222228;
  --pick-border: #E4E4E9;
  --pick-badge-ink: #121214;

  --err-bg: #211619;
  --err-border: #6B3440;
  --err-badge-bg: #361E24;
  --err-ink: #D89AA4;
}

.nightMode svg, .card.nightMode svg, .night_mode svg {
  filter: invert(0.91) hue-rotate(180deg);
  border-radius: 4px;
}

html {
  background: transparent;
  min-height: 100%;
  margin: 0;
  padding: 0;
}

html:has(.nightMode), html:has(.night_mode), html.nightMode, html.night_mode {
  background: #121214 !important;
}

body, .card, .card.nightMode, .nightMode .card, .night_mode .card {
  background: var(--paper) !important;
  color: var(--ink) !important;
  min-height: 100vh;
  box-sizing: border-box;
  font-family: "Inter Frozen", "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  font-size: 15px;
  line-height: 1.64;
  margin: 0 !important;
  padding: 26px 20px 44px 20px !important;
  text-align: left;
  -webkit-font-smoothing: antialiased;
  font-feature-settings: "cv02", "cv03", "cv04", "cv11";
}

.deck-shell {
  max-width: 660px;
  margin: 0 auto;
  background: var(--paper) !important;
  color: var(--ink) !important;
}

/* Header */
.meta-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 16px;
  padding-bottom: 9px;
  margin-bottom: 22px;
  border-bottom: 1px solid var(--rule-strong);
}

.meta-left {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 0;
  font-size: 11px;
  letter-spacing: 0.055em;
  text-transform: uppercase;
  color: var(--ink-muted);
}

.meta-topic {
  font-weight: 600;
  color: var(--ink-soft);
}

.meta-sep {
  margin: 0 7px;
  color: var(--rule-mid);
}

.meta-qtype {
  font-weight: 500;
  color: var(--ink-muted);
}

.meta-qtype[data-type="Select ALL That Apply"] {
  color: var(--ink);
  font-weight: 600;
  text-decoration: underline;
  text-underline-offset: 3px;
  text-decoration-color: var(--rule-mid);
}

.source-tag {
  font-size: 11px;
  font-style: normal;
  color: var(--ink-muted);
  letter-spacing: 0.01em;
}

/* Question body */
.question-box {
  font-size: 15.5px;
  font-weight: 450;
  color: var(--ink);
  margin-bottom: 20px;
}

.question-box p {
  margin: 0 0 10px 0;
}
.question-box p:last-child {
  margin-bottom: 0;
}

/* Code and tables */
code {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", "Fira Code", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.88em;
  color: var(--ink);
  background: var(--code-bg);
  padding: 1px 4px;
  border-radius: 3px;
}

sup, sub {
  font-size: 0.72em;
  line-height: 0;
  position: relative;
  vertical-align: baseline;
}

sup { top: -0.4em; }
sub { bottom: -0.25em; }
""" + MATH_CSS + r"""
pre {
  margin: 14px 0;
  padding: 11px 12px;
  background: var(--paper-tint) !important;
  border-top: 1px solid var(--rule-mid);
  border-bottom: 1px solid var(--rule-mid);
  border-left: none;
  border-right: none;
  border-radius: 0;
  overflow-x: auto;
  font-size: 13px;
  line-height: 1.5;
  color: var(--ink) !important;
}

pre code {
  background: transparent;
  padding: 0;
  font-size: inherit;
  color: inherit;
}

/* Tables */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 14px 0;
  font-size: 13.5px;
  background: var(--paper);
  border-top: 1.4px solid var(--rule-strong);
  border-bottom: 1.4px solid var(--rule-strong);
}

th, td {
  padding: 6.5px 10px;
  border: none;
  border-bottom: 1px solid var(--rule);
  text-align: left;
  color: var(--ink);
}

th {
  background: transparent;
  font-weight: 600;
  font-size: 12.5px;
  color: var(--ink);
  border-bottom: 1px solid var(--rule-strong);
}

tr:last-child td {
  border-bottom: none;
}

svg {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 14px auto;
}

/* Options */
.options-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.opt-row {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 10px 13px;
  background: var(--paper);
  border: 1px solid var(--rule);
  border-radius: 4px;
  transition: background-color 0.12s ease, border-color 0.12s ease, opacity 0.12s ease;
  user-select: text;
}

.front-mode .opt-row {
  cursor: pointer;
}

.front-mode .opt-row:hover {
  border-color: var(--rule-mid);
  background: var(--paper-tint);
}

.opt-row.user-picked {
  background: var(--pick-bg);
  border-color: var(--pick-border);
}

.opt-row.user-picked .opt-badge {
  background: var(--pick-border);
  color: var(--pick-badge-ink);
  border-color: var(--pick-border);
}

/* Revealed option states */
.opt-row.is-correct {
  background: var(--ok-bg) !important;
  border-color: var(--ok-border) !important;
}

.opt-row.is-correct .opt-badge {
  background: var(--ok-badge-bg) !important;
  color: var(--ok-ink) !important;
  border-color: var(--ok-border) !important;
}

.opt-row.is-correct .opt-text {
  color: var(--ok-ink) !important;
  font-weight: 560;
}

.opt-row.is-dimmed {
  opacity: 0.44;
  border-color: var(--rule);
  background: var(--paper);
}

.opt-row.is-wrong-pick {
  opacity: 1 !important;
  background: var(--err-bg) !important;
  border-color: var(--err-border) !important;
}

.opt-row.is-wrong-pick .opt-badge {
  background: var(--err-badge-bg) !important;
  color: var(--err-ink) !important;
  border-color: var(--err-border) !important;
}

.opt-row.is-wrong-pick .opt-text {
  color: var(--err-ink) !important;
}

.opt-badge {
  flex: 0 0 22px;
  width: 22px;
  height: 22px;
  border-radius: 3px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: "IosevkaTerm Nerd Font Mono", ui-monospace, monospace;
  font-size: 12px;
  font-weight: 600;
  background: var(--paper-tint);
  color: var(--ink-muted);
  border: 1px solid var(--rule-mid);
  margin-top: 2px;
}

.opt-text {
  flex: 1;
  font-size: 14.8px;
  color: var(--ink);
  line-height: 1.54;
}

/* Hint */
details.hint-box {
  margin-top: 16px;
  border-top: 1px solid var(--rule);
  padding-top: 9px;
}

details.hint-box summary {
  cursor: pointer;
  font-size: 12.5px;
  font-weight: 500;
  color: var(--ink-muted);
  letter-spacing: 0.02em;
  outline: none;
}

details.hint-box .hint-body {
  margin-top: 7px;
  font-size: 13.8px;
  color: var(--ink-soft);
  padding-left: 12px;
  border-left: 1.5px solid var(--rule-mid);
}

/* Answer, explanation, and note */
.answer-divider {
  height: 1px;
  background: var(--rule);
  margin: 22px 0 18px 0;
}

.final-answer-box {
  background: var(--ok-bg);
  border-top: 1px solid var(--ok-border);
  border-bottom: 1px solid var(--ok-subborder);
  padding: 11px 14px;
  margin-bottom: 16px;
}

.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 6px;
}

.section-label {
  font-size: 10.5px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--ink-muted);
}

.final-answer-box .section-label {
  color: var(--ok-border);
}

.final-answer-content {
  font-size: 15px;
  font-weight: 560;
  color: var(--ok-ink);
  line-height: 1.55;
}

.explanation-box {
  padding-left: 14px;
  border-left: 1.5px solid var(--rule-mid);
  color: var(--ink-soft);
  font-size: 14.2px;
  line-height: 1.62;
}

.key-inline {
  font-family: "IosevkaTerm Nerd Font Mono", ui-monospace, monospace;
  font-size: 11.5px;
  font-weight: 600;
  color: var(--ok-ink);
}

.explanation-box p {
  margin: 0 0 8px 0;
}
.explanation-box p:last-child {
  margin-bottom: 0;
}
.explanation-box ul, .explanation-box ol {
  margin: 6px 0 6px 18px;
  padding: 0;
}
.explanation-box li {
  margin-bottom: 4px;
}

.note-box {
  margin-top: 15px;
  padding-top: 11px;
  border-top: 1px solid var(--rule);
  font-size: 13.4px;
  color: var(--ink-muted);
  line-height: 1.55;
}

.note-box strong.note-title {
  font-style: normal;
  font-weight: 600;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--ink-soft);
  margin-right: 7px;
}
"""

MCQ_FRONT = r"""
<div class="deck-shell front-mode" data-card-id="{{CardID}}" data-qtype="{{QType}}">
  <div class="meta-bar">
    <div class="meta-left">
      <span class="meta-topic">{{Topic}}</span>
      <span class="meta-sep">/</span>
      <span class="meta-qtype" data-type="{{QType}}">{{QType}}</span>
    </div>
    {{#Source}}<span class="source-tag">{{Source}}</span>{{/Source}}
  </div>
  <div class="question-box">{{Question}}</div>
  <div class="options-list">
    {{#OptionA}}<div class="opt-row" data-opt="A"><span class="opt-badge">A</span><div class="opt-text">{{OptionA}}</div></div>{{/OptionA}}
    {{#OptionB}}<div class="opt-row" data-opt="B"><span class="opt-badge">B</span><div class="opt-text">{{OptionB}}</div></div>{{/OptionB}}
    {{#OptionC}}<div class="opt-row" data-opt="C"><span class="opt-badge">C</span><div class="opt-text">{{OptionC}}</div></div>{{/OptionC}}
    {{#OptionD}}<div class="opt-row" data-opt="D"><span class="opt-badge">D</span><div class="opt-text">{{OptionD}}</div></div>{{/OptionD}}
    {{#OptionE}}<div class="opt-row" data-opt="E"><span class="opt-badge">E</span><div class="opt-text">{{OptionE}}</div></div>{{/OptionE}}
  </div>
</div>

<script>
(function() {
  var shells = document.querySelectorAll('.deck-shell.front-mode');
  var shell = shells[shells.length - 1];
  if (!shell) return;
  var cid = shell.getAttribute('data-card-id') || 'card';
  var isSingle = (shell.getAttribute('data-qtype') === 'Single Choice');
  var key = 'id1200_pick_' + cid;
  try { sessionStorage.removeItem(key); } catch(e) {}

  var rows = shell.querySelectorAll('.opt-row');
  rows.forEach(function(row) {
    row.addEventListener('click', function() {
      if (isSingle) {
        var wasPicked = row.classList.contains('user-picked');
        rows.forEach(function(r) { r.classList.remove('user-picked'); });
        if (!wasPicked) row.classList.add('user-picked');
      } else {
        row.classList.toggle('user-picked');
      }
      var picked = [];
      rows.forEach(function(r) {
        if (r.classList.contains('user-picked')) picked.push(r.getAttribute('data-opt'));
      });
      try { sessionStorage.setItem(key, picked.join(',')); } catch(e) {}
    });
  });
})();
</script>
"""

MCQ_BACK = r"""
<div class="deck-shell back-mode" data-card-id="{{CardID}}" data-correct="{{CorrectLetters}}">
  <div class="meta-bar">
    <div class="meta-left">
      <span class="meta-topic">{{Topic}}</span>
      <span class="meta-sep">/</span>
      <span class="meta-qtype" data-type="{{QType}}">{{QType}}</span>
    </div>
    {{#Source}}<span class="source-tag">{{Source}}</span>{{/Source}}
  </div>
  <div class="question-box">{{Question}}</div>
  <div class="options-list">
    {{#OptionA}}<div class="opt-row" data-opt="A"><span class="opt-badge">A</span><div class="opt-text">{{OptionA}}</div></div>{{/OptionA}}
    {{#OptionB}}<div class="opt-row" data-opt="B"><span class="opt-badge">B</span><div class="opt-text">{{OptionB}}</div></div>{{/OptionB}}
    {{#OptionC}}<div class="opt-row" data-opt="C"><span class="opt-badge">C</span><div class="opt-text">{{OptionC}}</div></div>{{/OptionC}}
    {{#OptionD}}<div class="opt-row" data-opt="D"><span class="opt-badge">D</span><div class="opt-text">{{OptionD}}</div></div>{{/OptionD}}
    {{#OptionE}}<div class="opt-row" data-opt="E"><span class="opt-badge">E</span><div class="opt-text">{{OptionE}}</div></div>{{/OptionE}}
  </div>

  <div class="answer-divider"></div>

  <div class="explanation-box">
    <div class="section-head">
      <span class="section-label">Explanation</span>
      <span class="key-inline">Answer: {{CorrectLetters}}</span>
    </div>
    {{Explanation}}
  </div>

  {{#ExamTrap}}
  <div class="note-box">
    <strong class="note-title">Note</strong>{{ExamTrap}}
  </div>
  {{/ExamTrap}}
</div>

<script>
(function() {
  var shells = document.querySelectorAll('.deck-shell.back-mode');
  var shell = shells[shells.length - 1];
  if (!shell) return;
  var cid = shell.getAttribute('data-card-id') || 'card';
  var rawCorrect = (shell.getAttribute('data-correct') || '').toUpperCase();
  var correctSet = {};
  rawCorrect.split(/[^A-E]+/).forEach(function(l) { if (l) correctSet[l] = true; });

  var pickedSet = {};
  var key = 'id1200_pick_' + cid;
  try {
    var saved = sessionStorage.getItem(key) || '';
    saved.split(/[^A-E]+/).forEach(function(l) { if (l) pickedSet[l] = true; });
    sessionStorage.removeItem(key);
  } catch(e) {}

  var rows = shell.querySelectorAll('.opt-row');
  rows.forEach(function(row) {
    var opt = (row.getAttribute('data-opt') || '').toUpperCase();
    var badge = row.querySelector('.opt-badge');
    if (correctSet[opt]) {
      row.classList.add('is-correct');
      if (badge) badge.textContent = '\u2713';
    } else if (pickedSet[opt]) {
      row.classList.add('is-wrong-pick');
      if (badge) badge.textContent = '\u00d7';
    } else {
      row.classList.add('is-dimmed');
    }
  });
})();
</script>
"""

FREE_FRONT = r"""
<div class="deck-shell front-mode" data-card-id="{{CardID}}">
  <div class="meta-bar">
    <div class="meta-left">
      <span class="meta-topic">{{Topic}}</span>
      <span class="meta-sep">/</span>
      <span class="meta-qtype" data-type="{{QType}}">{{QType}}</span>
    </div>
    {{#Source}}<span class="source-tag">{{Source}}</span>{{/Source}}
  </div>
  <div class="question-box">{{Question}}</div>
  {{#Hint}}
  <details class="hint-box">
    <summary>Hint</summary>
    <div class="hint-body">{{Hint}}</div>
  </details>
  {{/Hint}}
</div>
"""

FREE_BACK = r"""
<div class="deck-shell back-mode" data-card-id="{{CardID}}">
  <div class="meta-bar">
    <div class="meta-left">
      <span class="meta-topic">{{Topic}}</span>
      <span class="meta-sep">/</span>
      <span class="meta-qtype" data-type="{{QType}}">{{QType}}</span>
    </div>
    {{#Source}}<span class="source-tag">{{Source}}</span>{{/Source}}
  </div>
  <div class="question-box">{{Question}}</div>

  <div class="answer-divider"></div>

  <div class="final-answer-box">
    <div class="section-head"><span class="section-label">Answer</span></div>
    <div class="final-answer-content">{{ShortAnswer}}</div>
  </div>

  {{#Explanation}}
  <div class="explanation-box">
    <div class="section-head"><span class="section-label">Solution</span></div>
    {{Explanation}}
  </div>
  {{/Explanation}}

  {{#ExamTrap}}
  <div class="note-box">
    <strong class="note-title">Note</strong>{{ExamTrap}}
  </div>
  {{/ExamTrap}}
</div>
"""


def validate_cards(all_cards):
    errors = []
    seen_ids = set()
    valid_decks = set(DECK_ORDER)
    valid_mcq_types = {"Single Choice", "Select ALL That Apply"}
    valid_free_types = {"Code Output", "Calculation", "Short Answer", "Reasoning", "Formula & Concept"}

    for idx, c in enumerate(all_cards):
        cid = c.get("id", f"idx_{idx}")
        if cid in seen_ids:
            errors.append(f"Duplicate id: {cid}")
        seen_ids.add(cid)

        deck = c.get("deck", "")
        if deck not in valid_decks:
            errors.append(f"{cid}: invalid deck {deck!r}")

        ctype = c.get("card_type")
        if ctype not in ("mcq", "free"):
            errors.append(f"{cid}: invalid card_type {ctype!r}")
            continue

        if not c.get("question", "").strip():
            errors.append(f"{cid}: empty question")

        for field_name in ("question", "explanation", "short_answer", "hint", "exam_trap"):
            val = c.get(field_name, "") or ""
            for m in re.finditer(r"(?<!\\)\$([^$\n]{1,60})(?<!\\)\$", val):
                inner = m.group(1)
                if any(tok in inner for tok in ("\\", "^", "_", "=", "\\frac", "le ", "ge ")):
                    errors.append(f"{cid}.{field_name}: raw $...$ LaTeX found: {m.group(0)!r}")

        if ctype == "mcq":
            if c.get("qtype") not in valid_mcq_types:
                errors.append(f"{cid}: invalid mcq qtype {c.get('qtype')!r}")
            opts = c.get("options", {})
            non_empty_opts = {k for k in ("A", "B", "C", "D", "E") if str(opts.get(k, "")).strip()}
            if len(non_empty_opts) < 2:
                errors.append(f"{cid}: fewer than 2 options")
            corr = [x.strip().upper() for x in str(c.get("correct", "")).split(",") if x.strip()]
            if not corr:
                errors.append(f"{cid}: empty correct letters")
            for letter in corr:
                if letter not in non_empty_opts:
                    errors.append(f"{cid}: correct letter {letter!r} not in non-empty options {sorted(non_empty_opts)}")
            if c.get("qtype") == "Single Choice" and len(corr) != 1:
                errors.append(f"{cid}: Single Choice has {len(corr)} correct answers: {corr}")
            if not c.get("explanation", "").strip():
                errors.append(f"{cid}: empty explanation")
        else:
            if c.get("qtype") not in valid_free_types:
                errors.append(f"{cid}: invalid free qtype {c.get('qtype')!r}")
            if not c.get("short_answer", "").strip():
                errors.append(f"{cid}: empty short_answer")

    return errors


def _fmt_card_html(s: str) -> str:
    return format_inline_math(tighten_prose_hyphens(s or ""))


def _clean_topic(card: dict) -> str:
    return card["deck"].split("::", 1)[-1]


def _clean_source(card: dict) -> str:
    return (card.get("source", "") or "").replace(" \u00b7 ", ", ").replace("\u00b7", ",")


def render_preview(model_type: str, card: dict, side: str, out_html: Path, dark: bool = False):
    if model_type == "mcq":
        tpl = MCQ_FRONT if side == "front" else MCQ_BACK
        opts = card.get("options", {})
        corr_norm = ", ".join(x.strip().upper() for x in str(card["correct"]).split(",") if x.strip())
        fields = {
            "CardID": card["id"],
            "Topic": _clean_topic(card),
            "QType": card["qtype"],
            "Source": _clean_source(card),
            "Question": _fmt_card_html(card["question"]),
            "OptionA": _fmt_card_html(opts.get("A", "")),
            "OptionB": _fmt_card_html(opts.get("B", "")),
            "OptionC": _fmt_card_html(opts.get("C", "")),
            "OptionD": _fmt_card_html(opts.get("D", "")),
            "OptionE": _fmt_card_html(opts.get("E", "")),
            "CorrectLetters": corr_norm,
            "Explanation": _fmt_card_html(card["explanation"]),
            "ExamTrap": _fmt_card_html(card.get("exam_trap", "")),
        }
    else:
        tpl = FREE_FRONT if side == "front" else FREE_BACK
        fields = {
            "CardID": card["id"],
            "Topic": _clean_topic(card),
            "QType": card["qtype"],
            "Source": _clean_source(card),
            "Question": _fmt_card_html(card["question"]),
            "Hint": _fmt_card_html(card.get("hint", "")),
            "ShortAnswer": _fmt_card_html(card["short_answer"]),
            "Explanation": _fmt_card_html(card.get("explanation", "")),
            "ExamTrap": _fmt_card_html(card.get("exam_trap", "")),
        }

    rendered = tpl
    for k, v in fields.items():
        if str(v).strip():
            rendered = rendered.replace("{{#" + k + "}}", "").replace("{{/" + k + "}}", "")
        else:
            rendered = re.sub(r"\{\{#" + k + r"\}\}.*?\{\{/" + k + r"\}\}", "", rendered, flags=re.S)
    for k, v in fields.items():
        rendered = rendered.replace("{{" + k + "}}", str(v))

    body_cls = "card nightMode" if dark else "card"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(card['id'])} ({side})</title>
<style>{SHARED_CSS}</style>
</head>
<body class="{body_cls}">
{rendered}
</body>
</html>"""
    out_html.write_text(doc, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Build ID1200 / ID1206 Anki deck (.apkg).")
    parser.add_argument("--previews", action="store_true", help="Also render HTML card previews into anki_previews/.")
    args = parser.parse_args()

    all_cards = []
    for cf in CARD_FILES:
        if not cf.exists():
            print(f"MISSING card file: {cf}", file=sys.stderr)
            sys.exit(1)
        data = json.loads(cf.read_text(encoding="utf-8"))
        print(f"Loaded {len(data):>3} cards from {cf.name}")
        all_cards.extend(data)

    errors = validate_cards(all_cards)
    if errors:
        print(f"\nVALIDATION FAILED ({len(errors)} errors):", file=sys.stderr)
        for e in errors[:40]:
            print("  -", e, file=sys.stderr)
        sys.exit(1)
    print(f"Validation PASSED: {len(all_cards)} total cards, 0 errors!")

    mcq_model = genanki.Model(
        stable_int_id("ID1200_OS_HT26_MCQ_Model_v1"),
        "ID1200 MCQ (Light Mode)",
        fields=[
            {"name": "CardID"},
            {"name": "Topic"},
            {"name": "QType"},
            {"name": "Source"},
            {"name": "Question"},
            {"name": "OptionA"},
            {"name": "OptionB"},
            {"name": "OptionC"},
            {"name": "OptionD"},
            {"name": "OptionE"},
            {"name": "CorrectLetters"},
            {"name": "Explanation"},
            {"name": "ExamTrap"},
        ],
        templates=[
            {
                "name": "MCQ Card",
                "qfmt": MCQ_FRONT,
                "afmt": MCQ_BACK,
            }
        ],
        css=SHARED_CSS,
    )

    free_model = genanki.Model(
        stable_int_id("ID1200_OS_HT26_FreeText_Model_v1"),
        "ID1200 Free-Text & Code (Light Mode)",
        fields=[
            {"name": "CardID"},
            {"name": "Topic"},
            {"name": "QType"},
            {"name": "Source"},
            {"name": "Question"},
            {"name": "Hint"},
            {"name": "ShortAnswer"},
            {"name": "Explanation"},
            {"name": "ExamTrap"},
        ],
        templates=[
            {
                "name": "Free-Text Card",
                "qfmt": FREE_FRONT,
                "afmt": FREE_BACK,
            }
        ],
        css=SHARED_CSS,
    )

    decks = {name: genanki.Deck(stable_int_id(name), name) for name in DECK_ORDER}
    counts = {name: {"mcq": 0, "free": 0} for name in DECK_ORDER}

    for c in all_cards:
        deck = decks[c["deck"]]
        norm_tags = set()
        deck_idx = DECK_ORDER.index(c["deck"]) + 1
        if deck_idx <= 3:
            norm_tags.add("mod::1")
        elif deck_idx <= 5:
            norm_tags.add("mod::2")
        elif deck_idx <= 7:
            norm_tags.add("mod::3")
            norm_tags.add("not-on-midterm")
        else:
            norm_tags.add("mod::4")
            norm_tags.add("not-on-midterm")

        src_low = (c.get("source", "") or "").lower()
        raw_tags_low = {t.lower() for t in c.get("tags", [])}
        if any(y in src_low for y in ("2023", "2024", "2025", "2026", "mock", "past-exam")):
            norm_tags.add("source::past-exam")
        if src_low.count("2025") + src_low.count("2026") + src_low.count("mock") >= 2 or "repeat" in src_low or "source::exam-repeat" in raw_tags_low:
            norm_tags.add("source::exam-repeat")
            norm_tags.add("priority::must-know")
        if "midterm" in src_low or any("midterm" in t and "not-on" not in t for t in raw_tags_low):
            norm_tags.add("source::midterm")
            norm_tags.add("priority::must-know")
        if "quiz" in src_low or any("quiz" in t for t in raw_tags_low):
            norm_tags.add("source::canvas-quiz")
        if ("practice" in src_low and "quiz" not in src_low and "midterm" not in src_low) or "predicted" in src_low or any("predicted" in t for t in raw_tags_low):
            norm_tags.add("source::predicted")
        if c.get("qtype") == "Formula & Concept" or "concept" in src_low or "formula" in src_low:
            norm_tags.add("source::formula-sheet")

        qtype_map = {
            "Single Choice": "type::single-choice",
            "Select ALL That Apply": "type::multi-select",
            "Code Output": "type::code",
            "Calculation": "type::calculation",
            "Short Answer": "type::short-answer",
            "Reasoning": "type::reasoning",
            "Formula & Concept": "type::formula-concept",
        }
        if c.get("qtype") in qtype_map:
            norm_tags.add(qtype_map[c["qtype"]])

        if any(p in raw_tags_low for p in ("priority::must-know", "high-priority", "priority::high-yield")):
            norm_tags.add("priority::must-know")
        if (c.get("exam_trap") or "").strip():
            norm_tags.add("flag::exam-trap")

        tags = sorted(norm_tags)
        guid = genanki.guid_for("ID1200_HT26_v1", c["id"])

        if c["card_type"] == "mcq":
            opts = c.get("options", {})
            corr_norm = ", ".join(x.strip().upper() for x in str(c["correct"]).split(",") if x.strip())
            note = genanki.Note(
                model=mcq_model,
                fields=[
                    c["id"],
                    _clean_topic(c),
                    c["qtype"],
                    _clean_source(c),
                    _fmt_card_html(c["question"]),
                    _fmt_card_html(opts.get("A", "")),
                    _fmt_card_html(opts.get("B", "")),
                    _fmt_card_html(opts.get("C", "")),
                    _fmt_card_html(opts.get("D", "")),
                    _fmt_card_html(opts.get("E", "")),
                    corr_norm,
                    _fmt_card_html(c["explanation"]),
                    _fmt_card_html(c.get("exam_trap", "")),
                ],
                tags=tags,
                guid=guid,
            )
            counts[c["deck"]]["mcq"] += 1
        else:
            note = genanki.Note(
                model=free_model,
                fields=[
                    c["id"],
                    _clean_topic(c),
                    c["qtype"],
                    _clean_source(c),
                    _fmt_card_html(c["question"]),
                    _fmt_card_html(c.get("hint", "")),
                    _fmt_card_html(c["short_answer"]),
                    _fmt_card_html(c["explanation"]),
                    _fmt_card_html(c.get("exam_trap", "")),
                ],
                tags=tags,
                guid=guid,
            )
            counts[c["deck"]]["free"] += 1

        deck.add_note(note)

    pkg = genanki.Package(list(decks.values()))
    pkg.write_to_file(str(APKG_PATH))
    print(f"\nWrote Anki package: {APKG_PATH} ({APKG_PATH.stat().st_size:,} bytes)")

    if args.previews:
        PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
        sample_mcq = next((c for c in all_cards if c["card_type"] == "mcq" and "," in c["correct"] and c.get("exam_trap")), None)
        if not sample_mcq:
            sample_mcq = next(c for c in all_cards if c["card_type"] == "mcq")
        sample_free = next((c for c in all_cards if c["card_type"] == "free" and "<pre>" in c["question"]), None)
        if not sample_free:
            sample_free = next(c for c in all_cards if c["card_type"] == "free")
        sample_svg = next((c for c in all_cards if "<svg" in c["question"]), None)
        sample_math = next((c for c in all_cards if c["id"] == "m2_098"), None)
        sample_formula = next((c for c in all_cards if c["id"] == "m1_092"), None)

        render_preview("mcq", sample_mcq, "front", PREVIEW_DIR / "mcq_front.html")
        render_preview("mcq", sample_mcq, "back", PREVIEW_DIR / "mcq_back.html")
        render_preview("free", sample_free, "front", PREVIEW_DIR / "free_front.html")
        render_preview("free", sample_free, "back", PREVIEW_DIR / "free_back.html")
        if sample_svg:
            render_preview(sample_svg["card_type"], sample_svg, "back", PREVIEW_DIR / "svg_back.html")
        if sample_math:
            render_preview(sample_math["card_type"], sample_math, "back", PREVIEW_DIR / "math_light.html", dark=False)
            render_preview(sample_math["card_type"], sample_math, "back", PREVIEW_DIR / "math_dark.html", dark=True)
        if sample_formula:
            render_preview(sample_formula["card_type"], sample_formula, "back", PREVIEW_DIR / "formula_light.html", dark=False)
        print(f"Saved HTML previews to {PREVIEW_DIR}")


if __name__ == "__main__":
    main()
