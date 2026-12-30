#!/usr/bin/env python3
"""Build the standalone HTML flashcard app from data/cards_mod*.json.

Output (default): index.html
"""
import argparse
import json
import re
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
ROOT = SCRIPTS_DIR.parent
DATA_DIR = ROOT / "data"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
from inline_math import MATH_CSS, format_inline_math, tighten_prose_hyphens
OUT_HTML = ROOT / "index.html"

CARD_FILES = [
    DATA_DIR / "cards_mod1.json",
    DATA_DIR / "cards_mod2.json",
    DATA_DIR / "cards_mod3.json",
    DATA_DIR / "cards_mod4.json",
]

DECK_ORDER = [
    "01 OS Intro, Processes & IPC",
    "02 Threads & Concurrency",
    "03 CPU Scheduling",
    "04 Main Memory & NUMA",
    "05 Virtual Memory & Demand Paging",
    "06 Synchronization",
    "07 Deadlocks",
    "08 I/O Subsystem & Mass Storage",
    "09 File Systems & Implementation",
]


def classify_origin(c: dict) -> str:
    src = (c.get("source", "") or "").lower()
    if any(y in src for y in ("2023", "2024", "2025", "2026", "mock", "past-exam")):
        return "past-exam"
    if "midterm" in src:
        return "midterm"
    if "quiz" in src:
        return "quiz"
    if "practice" in src or "predicted" in src:
        return "practice"
    return "concept"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ID1200 / ID1206 Operating Systems Flashcards</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns='http://www.w3.org/2000/svg'%20viewBox='0%200%2032%2032'%3E%3Cstyle%3Erect%7Bfill:%23141414%7Dtext%7Bfill:%23fff%7D@media%20(prefers-color-scheme:dark)%7Brect%7Bfill:%23ececef%7Dtext%7Bfill:%23141414%7D%7D%3C/style%3E%3Crect%20x='1.5'%20y='1.5'%20width='29'%20height='29'%20rx='7'/%3E%3Ctext%20x='16'%20y='21.2'%20text-anchor='middle'%20font-family='Inter,system-ui,-apple-system,BlinkMacSystemFont,sans-serif'%20font-size='14.5'%20font-weight='700'%20letter-spacing='-0.6'%3EOS%3C/text%3E%3C/svg%3E">
<style>
:root {
  color-scheme: light;
  --paper: #FFFFFF;
  --paper-tint: #FAFAFA;
  --ink: #141414;
  --ink-soft: #2E2E32;
  --ink-muted: #6B6B73;
  --rule: #E2E2E6;
  --rule-mid: #C4C4CC;
  --rule-strong: #26262A;
  --ok-bg: #F4F8F5;
  --ok-border: #86AD94;
  --ok-badge-bg: #E2EFE6;
  --ok-ink: #24573A;
  --ok-sub-border: #D4E3D9;
  --pick-bg: #F4F4F6;
  --pick-border: #18181B;
  --err-bg: #FAF4F5;
  --err-border: #C78F9B;
  --err-badge-bg: #F3E2E6;
  --err-ink: #8A3A4A;
  --code-bg: #F5F5F7;
  --on-pick: #FFFFFF;
  --on-ok: #FFFFFF;
  --on-err: #FFFFFF;
  --btn-primary-bg: #141414;
  --btn-primary-hover: #2C2C30;
  --btn-primary-ink: #FFFFFF;
  --surface-active: #FFFFFF;
  --rule-emphasis: #3F3F46;
  --focus-ring: #26262A;
  --menu-shadow: 0 6px 20px rgba(20, 20, 24, 0.08), 0 1px 2px rgba(20, 20, 24, 0.05);
  --chev: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Cpath d='M2.5 3.75 5 6.25 7.5 3.75' fill='none' stroke='%236B6B73' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --paper: #121214;
  --paper-tint: #1A1A1E;
  --ink: #ECECEF;
  --ink-soft: #C8C8CE;
  --ink-muted: #8E8E98;
  --rule: #2A2A30;
  --rule-mid: #3E3E48;
  --rule-strong: #D4D4DC;
  --ok-bg: #151F19;
  --ok-border: #2F5B42;
  --ok-badge-bg: #1E3528;
  --ok-ink: #9AC7AC;
  --ok-sub-border: #223B2D;
  --pick-bg: #222228;
  --pick-border: #E4E4E9;
  --err-bg: #211619;
  --err-border: #6B3440;
  --err-badge-bg: #361E24;
  --err-ink: #D89AA4;
  --code-bg: #1E1E24;
  --on-pick: #121214;
  --on-ok: #081A10;
  --on-err: #FFFFFF;
  --btn-primary-bg: #E4E4E9;
  --btn-primary-hover: #F4F4F6;
  --btn-primary-ink: #121214;
  --surface-active: #27272E;
  --rule-emphasis: #4A4A55;
  --focus-ring: #D4D4DC;
  --menu-shadow: 0 10px 28px rgba(0, 0, 0, 0.5), 0 1px 2px rgba(0, 0, 0, 0.4);
  --chev: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Cpath d='M2.5 3.75 5 6.25 7.5 3.75' fill='none' stroke='%238E8E98' stroke-width='1.3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
}

* { box-sizing: border-box; }

html, body {
  margin: 0;
  padding: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: "Inter Frozen", "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  font-size: 15px;
  line-height: 1.62;
  -webkit-font-smoothing: antialiased;
}

.page {
  max-width: 720px;
  margin: 0 auto;
  padding: 16px 20px 48px 20px;
}

/* Row 1: identity + utility icons */
.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  min-height: 32px;
}

.brand-wrap {
  display: flex;
  align-items: baseline;
  gap: 8px;
  min-width: 0;
  white-space: nowrap;
  overflow: hidden;
}

.brand {
  font-size: 14.5px;
  font-weight: 600;
  letter-spacing: -0.015em;
  color: var(--ink);
  overflow: hidden;
  text-overflow: ellipsis;
}

.brand-sub {
  font-size: 11.5px;
  color: var(--ink-muted);
  font-weight: 400;
}

.toolbar-icons {
  flex: 0 0 auto;
  display: flex;
  align-items: center;
  gap: 2px;
}

.icon-sep {
  width: 1px;
  height: 14px;
  margin: 0 5px;
  background: var(--rule);
}

.icon-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  min-width: 28px;
  height: 28px;
  padding: 0 6px;
  font-family: inherit;
  font-size: 12px;
  line-height: 1;
  color: var(--ink-soft);
  background: transparent;
  border: 1px solid transparent;
  border-radius: 5px;
  text-decoration: none;
  cursor: pointer;
  transition: background-color 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}

.icon-btn:hover {
  background: var(--paper-tint);
  color: var(--ink);
}

.icon-btn.active,
.icon-btn.active:hover {
  background: var(--surface-active);
  border-color: var(--rule-mid);
  color: var(--ink);
}

.icon-btn svg {
  width: 16px;
  height: 16px;
  flex: 0 0 auto;
  display: block;
}

#btn-hidden.is-empty svg { opacity: 0.6; }

.ib-count {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11px;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  color: var(--ink);
}

.ib-count:empty { display: none; }

/* Overflow menu */
.more-wrap { position: relative; }

.more-menu {
  position: absolute;
  top: calc(100% + 6px);
  right: 0;
  z-index: 40;
  width: 214px;
  padding: 4px;
  background: var(--paper);
  border: 1px solid var(--rule-mid);
  border-radius: 6px;
  box-shadow: var(--menu-shadow);
}

.more-menu[hidden] { display: none; }

.menu-item {
  display: flex;
  align-items: center;
  gap: 9px;
  width: 100%;
  height: 32px;
  padding: 0 9px;
  font-family: inherit;
  font-size: 13px;
  line-height: 1;
  text-align: left;
  color: var(--ink-soft);
  background: transparent;
  border: 0;
  border-radius: 4px;
  cursor: pointer;
}

.menu-item svg {
  width: 15px;
  height: 15px;
  flex: 0 0 auto;
  color: var(--ink-muted);
}

.menu-item:hover, .menu-item:focus-visible {
  background: var(--paper-tint);
  color: var(--ink);
}

.menu-item:hover svg, .menu-item:focus-visible svg { color: var(--ink); }

.menu-item.menu-danger,
.menu-item.menu-danger svg { color: var(--err-ink); }

.menu-item.menu-danger:hover,
.menu-item.menu-danger:focus-visible { background: var(--err-bg); }

.menu-state {
  margin-left: auto;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10.5px;
  font-weight: 600;
  line-height: 1;
  padding: 3px 6px;
  border-radius: 3px;
  border: 1px solid var(--rule-mid);
  color: var(--ink-muted);
  background: var(--paper-tint);
}

.menu-item.is-on .menu-state {
  background: var(--btn-primary-bg);
  color: var(--btn-primary-ink);
  border-color: var(--btn-primary-bg);
}

.menu-sep {
  height: 1px;
  margin: 4px 2px;
  background: var(--rule);
}

/* Tooltips */
[data-tip] { position: relative; }

[data-tip]::after {
  content: attr(data-tip);
  position: absolute;
  top: calc(100% + 6px);
  left: 50%;
  transform: translateX(-50%);
  z-index: 50;
  padding: 4px 7px;
  font-family: "Inter Frozen", "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  font-size: 11px;
  font-weight: 500;
  line-height: 1.2;
  letter-spacing: 0;
  white-space: nowrap;
  color: var(--paper);
  background: var(--ink);
  border-radius: 3px;
  pointer-events: none;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.12s ease, visibility 0s linear 0.12s;
}

.tip-right::after {
  left: auto;
  right: 0;
  transform: none;
}

@media (hover: hover) {
  [data-tip]:hover::after {
    opacity: 1;
    visibility: visible;
    transition: opacity 0.12s ease 220ms, visibility 0s linear 220ms;
  }

  [data-tip]:focus-visible::after {
    opacity: 1;
    visibility: visible;
    transition: none;
  }
}

#btn-more[aria-expanded="true"]::after { display: none; }

/* Focus */
button:focus-visible,
a:focus-visible,
select:focus-visible,
summary:focus-visible,
.opt-row:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 2px;
}

.stats {
  margin-left: auto;
  display: inline-flex;
  align-items: center;
  gap: 0 14px;
  min-width: 0;
  white-space: nowrap;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11.5px;
  font-variant-numeric: tabular-nums;
  color: var(--ink-muted);
}

.stats strong {
  color: var(--ink);
  font-weight: 600;
}

.stat-sep {
  display: inline-block;
  width: 1px;
  height: 11px;
  background: var(--rule-mid);
}

.exam-pill {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  height: 24px;
  padding: 0 7px;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11px;
  font-variant-numeric: tabular-nums;
  color: var(--ink-muted);
  background: transparent;
  border: 1px solid transparent;
  border-radius: 4px;
  cursor: pointer;
  white-space: nowrap;
  transition: background-color 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}

.exam-pill:hover {
  color: var(--ink);
  background: var(--paper-tint);
  border-color: var(--rule);
}

.exam-pill[hidden] { display: none; }

.exam-pill svg.ui-icon {
  width: 12px;
  height: 12px;
  flex: 0 0 auto;
}

/* Rows 2 + 3: study scope */
.controls {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-top: 6px;
}

.controls-row {
  display: flex;
  align-items: center;
  gap: 6px;
  min-width: 0;
}

.row-mode { gap: 12px; }

.controls select {
  -webkit-appearance: none;
  appearance: none;
  min-width: 0;
  height: 28px;
  padding: 0 20px 0 6px;
  font-family: inherit;
  font-size: 12px;
  line-height: 1;
  color: var(--ink-muted);
  background-color: transparent;
  background-image: var(--chev);
  background-repeat: no-repeat;
  background-position: right 6px center;
  background-size: 10px 10px;
  border: 1px solid transparent;
  border-radius: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  cursor: pointer;
  transition: background-color 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}

.controls select:hover {
  color: var(--ink);
  background-color: var(--paper-tint);
  border-color: var(--rule);
}

.controls select.is-set {
  color: var(--ink);
  font-weight: 550;
  background-color: var(--paper-tint);
  border-color: var(--rule);
}

.controls select option {
  font-weight: 400;
  background: var(--paper);
  color: var(--ink);
}

#f-deck { flex: 1.65 1 0; }
#f-type { flex: 0.95 1 0; }
#f-origin { flex: 1.05 1 0; }
#btn-shuffle { flex: 0 0 auto; }

/* Segmented study mode toggle */
.mode-toggle {
  flex: 0 0 auto;
  display: inline-flex;
  gap: 2px;
  padding: 2px;
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 5px;
}

.mode-toggle button {
  height: 24px;
  padding: 0 10px;
  font-family: inherit;
  font-size: 12.5px;
  font-weight: 500;
  line-height: 1;
  color: var(--ink-muted);
  background: transparent;
  border: 1px solid transparent;
  border-radius: 3.5px;
  cursor: pointer;
  transition: background-color 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}

.mode-toggle button:hover { color: var(--ink); }

.mode-toggle button.active,
.mode-toggle button.active:hover {
  color: var(--ink);
  font-weight: 550;
  background: var(--surface-active);
  border-color: var(--rule-mid);
}

/* Progress bar */
.progress-track {
  height: 2px;
  margin: 10px 0 18px 0;
  background: var(--rule);
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: var(--ink-soft);
  width: 0%;
  transition: width 0.2s ease;
}

/* Notice bars */
.undo-bar, .status-bar, .storage-notice {
  display: none;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 8px 12px;
  margin-bottom: 18px;
  background: var(--paper-tint);
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  font-size: 12.5px;
  color: var(--ink-soft);
}

.status-bar {
  border-left: 2.5px solid var(--rule-strong);
}

.storage-notice {
  border-left: 2.5px solid var(--rule-mid);
  color: var(--ink-muted);
}

.status-bar.is-error {
  background: var(--err-bg);
  border-left-color: var(--err-border);
  color: var(--err-ink);
}

.undo-bar.visible, .status-bar.visible, .storage-notice.visible {
  display: flex;
}

.undo-bar button, .status-bar button, .storage-notice button {
  flex: 0 0 auto;
  font-family: inherit;
  font-size: 12px;
  font-weight: 600;
  color: var(--ink);
  background: var(--paper);
  border: 1px solid var(--rule-mid);
  border-radius: 3px;
  padding: 3px 9px;
  cursor: pointer;
}

.undo-bar button:hover, .status-bar button:hover, .storage-notice button:hover {
  border-color: var(--rule-strong);
}

/* Reset confirmation bar */
.confirm-bar {
  display: none;
  flex-direction: column;
  gap: 10px;
  padding: 13px 15px;
  margin-bottom: 20px;
  background: var(--paper-tint);
  border: 1px solid var(--rule-mid);
  border-radius: 4px;
}

.confirm-bar.visible {
  display: flex;
}

.confirm-title {
  font-size: 13.5px;
  font-weight: 600;
  color: var(--ink);
}

.confirm-desc {
  font-size: 12.8px;
  color: var(--ink-soft);
  line-height: 1.5;
}

.confirm-note {
  font-size: 12px;
  color: var(--ink-muted);
}

.confirm-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.confirm-actions .btn {
  font-size: 12.5px;
  padding: 6px 12px;
}

/* Card shell */
.card-shell {
  min-width: 0;
}

.card-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 6px 14px;
  margin-bottom: 12px;
}

.meta-left {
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

.meta-qtype.multi {
  color: var(--ink);
  font-weight: 600;
  text-decoration: underline;
  text-underline-offset: 3px;
  text-decoration-color: var(--rule-mid);
}

.meta-srs {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10.5px;
  color: var(--ink-muted);
}

.meta-reviewed {
  display: inline-block;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 0.04em;
  color: var(--ink-soft);
  background: var(--code-bg);
  border: 1px solid var(--rule-mid);
  border-radius: 2px;
  padding: 0 5px;
  line-height: 1.5;
  vertical-align: baseline;
}

.source-tag {
  font-size: 11.5px;
  color: var(--ink-muted);
}

.question-box {
  font-size: 15.6px;
  font-weight: 450;
  color: var(--ink);
  margin-bottom: 20px;
}

.question-box p { margin: 0 0 10px 0; }
.question-box p:last-child { margin-bottom: 0; }

code {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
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
/*__MATH_CSS__*/

pre {
  margin: 14px 0;
  padding: 11px 12px;
  background: var(--paper-tint);
  border-top: 1px solid var(--rule-mid);
  border-bottom: 1px solid var(--rule-mid);
  overflow-x: auto;
  font-size: 13px;
  line-height: 1.5;
  color: var(--ink);
}

pre code {
  background: transparent;
  padding: 0;
  font-size: inherit;
}

.table-wrap {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 14px 0;
}

.table-wrap table {
  margin: 0;
  width: 100%;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 14px 0;
  font-size: 13.5px;
  font-variant-numeric: tabular-nums;
  border-top: 1.4px solid var(--rule-emphasis);
  border-bottom: 1.4px solid var(--rule-emphasis);
}

th, td {
  padding: 6.5px 10px;
  border: none;
  border-bottom: 1px solid var(--rule);
  text-align: left;
  color: var(--ink);
}

th {
  font-weight: 600;
  font-size: 12.5px;
  border-bottom: 1px solid var(--rule-emphasis);
}

tr:last-child td { border-bottom: none; }

#stage svg:not(.ui-icon) {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 14px auto;
}

:root[data-theme="dark"] #stage svg:not(.ui-icon) {
  filter: invert(0.91) hue-rotate(180deg);
  border-radius: 4px;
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
  cursor: pointer;
  transition: background-color 0.12s ease, border-color 0.12s ease, opacity 0.12s ease;
}

.revealed .opt-row { cursor: default; }

.opt-row:hover {
  border-color: var(--rule-mid);
  background: var(--paper-tint);
}

.revealed .opt-row:hover {
  border-color: var(--rule);
  background: var(--paper);
}

.opt-row:focus-visible {
  outline: 2px solid var(--rule-strong);
  outline-offset: 1px;
}

.opt-row.picked {
  background: var(--pick-bg);
  border-color: var(--pick-border);
}

.opt-row.picked .opt-badge {
  background: var(--pick-border);
  color: var(--on-pick);
  border-color: var(--pick-border);
}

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
}

details.hint-box summary {
  cursor: pointer;
  font-size: 12.5px;
  font-weight: 500;
  color: var(--ink-muted);
}

details.hint-box .hint-body {
  margin-top: 7px;
  font-size: 13.8px;
  color: var(--ink-soft);
  padding-left: 12px;
  border-left: 1.5px solid var(--rule-mid);
}

/* Revealed answer area */
.answer-area {
  margin-top: 26px;
}

.final-answer-box {
  background: var(--ok-bg);
  border-top: 1px solid var(--ok-border);
  border-bottom: 1px solid var(--ok-sub-border);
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

.final-answer-box .section-label { color: var(--ok-border); }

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

.explanation-box p { margin: 0 0 8px 0; }
.explanation-box p:last-child { margin-bottom: 0; }
.explanation-box ul, .explanation-box ol { margin: 6px 0 6px 18px; padding: 0; }
.explanation-box li { margin-bottom: 4px; }

.note-box {
  margin-top: 18px;
  font-size: 13.4px;
  color: var(--ink-muted);
  line-height: 1.55;
}

.note-title {
  font-weight: 600;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--ink-soft);
  margin-right: 7px;
}

/* Action bar */
.action-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-top: 26px;
  padding-top: 16px;
  border-top: 1px solid var(--rule);
}

.action-bar > .btn-group:last-child { margin-left: auto; }

.btn-group {
  display: flex;
  align-items: center;
  gap: 6px;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: 36px;
  padding: 0 14px;
  font-family: inherit;
  font-size: 13.5px;
  font-weight: 500;
  line-height: 1;
  border-radius: 5px;
  border: 1px solid var(--rule-mid);
  background: var(--paper);
  color: var(--ink);
  cursor: pointer;
  white-space: nowrap;
  transition: background-color 0.14s ease, border-color 0.14s ease, color 0.14s ease;
}

.btn:hover {
  border-color: var(--rule-strong);
  background: var(--paper-tint);
}

.btn:disabled {
  opacity: 0.35;
  cursor: default;
}

.btn svg.ui-icon {
  width: 14px;
  height: 14px;
  flex: 0 0 auto;
  display: block;
}

.btn-subtle {
  color: var(--ink-muted);
  border-color: var(--rule);
  font-size: 12.8px;
  padding: 0 11px;
}

.btn-subtle:hover {
  color: var(--ink);
  border-color: var(--rule-mid);
}

.btn-ghost {
  padding: 0 10px;
  color: var(--ink-soft);
  background: transparent;
  border-color: transparent;
}

.btn-ghost:hover {
  color: var(--ink);
  background: var(--paper-tint);
  border-color: transparent;
}

.btn-ghost:disabled,
.btn-ghost:disabled:hover {
  opacity: 0.3;
  background: transparent;
  border-color: transparent;
}

.btn-quiet {
  font-size: 12.8px;
  color: var(--ink-muted);
}

.btn-quiet:hover { color: var(--ink); }

.btn-primary,
.btn-good {
  color: var(--btn-primary-ink);
  background: var(--btn-primary-bg);
  border-color: var(--btn-primary-bg);
}

.btn-primary:hover,
.btn-good:hover {
  background: var(--btn-primary-hover);
  border-color: var(--btn-primary-hover);
}

.btn-again {
  color: var(--err-ink);
  background: transparent;
  border-color: var(--rule-mid);
}

.btn-again:hover {
  background: var(--err-bg);
  border-color: var(--err-border);
}

.btn-again.is-default {
  color: var(--on-err);
  background: var(--err-ink);
  border-color: var(--err-ink);
}

.btn-again.is-default:hover {
  background: color-mix(in srgb, var(--err-ink) 88%, #000);
  border-color: color-mix(in srgb, var(--err-ink) 88%, #000);
}

:root[data-theme="dark"] .btn-again.is-default {
  color: var(--btn-primary-ink);
}

:root[data-theme="dark"] .btn-again.is-default:hover {
  background: color-mix(in srgb, var(--err-ink) 88%, #fff);
  border-color: color-mix(in srgb, var(--err-ink) 88%, #fff);
}

.btn-good.is-secondary {
  color: var(--ink-soft);
  background: transparent;
  border-color: var(--rule-mid);
}

.btn-good.is-secondary:hover {
  color: var(--ink);
  background: var(--paper-tint);
  border-color: var(--rule-strong);
}

.btn-hard {
  color: var(--ink-soft);
  background: transparent;
  border-color: var(--rule-mid);
}

.btn-hard:hover {
  color: var(--ink);
  border-color: var(--rule-strong);
}

.btn-easy {
  color: var(--ok-ink);
  background: transparent;
  border-color: var(--rule-mid);
}

.btn-easy:hover {
  background: var(--ok-bg);
  border-color: var(--ok-border);
}

.srs-grades {
  display: grid;
  grid-template-columns: repeat(4, minmax(84px, 1fr));
  gap: 6px;
}

.btn-grade {
  gap: 6px;
  padding: 0 12px;
  font-size: 13px;
}

.btn-srs-grade {
  flex-direction: column;
  justify-content: center;
  gap: 3px;
  height: 46px;
  padding: 4px 12px;
}

.grade-main {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  line-height: 1.1;
}

.grade-key {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 17px;
  height: 17px;
  padding: 0 4px;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10px;
  font-weight: 600;
  line-height: 1;
  color: var(--ink-muted);
  background: transparent;
  border: 1px solid var(--rule-mid);
  border-radius: 3px;
  opacity: 0.9;
}

.btn-good .grade-key {
  color: var(--btn-primary-ink);
  border-color: currentColor;
  border-color: color-mix(in srgb, var(--btn-primary-ink) 34%, transparent);
  opacity: 0.85;
}

.btn-good.is-secondary .grade-key {
  color: var(--ink-muted);
  border-color: var(--rule-mid);
  opacity: 0.9;
}

.btn-again .grade-key {
  color: var(--err-ink);
  border-color: var(--err-border);
  border-color: color-mix(in srgb, var(--err-ink) 36%, transparent);
  opacity: 0.85;
}

.btn-again.is-default .grade-key {
  color: inherit;
  border-color: currentColor;
  border-color: color-mix(in srgb, currentColor 34%, transparent);
  opacity: 0.85;
}

.btn-easy .grade-key {
  color: var(--ok-ink);
  border-color: var(--ok-border);
  border-color: color-mix(in srgb, var(--ok-ink) 36%, transparent);
  opacity: 0.85;
}

.grade-ivl {
  font-family: inherit;
  font-variant-numeric: tabular-nums;
  font-size: 11px;
  font-weight: 450;
  line-height: 1.1;
  color: var(--ink-muted);
}

.btn-good .grade-ivl {
  color: var(--btn-primary-ink);
  opacity: 0.72;
}

.btn-good.is-secondary .grade-ivl {
  color: var(--ink-muted);
  opacity: 1;
}

.btn-again.is-default .grade-ivl {
  color: inherit;
  opacity: 0.78;
}

@media (hover: none) {
  .grade-key { display: none; }
}

.kbd-hint {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 18px;
  margin-top: 18px;
  font-size: 11.5px;
  color: var(--ink-muted);
  opacity: 0.72;
  transition: opacity 0.14s ease;
}

.kbd-hint:hover { opacity: 1; }

.kbd-item {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  white-space: nowrap;
}

.kbd-keys {
  display: inline-flex;
  align-items: center;
  gap: 3px;
}

kbd {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 18px;
  height: 18px;
  padding: 0 4px;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10px;
  font-weight: 600;
  line-height: 1;
  color: var(--ink-soft);
  background: transparent;
  border: 1px solid var(--rule);
  border-radius: 3px;
}

.kbd-dash {
  font-size: 10px;
  color: var(--rule-mid);
}

/* Hidden cards view */
.hidden-panel-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 10px;
  padding-bottom: 12px;
  margin-bottom: 16px;
  border-bottom: 1px solid var(--rule-emphasis);
}

.hidden-panel-head h2 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
}

.hidden-panel-sub {
  font-size: 13px;
  color: var(--ink-muted);
  margin: 0 0 16px 0;
}

.hidden-list {
  display: flex;
  flex-direction: column;
  border-top: 1px solid var(--rule);
}

.hidden-item {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 14px;
  padding: 12px 2px;
  border-bottom: 1px solid var(--rule);
}

.hidden-item-body {
  flex: 1;
  min-width: 0;
}

.hidden-item-meta {
  font-size: 10.8px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-muted);
  margin-bottom: 3px;
}

.hidden-item-q {
  font-size: 13.8px;
  color: var(--ink);
  line-height: 1.48;
  word-break: break-word;
}

.btn-restore {
  flex: 0 0 auto;
  font-family: inherit;
  font-size: 12.2px;
  font-weight: 500;
  padding: 5px 11px;
  border-radius: 3px;
  border: 1px solid var(--rule-mid);
  background: var(--paper);
  color: var(--ink);
  cursor: pointer;
  margin-top: 2px;
}

.btn-restore:hover {
  border-color: var(--rule-strong);
  background: var(--paper-tint);
}

/* SRS Settings view */
.settings-section {
  padding: 18px 0;
  border-bottom: 1px solid var(--rule);
}

.settings-section:first-of-type { padding-top: 4px; }
.settings-section:last-of-type { border-bottom: none; padding-bottom: 4px; }

.settings-sec-title {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--ink-soft);
  margin: 0 0 10px 0;
}

.settings-desc {
  font-size: 12.8px;
  color: var(--ink-muted);
  margin: 0 0 12px 0;
  line-height: 1.5;
}

.exam-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.settings-input {
  height: 32px;
  padding: 0 9px;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12.5px;
  font-variant-numeric: tabular-nums;
  color: var(--ink);
  background: var(--paper);
  border: 1px solid var(--rule-mid);
  border-radius: 4px;
  color-scheme: inherit;
}

.settings-input:focus {
  outline: 2px solid var(--focus-ring);
  outline-offset: 1px;
  border-color: var(--rule-strong);
}

.exam-status {
  margin-top: 8px;
  font-size: 12.5px;
  color: var(--ink-soft);
  line-height: 1.45;
}

.exam-status.is-muted { color: var(--ink-muted); }

.preset-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
}

.preset-btn {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 3px;
  padding: 10px 11px;
  text-align: left;
  font-family: inherit;
  color: var(--ink);
  background: var(--paper);
  border: 1px solid var(--rule);
  border-radius: 5px;
  cursor: pointer;
  transition: background-color 0.14s ease, border-color 0.14s ease;
}

.preset-btn:hover {
  background: var(--paper-tint);
  border-color: var(--rule-mid);
}

.preset-btn.active {
  background: var(--paper-tint);
  border-color: var(--rule-strong);
  box-shadow: inset 0 0 0 1px var(--rule-strong);
}

.preset-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--ink);
}

.preset-sub {
  font-size: 11.5px;
  color: var(--ink-muted);
}

.preset-meta {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10.8px;
  color: var(--ink-soft);
  margin-top: 2px;
}

.param-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px 18px;
}

.param-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.param-field label {
  font-size: 12.2px;
  font-weight: 500;
  color: var(--ink-soft);
  display: flex;
  justify-content: space-between;
  gap: 8px;
}

.param-unit {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11px;
  font-weight: 400;
  color: var(--ink-muted);
}

.param-field .settings-input { width: 100%; }

.preview-table {
  width: 100%;
  margin: 6px 0 0 0;
  font-size: 12.5px;
}

.preview-table td:not(:first-child),
.preview-table th:not(:first-child) {
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-variant-numeric: tabular-nums;
  text-align: right;
}

.algo-notes {
  margin: 12px 0 0 16px;
  padding: 0;
  font-size: 12.4px;
  color: var(--ink-muted);
  line-height: 1.55;
}

.algo-notes li { margin-bottom: 5px; }
.algo-notes li:last-child { margin-bottom: 0; }
.algo-notes strong { color: var(--ink-soft); font-weight: 600; }

.icon-btn.is-goal-done {
  color: var(--ok-ink);
}

.icon-btn.is-goal-done .ib-count {
  color: var(--ok-ink);
}

.daily-suggest-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  margin-top: 10px;
}

.daily-today-meta {
  font-size: 12.2px;
  color: var(--ink-muted);
}

.daily-today-meta strong {
  color: var(--ink-soft);
  font-weight: 600;
}

.btn-suggest {
  height: 28px;
  padding: 0 10px;
  font-size: 12px;
}

/* Formula modal */
.formula-backdrop {
  position: fixed;
  inset: 0;
  z-index: 90;
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding: 36px 16px;
  background: rgba(12, 12, 14, 0.42);
  overflow-y: auto;
}

:root[data-theme="dark"] .formula-backdrop {
  background: rgba(0, 0, 0, 0.64);
}

.formula-backdrop[hidden] { display: none; }

.formula-dialog {
  width: 100%;
  max-width: 680px;
  max-height: calc(100vh - 72px);
  display: flex;
  flex-direction: column;
  background: var(--paper);
  border: 1px solid var(--rule-mid);
  border-radius: 6px;
  box-shadow: var(--menu-shadow);
  overflow: hidden;
}

.formula-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 13px 18px;
  border-bottom: 1px solid var(--rule);
  flex: 0 0 auto;
}

.formula-head h2 {
  margin: 0;
  font-size: 14.5px;
  font-weight: 600;
  color: var(--ink);
}

.formula-head-sub {
  font-size: 11.5px;
  color: var(--ink-muted);
  margin-left: 8px;
  font-weight: 400;
}

.formula-body {
  padding: 14px 18px 18px 18px;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
}

.formula-group {
  margin-bottom: 16px;
}

.formula-group:last-child { margin-bottom: 0; }

.formula-group-title {
  font-size: 10.5px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--ink-muted);
  margin: 0 0 6px 0;
}

.formula-table {
  width: 100%;
  margin: 0;
  font-size: 13px;
}

.formula-table td {
  padding: 5.5px 8px;
  vertical-align: baseline;
}

.formula-table td:first-child {
  width: 34%;
  font-weight: 500;
  color: var(--ink-soft);
  white-space: nowrap;
}

.formula-table td:last-child {
  color: var(--ink);
  line-height: 1.5;
}

.formula-note {
  font-size: 11.8px;
  color: var(--ink-muted);
}

.pow-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 6px 14px;
  padding: 8px 10px;
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 4px;
  font-size: 12.6px;
}

.pow-item {
  display: flex;
  justify-content: space-between;
  gap: 6px;
  font-variant-numeric: tabular-nums;
}

.pow-units {
  margin-top: 8px;
  font-size: 12.4px;
  color: var(--ink-soft);
}

/* Sync code modal */
.sync-dialog {
  max-width: 480px;
  overflow: visible;
}

.sync-dialog .formula-body {
  overflow: visible;
}

@media (max-height: 460px) {
  .sync-dialog { overflow: hidden; }
  .sync-dialog .formula-body { overflow-y: auto; }
}

.sync-section + .sync-section {
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid var(--rule);
}

.sync-label-row {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 7px;
}

.sync-label {
  font-size: 10.5px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--ink-muted);
}

.sync-meta {
  font-size: 11.5px;
  color: var(--ink-muted);
  font-variant-numeric: tabular-nums;
  transition: color 0.12s;
}

.sync-meta.is-copied {
  color: var(--ok-ink);
  font-weight: 500;
}

.sync-bar {
  display: flex;
  align-items: stretch;
  height: 36px;
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 5px;
}

.sync-code-text {
  flex: 1 1 auto;
  min-width: 0;
  padding: 0 10px;
  display: block;
  line-height: 34px;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  color: var(--ink-soft);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  cursor: pointer;
  user-select: all;
}

.sync-code-text:hover {
  color: var(--ink);
}

.sync-icon-btn {
  position: relative;
  flex: 0 0 36px;
  width: 36px;
  height: 100%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  background: transparent;
  color: var(--ink-muted);
  border: none;
  border-left: 1px solid var(--rule);
  cursor: pointer;
  transition: background 0.12s, color 0.12s;
}

.sync-icon-btn:last-child {
  border-radius: 0 4px 4px 0;
}

.sync-icon-btn:hover:not(:disabled) {
  background: var(--paper);
  color: var(--ink);
}

.sync-icon-btn:disabled {
  opacity: 0.4;
  cursor: default;
}

.sync-icon-btn.is-done {
  color: var(--ok-ink);
}

.sync-icon-btn[hidden] { display: none; }

.sync-icon-btn svg.ui-icon {
  width: 15px;
  height: 15px;
}

.sync-load-bar {
  display: flex;
  align-items: stretch;
  gap: 8px;
}

.sync-input {
  flex: 1 1 auto;
  min-width: 0;
  height: 36px;
  padding: 0 10px;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  color: var(--ink);
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 5px;
  text-overflow: ellipsis;
}

.sync-input::placeholder {
  font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  color: var(--ink-muted);
}

.sync-input:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 1px;
  border-color: var(--rule-mid);
}

.sync-load-btn {
  flex: 0 0 auto;
  height: 36px;
  padding: 0 14px;
  font-size: 12.5px;
}

.sync-actions {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 10px;
}

.sync-actions .btn {
  height: 30px;
  padding: 0 12px;
  font-size: 12.5px;
}

.sync-err {
  margin-top: 6px;
  font-size: 12px;
  color: var(--err-ink);
}

.sync-err[hidden] { display: none; }

.sync-confirm {
  margin-top: 10px;
  padding: 12px;
  background: var(--paper-tint);
  border: 1px solid var(--rule-mid);
  border-radius: 5px;
}

.sync-confirm[hidden] { display: none; }

.sync-confirm-title {
  font-size: 13px;
  font-weight: 600;
  color: var(--ink);
  margin: 0 0 6px 0;
}

.sync-confirm-lines {
  font-size: 12.3px;
  line-height: 1.5;
  color: var(--ink-soft);
  font-variant-numeric: tabular-nums;
}

.sync-confirm-lines strong {
  color: var(--ink);
  font-weight: 600;
}

.sync-confirm-note {
  margin-top: 6px;
  font-size: 11.5px;
  color: var(--ink-muted);
}

.sync-foot {
  margin-top: 14px;
  font-size: 11.5px;
  color: var(--ink-muted);
  line-height: 1.45;
}

/* Help modal */
.help-dialog {
  max-width: 560px;
}

.help-mode-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.help-mode-card {
  padding: 10px 12px;
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 5px;
}

.help-mode-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--ink);
  margin-bottom: 3px;
}

.help-mode-card p {
  margin: 0;
  font-size: 12.5px;
  line-height: 1.48;
  color: var(--ink-soft);
}

.help-table td:first-child {
  width: 29%;
  color: var(--ink);
}

.help-table td:last-child {
  color: var(--ink-soft);
}

.help-table strong {
  color: var(--ink);
  font-weight: 600;
}

.help-kbd-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 7px 12px;
  padding: 9px 11px;
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 5px;
  font-size: 12.2px;
  color: var(--ink-soft);
}

.help-kbd-pair {
  display: flex;
  align-items: center;
  gap: 6px;
  white-space: nowrap;
}

.help-dialog kbd {
  color: var(--ink);
  background: var(--paper);
  border-color: var(--rule-mid);
}

/* Done / Caught-up box */
.done-box {
  padding: 28px 0;
  text-align: center;
}

.done-box h2 {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 8px 0;
}

.done-box p {
  color: var(--ink-muted);
  margin: 0 0 14px 0;
}

.caught-up-meta {
  display: inline-block;
  font-family: "IosevkaTerm Nerd Font Mono", "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12.5px;
  color: var(--ink-soft);
  background: var(--paper-tint);
  border: 1px solid var(--rule);
  border-radius: 3px;
  padding: 6px 12px;
  margin: 0 0 20px 0;
}

.done-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
}

@media (max-width: 600px) {
  .page { padding: 14px 14px 40px 14px; }
  .icon-btn { min-width: 30px; height: 30px; }
  .toolbar-icons { gap: 1px; }
  .formula-backdrop { padding: 14px 10px; }
  .formula-dialog { max-height: calc(100vh - 28px); }
  .formula-head { padding: 11px 14px; }
  .formula-head-sub { display: none; }
  .formula-body { padding: 12px 14px 14px 14px; }
  .formula-table td:first-child { width: auto; white-space: normal; }
  .pow-grid { grid-template-columns: repeat(2, 1fr); }
  .help-mode-grid { grid-template-columns: 1fr; }
  .help-kbd-grid { grid-template-columns: repeat(2, 1fr); }
  .row-filters { flex-wrap: wrap; }
  .controls select { height: 32px; border-color: var(--rule); }
  #f-deck { flex: 1 1 calc(100% - 40px); order: 0; }
  #btn-shuffle { order: 1; }
  #f-type { flex: 1 1 calc(47.5% - 4px); order: 2; }
  #f-origin { flex: 1 1 calc(52.5% - 4px); order: 2; }
  .card-shell { overflow-x: hidden; }
  .question-box table, .explanation-box table, .final-answer-content table, .hint-body table, .note-box table {
    max-width: 100%;
  }
  .question-box > table, .explanation-box > table, .final-answer-content > table, .hint-body > table, .note-box > table {
    display: block;
    overflow-x: auto;
    width: max-content;
    max-width: 100%;
  }
  .action-bar { flex-direction: column; align-items: stretch; }
  .action-bar > .btn-group:last-child { margin-left: 0; }
  .btn-group { flex-wrap: wrap; justify-content: space-between; }
  .btn-group.srs-grades { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
  .btn { flex: 1; text-align: center; }
  .btn-ghost, .formula-head .btn, .sync-load-btn { flex: 0 0 auto; }
  .kbd-hint { display: none; }
  .preset-grid { grid-template-columns: 1fr; }
  .param-grid { grid-template-columns: 1fr; }
}

@media (max-width: 640px) {
  .exam-pill { display: none; }
}

@media (max-width: 480px) {
  .brand-sub { display: none; }
}

@media (max-width: 440px) {
  .stats .st-opt { display: none; }
}

/* ── Hybrid Exam Paper Style ── */
.exam-gutter,
.opt-letter-exam,
.exam-answer-blank,
.exam-answer-row {
  display: none;
}

:root[data-style="exam"] {
  --exam-serif: "Times New Roman", "Liberation Serif", "Nimbus Roman", Times, Georgia, serif;
  --exam-mono: "Courier New", "Liberation Mono", "IosevkaTerm Nerd Font Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --exam-desk: #F2F1ED;
  --exam-paper: #FFFFFF;
  --exam-paper-border: #CFCBC2;
  --exam-paper-shadow: 0 1px 3px rgba(20, 20, 24, 0.05), 0 8px 24px rgba(20, 20, 24, 0.04);
  --exam-ink: #0B0B0C;
  --exam-ink-soft: #222224;
  --exam-ink-muted: #55555B;
  --exam-rule: #141416;
  --exam-rule-soft: #D6D3CC;
  --exam-ok: #14532D;
  --exam-ok-bg: #F3F8F5;
  --exam-ok-rule: #2E6B46;
  --exam-err: #991B1B;
  --exam-err-bg: #FDF4F4;
  --paper-tint: #EBE9E4;
  --rule: #DAD7CF;
  --rule-mid: #BFBBB1;
}

:root[data-theme="dark"][data-style="exam"] {
  --exam-desk: #0B0B0D;
  --exam-paper: #171715;
  --exam-paper-border: #302F2A;
  --exam-paper-shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
  --exam-ink: #ECEAE2;
  --exam-ink-soft: #D5D2C8;
  --exam-ink-muted: #9A988F;
  --exam-rule: #D4D1C7;
  --exam-rule-soft: #33322D;
  --exam-ok: #84CFA0;
  --exam-ok-bg: #15221A;
  --exam-ok-rule: #3F7A56;
  --exam-err: #E3868E;
  --exam-err-bg: #251618;
  --paper-tint: #17171B;
  --rule: #25252B;
  --rule-mid: #3A3A43;
}

:root[data-style="exam"],
:root[data-style="exam"] body {
  background: var(--exam-desk);
}

:root[data-style="exam"] .card-shell {
  background: var(--exam-paper);
  color: var(--exam-ink);
  border: 1px solid var(--exam-paper-border);
  box-shadow: var(--exam-paper-shadow);
  border-radius: 0;
  padding: 22px 30px 22px 30px;
}

:root[data-style="exam"] .card-shell .card-meta {
  padding-bottom: 11px;
  margin-bottom: 18px;
  border-bottom: 1px solid var(--exam-rule-soft);
}

:root[data-style="exam"] .card-shell .meta-topic {
  color: var(--exam-ink-soft);
}

:root[data-style="exam"] .card-shell .meta-left,
:root[data-style="exam"] .card-shell .meta-srs,
:root[data-style="exam"] .card-shell .source-tag {
  color: var(--exam-ink-muted);
}

:root[data-style="exam"] .card-shell .meta-qtype.multi {
  color: var(--exam-ink);
  text-decoration-color: var(--exam-rule-soft);
}

:root[data-style="exam"] .card-shell .meta-reviewed {
  background: transparent;
  border-color: var(--exam-rule-soft);
  color: var(--exam-ink-soft);
}

:root[data-style="exam"] .card-shell .question-box {
  font-family: var(--exam-serif);
  font-size: 16.5px;
  font-weight: 400;
  line-height: 1.52;
  color: var(--exam-ink);
  margin-bottom: 14px;
}

:root[data-style="exam"] .card-shell .math {
  font-family: var(--exam-serif);
  font-size: 1em;
}

:root[data-style="exam"] .card-shell .question-box code,
:root[data-style="exam"] .card-shell .options-list code,
:root[data-style="exam"] .card-shell .final-answer-content code,
:root[data-style="exam"] .card-shell .explanation-box code,
:root[data-style="exam"] .card-shell .note-box code,
:root[data-style="exam"] .card-shell .hint-body code {
  font-family: var(--exam-mono);
  font-size: 0.9em;
  color: var(--exam-ink);
  background: transparent;
  padding: 0 1px;
  border-radius: 0;
}

:root[data-style="exam"] .card-shell .final-answer-content code {
  color: inherit;
}

:root[data-style="exam"] .card-shell pre {
  margin: 12px 0;
  padding: 10px 12px;
  background: var(--exam-paper);
  border: 1px solid var(--exam-rule);
  border-radius: 0;
  font-family: var(--exam-mono);
  font-size: 12.8px;
  line-height: 1.48;
  color: var(--exam-ink);
}

:root[data-style="exam"] .card-shell pre code {
  font-size: inherit;
  padding: 0;
}

:root[data-theme="dark"][data-style="exam"] #stage svg:not(.ui-icon) {
  border-radius: 0;
}

:root[data-style="exam"] .card-shell table {
  border: 1px solid var(--exam-rule);
  font-family: var(--exam-serif);
  font-size: 14.5px;
  margin: 12px 0;
}

:root[data-style="exam"] .card-shell th,
:root[data-style="exam"] .card-shell td {
  border: 1px solid var(--exam-rule);
  padding: 5.5px 10px;
  color: var(--exam-ink);
}

:root[data-style="exam"] .card-shell th {
  font-size: 14px;
  font-weight: 700;
}

:root[data-style="exam"] .exam-answer-blank {
  display: inline-flex;
  align-items: baseline;
  gap: 4px;
  margin-left: 7px;
  white-space: nowrap;
}

:root[data-style="exam"] .exam-answer-row {
  display: block;
  margin: 10px 0 0 0;
  font-family: var(--exam-serif);
  font-size: 16.5px;
  color: var(--exam-ink);
}

:root[data-style="exam"] .exam-answer-line {
  display: inline-block;
  min-width: 72px;
  padding: 0 6px;
  border-bottom: 1px solid var(--exam-rule);
  text-align: center;
  font-family: var(--exam-serif);
  font-size: 15.5px;
  font-weight: 700;
  line-height: 1.24;
  color: var(--exam-ink);
}

:root[data-style="exam"] .exam-answer-line.is-empty {
  color: transparent;
  user-select: none;
}

:root[data-style="exam"] .exam-answer-line .ans-wrong {
  color: var(--exam-err);
  text-decoration: line-through;
  font-weight: 400;
  margin-right: 5px;
}

:root[data-style="exam"] .exam-answer-line .ans-right {
  color: var(--exam-ok);
  font-weight: 700;
}

:root[data-style="exam"] .card-shell .options-list {
  gap: 2px;
  padding-left: 22px;
  margin-top: 6px;
}

:root[data-style="exam"] .card-shell .opt-row {
  position: relative;
  align-items: baseline;
  gap: 8px;
  padding: 3px 6px 3px 2px;
  background: transparent !important;
  border: none !important;
  border-radius: 0;
}

:root[data-style="exam"] .card-shell .opt-row:hover {
  background: rgba(128, 128, 128, 0.08) !important;
}

:root[data-style="exam"] .card-shell.revealed .opt-row:hover {
  background: transparent !important;
}

:root[data-style="exam"] .card-shell .opt-badge {
  display: none;
}

:root[data-style="exam"] .card-shell .exam-gutter {
  display: inline-block;
  position: absolute;
  left: -20px;
  top: 3px;
  width: 16px;
  font-family: var(--exam-serif);
  font-size: 15px;
  font-weight: 700;
  text-align: center;
  line-height: 1.48;
}

:root[data-style="exam"] .card-shell .opt-letter-exam {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
  min-width: 26px;
  height: 23px;
  padding: 0 4px;
  font-family: var(--exam-serif);
  font-size: 16px;
  line-height: 1.2;
  color: var(--exam-ink);
  border: 1.5px solid transparent;
  border-radius: 999px;
  transition: border-color 0.1s ease, color 0.1s ease;
}

:root[data-style="exam"] .card-shell .opt-row.picked .opt-letter-exam {
  border-color: var(--exam-ink);
  font-weight: 700;
}

:root[data-style="exam"] .card-shell .opt-text {
  font-family: var(--exam-serif);
  font-size: 16px;
  line-height: 1.48;
  color: var(--exam-ink);
}

:root[data-style="exam"] .card-shell .opt-row.picked .opt-text {
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
}

:root[data-style="exam"] .card-shell .opt-row.is-correct .exam-gutter {
  color: var(--exam-ok);
}

:root[data-style="exam"] .card-shell .opt-row.is-correct .opt-letter-exam {
  border-color: var(--exam-ok);
  color: var(--exam-ok);
  font-weight: 700;
}

:root[data-style="exam"] .card-shell .opt-row.is-correct .opt-text {
  color: var(--exam-ok) !important;
  font-weight: 700;
  text-decoration: none;
}

:root[data-style="exam"] .card-shell .opt-row.is-wrong-pick .exam-gutter {
  color: var(--exam-err);
}

:root[data-style="exam"] .card-shell .opt-row.is-wrong-pick .opt-letter-exam {
  border-color: var(--exam-err);
  color: var(--exam-err);
}

:root[data-style="exam"] .card-shell .opt-row.is-wrong-pick .opt-text {
  color: var(--exam-err) !important;
  text-decoration: line-through;
}

:root[data-style="exam"] .card-shell .opt-row.is-dimmed {
  opacity: 0.5;
}

:root[data-style="exam"] .card-shell details.hint-box {
  margin-top: 14px;
}

:root[data-style="exam"] .card-shell details.hint-box summary,
:root[data-style="exam"] .card-shell details.hint-box .hint-body {
  font-family: var(--exam-serif);
  color: var(--exam-ink-muted);
}

:root[data-style="exam"] .card-shell details.hint-box summary {
  font-size: 14px;
}

:root[data-style="exam"] .card-shell details.hint-box .hint-body {
  font-size: 15px;
  color: var(--exam-ink-soft);
  border-left-color: var(--exam-rule-soft);
}

:root[data-style="exam"] .card-shell .answer-area {
  margin-top: 20px;
  padding-top: 14px;
  border-top: 1px dashed var(--exam-rule-soft);
}

:root[data-style="exam"] .card-shell .final-answer-box {
  background: var(--exam-ok-bg);
  border: 1.5px solid var(--exam-ok-rule);
  border-radius: 0;
  padding: 12px 15px;
  margin-bottom: 16px;
}

:root[data-style="exam"] .card-shell .final-answer-box .section-label {
  font-family: var(--exam-serif);
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: var(--exam-ok);
}

:root[data-style="exam"] .card-shell .final-answer-content {
  font-family: var(--exam-serif);
  font-size: 16px;
  font-weight: 400;
  line-height: 1.5;
  color: var(--exam-ok);
}

:root[data-style="exam"] .card-shell .explanation-box {
  border-left: 2px solid var(--exam-rule);
  padding-left: 14px;
  font-family: var(--exam-serif);
  font-size: 15.4px;
  line-height: 1.56;
  color: var(--exam-ink-soft);
}

:root[data-style="exam"] .card-shell .explanation-box .section-label {
  font-family: var(--exam-serif);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.05em;
  color: var(--exam-ink);
}

:root[data-style="exam"] .card-shell .key-inline {
  font-family: var(--exam-serif);
  font-size: 14px;
  font-weight: 700;
  color: var(--exam-ok);
}

:root[data-style="exam"] .card-shell .note-box {
  margin-top: 14px;
  font-family: var(--exam-serif);
  font-size: 14.5px;
  line-height: 1.5;
  color: var(--exam-ink-muted);
}

:root[data-style="exam"] .card-shell .note-title {
  font-family: var(--exam-serif);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.03em;
  color: var(--exam-ink);
}

:root[data-style="exam"] .card-shell .action-bar {
  margin-top: 24px;
  padding-top: 15px;
  border-top: 1px solid var(--exam-rule-soft);
}

:root[data-style="exam"] .card-shell .btn-ghost:hover {
  background: var(--exam-desk);
}

:root[data-theme="dark"][data-style="exam"] .card-shell .btn-ghost:hover {
  background: rgba(255, 255, 255, 0.06);
}

@media (max-width: 600px) {
  :root[data-style="exam"] .card-shell {
    padding: 18px 16px 18px 16px;
  }
  :root[data-style="exam"] .card-shell .options-list {
    padding-left: 18px;
  }
  :root[data-style="exam"] .card-shell .exam-gutter {
    left: -17px;
  }
}
</style>
</head>
<body>
<div class="page">
  <header class="topbar">
    <div class="brand-wrap">
      <span class="brand">ID1200 / ID1206 Operating Systems</span>
      <span class="brand-sub">Autumn 2026 (HT26)</span>
    </div>
    <div class="toolbar-icons">
      <button id="btn-formulas" class="icon-btn is-empty" type="button" aria-haspopup="dialog" aria-expanded="false" aria-label="Formula sheet" data-tip="Formula sheet"><span class="ib-icon" data-icon="sigma"></span></button>
      <button id="btn-goal" class="icon-btn is-empty" type="button" aria-pressed="false" aria-label="Daily goal and SRS settings" data-tip="Daily goal &amp; SRS settings"><span class="ib-icon" data-icon="target"></span><span class="ib-count"></span></button>
      <button id="btn-hidden" class="icon-btn is-empty" type="button" aria-pressed="false" aria-label="Hidden cards (0)" data-tip="Hidden cards (0)"><span class="ib-icon" data-icon="eyeOff"></span><span class="ib-count"></span></button>
      <div class="more-wrap" id="more-wrap">
        <button id="btn-more" class="icon-btn tip-right" type="button" aria-haspopup="menu" aria-expanded="false" aria-controls="more-menu" aria-label="More actions" data-tip="More actions"><span class="ib-icon" data-icon="more"></span></button>
        <div class="more-menu" id="more-menu" role="menu" aria-label="Study and progress actions" hidden>
          <button id="btn-exam-style" class="menu-item" type="button" role="menuitemcheckbox" aria-checked="false" tabindex="-1"><span class="ib-icon" data-icon="examPaper"></span><span>Exam style</span><span class="menu-state" id="exam-style-state" aria-hidden="true">Off</span></button>
          <button id="btn-srs-settings" class="menu-item" type="button" role="menuitem" tabindex="-1"><span class="ib-icon" data-icon="sliders"></span><span>SRS settings&hellip;</span></button>
          <button id="btn-help" class="menu-item" type="button" role="menuitem" tabindex="-1"><span class="ib-icon" data-icon="help"></span><span>Help</span></button>
          <div class="menu-sep" role="separator"></div>
          <button id="btn-sync" class="menu-item" type="button" role="menuitem" tabindex="-1"><span class="ib-icon" data-icon="sync"></span><span>Sync code&hellip;</span></button>
          <button id="btn-export" class="menu-item" type="button" role="menuitem" tabindex="-1"><span class="ib-icon" data-icon="download"></span><span>Export progress (.json)</span></button>
          <button id="btn-import" class="menu-item" type="button" role="menuitem" tabindex="-1"><span class="ib-icon" data-icon="upload"></span><span>Import progress (.json)</span></button>
          <div class="menu-sep" role="separator"></div>
          <button id="btn-reset" class="menu-item menu-danger" type="button" role="menuitem" tabindex="-1"><span class="ib-icon" data-icon="reset"></span><span>Reset progress&hellip;</span></button>
        </div>
      </div>
      <span class="icon-sep" aria-hidden="true"></span>
      <a id="btn-github" class="icon-btn tip-right" href="https://github.com/cardaria/id1200-prep" target="_blank" rel="noopener noreferrer" aria-label="GitHub repository" data-tip="GitHub repository"><span class="ib-icon" data-icon="github"></span></a>
      <button id="btn-theme" class="icon-btn tip-right" type="button" aria-pressed="false" aria-label="Switch to dark mode" data-tip="Switch to dark mode"></button>
    </div>
  </header>
  <input id="file-import" type="file" accept=".json,application/json" style="display:none">

  <div class="controls">
    <div class="controls-row row-mode">
      <div class="mode-toggle" role="group" aria-label="Study mode">
        <button id="btn-mode-srs" type="button" aria-pressed="true">SRS Mode</button>
        <button id="btn-mode-cram" type="button" aria-pressed="false">Free Cram</button>
      </div>
      <button id="btn-exam-pill" class="exam-pill" type="button" hidden aria-label="Edit exam date and SRS settings"></button>
      <div class="stats" id="stats" aria-live="off"></div>
    </div>
    <div class="controls-row row-filters">
      <select id="f-deck" aria-label="Chapter filter"></select>
      <select id="f-type" aria-label="Question type filter"></select>
      <select id="f-origin" aria-label="Source filter"></select>
      <button id="btn-shuffle" class="icon-btn tip-right" type="button" aria-pressed="false" aria-label="Shuffle order" data-tip="Shuffle: Off"><span class="ib-icon" data-icon="shuffle"></span></button>
    </div>
  </div>

  <div class="progress-track"><div class="progress-fill" id="progress-fill"></div></div>

  <div class="storage-notice" id="storage-notice" role="status">
    <span>Browser storage is disabled (private mode). Use Export to save progress.</span>
    <button id="btn-storage-dismiss" type="button">Dismiss</button>
  </div>

  <div class="status-bar" id="status-bar" role="status" aria-live="polite">
    <span id="status-text"></span>
    <button id="btn-status-dismiss" type="button">Dismiss</button>
  </div>

  <div class="undo-bar" id="undo-bar">
    <span id="undo-text"></span>
    <button id="btn-undo" type="button">Undo</button>
  </div>

  <div class="confirm-bar" id="confirm-bar" role="dialog" aria-label="Reset progress confirmation">
    <div class="confirm-title" id="confirm-title">Reset study progress</div>
    <div class="confirm-desc" id="confirm-desc"></div>
    <div class="confirm-actions" id="confirm-actions"></div>
    <div class="confirm-note" id="confirm-note"></div>
  </div>

  <main id="stage"></main>

  <div class="kbd-hint" id="kbd-hint" aria-label="Keyboard shortcuts"></div>
</div>

<div class="formula-backdrop" id="formula-modal" role="dialog" aria-modal="true" aria-labelledby="formula-title" hidden>
  <div class="formula-dialog">
    <div class="formula-head">
      <div><h2 id="formula-title" style="display:inline">Formula Reference</h2><span class="formula-head-sub">Closed&#8208;book exam (study reference only)</span></div>
      <button class="btn btn-subtle" id="btn-formulas-close" type="button" style="height:28px;padding:0 10px;font-size:12px;">Close</button>
    </div>
    <div class="formula-body">
      <div class="formula-group">
        <div class="formula-group-title">Module 1: Processes, Threads &amp; CPU Scheduling</div>
        <table class="formula-table">
          <tbody>
            <tr><td><code>fork()</code> Process Count</td><td><span class="math">2<sup><var>n</var></sup></span> total processes <span class="formula-note">(for <span class="math"><var>n</var></span> sequential unconditional calls)</span></td></tr>
            <tr><td>CPU Utilization</td><td><span class="math"><var>U</var> = Busy Time / Total Time</span></td></tr>
            <tr><td>Amdahl&rsquo;s Law</td><td><span class="math">Speedup(<var>N</var>) &le; 1 / (<var>S</var> + (1 &minus; <var>S</var>) / <var>N</var>)</span> <span class="formula-note">(ceiling <span class="math">1 / <var>S</var></span>)</span></td></tr>
            <tr><td>Scheduling Metrics</td><td><span class="math">TAT = <var>T</var><sub>comp</sub> &minus; <var>T</var><sub>arr</sub></span>, &ensp;<span class="math">WT = TAT &minus; BT</span>, &ensp;<span class="math">RT = <var>T</var><sub>first</sub> &minus; <var>T</var><sub>arr</sub></span></td></tr>
            <tr><td>SJF Burst Prediction</td><td><span class="math"><var>&tau;</var><sub><var>n</var>+1</sub> = <var>&alpha;</var> &times; <var>t</var><sub><var>n</var></sub> + (1 &minus; <var>&alpha;</var>) &times; <var>&tau;</var><sub><var>n</var></sub></span> <span class="formula-note">(<span class="math">0 &le; <var>&alpha;</var> &le; 1</span>)</span></td></tr>
          </tbody>
        </table>
      </div>

      <div class="formula-group">
        <div class="formula-group-title">Module 2: Main Memory &amp; Virtual Memory</div>
        <table class="formula-table">
          <tbody>
            <tr><td>Page Translation</td><td><span class="math"><var>p</var> = &lfloor;LA / PageSize&rfloor;</span>, &ensp;<span class="math"><var>d</var> = LA mod PageSize</span>, &ensp;<span class="math">PA = Frame &times; PageSize + <var>d</var></span></td></tr>
            <tr><td>Internal Fragmentation</td><td><span class="math">(Allocated &minus; Requested) / Allocated</span> <span class="formula-note">(avg <span class="math">&approx; 0.5 &times; PageSize</span>)</span></td></tr>
            <tr><td>Multi&#8208;Level Paging Split</td><td><span class="math"><var>d</var> = log<sub>2</sub>(PageSize)</span>, &ensp;<span class="math"><var>b</var><sub>lvl</sub> = <var>d</var> &minus; log<sub>2</sub>(PTESize)</span> <span class="formula-note">(fill inner levels first)</span></td></tr>
            <tr><td>2&#8208;Level TLB EAT</td><td><span class="math">EAT = <var>h</var><sub>1</sub><var>t</var><sub>1</sub> + (1 &minus; <var>h</var><sub>1</sub>)<var>h</var><sub>2</sub>(<var>t</var><sub>1</sub> + <var>t</var><sub>2</sub>) + (1 &minus; <var>h</var><sub>1</sub>)(1 &minus; <var>h</var><sub>2</sub>)(<var>t</var><sub>1</sub> + <var>t</var><sub>2</sub> + <var>t</var><sub>mem</sub>)</span><br><span class="formula-note">Shortcut (translation only): <span class="math"><var>t</var><sub>1</sub> + (1 &minus; <var>h</var><sub>1</sub>)<var>t</var><sub>2</sub> + (1 &minus; <var>h</var><sub>1</sub>)(1 &minus; <var>h</var><sub>2</sub>)<var>t</var><sub>mem</sub></span></span></td></tr>
            <tr><td>Demand&#8208;Paging EAT</td><td><span class="math">EAT = (1 &minus; <var>p</var>) &times; <var>t</var><sub>mem</sub> + <var>p</var> &times; <var>t</var><sub>fault</sub></span><br><span class="formula-note">Max fault rate: <span class="math"><var>p</var> &le; (EAT<sub>max</sub> &minus; <var>t</var><sub>mem</sub>) / (<var>t</var><sub>fault</sub> &minus; <var>t</var><sub>mem</sub>)</span></span></td></tr>
            <tr><td>Proportional Frames</td><td><span class="math"><var>a</var><sub><var>i</var></sub> = <var>N</var> &times; (<var>S</var><sub><var>i</var></sub> / <var>S</var><sub>total</sub>)</span></td></tr>
          </tbody>
        </table>
      </div>

      <div class="formula-group">
        <div class="formula-group-title">Module 3: Synchronization &amp; Deadlocks</div>
        <table class="formula-table">
          <tbody>
            <tr><td>Banker&rsquo;s Need Matrix</td><td><code>Need[i][k] = Max[i][k] &minus; Allocation[i][k]</code></td></tr>
            <tr><td>Safe&#8208;Sequence Rule</td><td><span class="math">Need(<var>P</var><sub><var>i</var></sub>) &le; Available + &Sigma;<sub><var>j</var>=1..<var>i</var>&minus;1</sub> Allocation(<var>P</var><sub><var>j</var></sub>)</span></td></tr>
            <tr><td>Semaphore Blocked Count</td><td>When <code>S.value &lt; 0</code>, <span class="math">|S.value|</span> processes wait in queue</td></tr>
          </tbody>
        </table>
      </div>

      <div class="formula-group">
        <div class="formula-group-title">Module 4: I/O, Mass Storage &amp; File Systems</div>
        <table class="formula-table">
          <tbody>
            <tr><td>HDD Latency &amp; MTTF</td><td><span class="math"><var>t</var><sub>access</sub> = <var>t</var><sub>seek</sub> + <var>t</var><sub>rot</sub> + <var>t</var><sub>xfer</sub></span>, &ensp;<span class="math">MTTF<sub>array</sub> = MTTF / <var>N</var></span></td></tr>
            <tr><td>NAND GC Write</td><td><span class="math"><var>t</var><sub>GC</sub> = 2<var>k</var> &times; <var>t</var><sub>copy</sub> + <var>t</var><sub>erase</sub> + <var>t</var><sub>write</sub></span> <span class="formula-note">(<span class="math"><var>k</var></span> valid pages relocated)</span></td></tr>
            <tr><td>Unix Combined Inode</td><td><span class="math"><var>k</var> = BlockSize / PtrSize</span>, &ensp;<span class="math">MaxSize = (12 + <var>k</var> + <var>k</var><sup>2</sup> + <var>k</var><sup>3</sup>) &times; BlockSize</span></td></tr>
            <tr><td>Free&#8208;Space Bitmap</td><td><span class="math">BitmapBytes = (DiskSize / BlockSize) / 8</span></td></tr>
          </tbody>
        </table>
      </div>

      <div class="formula-group">
        <div class="formula-group-title">Powers of Two &amp; Unit Shortcuts (No Calculator)</div>
        <div class="pow-grid">
          <div class="pow-item"><span class="math">2<sup>10</sup></span><span>1 KB (1,024)</span></div>
          <div class="pow-item"><span class="math">2<sup>12</sup></span><span>4 KB (4,096)</span></div>
          <div class="pow-item"><span class="math">2<sup>14</sup></span><span>16 KB</span></div>
          <div class="pow-item"><span class="math">2<sup>16</sup></span><span>64 KB</span></div>
          <div class="pow-item"><span class="math">2<sup>20</sup></span><span>1 MB</span></div>
          <div class="pow-item"><span class="math">2<sup>30</sup></span><span>1 GB</span></div>
          <div class="pow-item"><span class="math">2<sup>32</sup></span><span>4 GB</span></div>
          <div class="pow-item"><span class="math">2<sup>40</sup></span><span>1 TB</span></div>
          <div class="pow-item"><span class="math">2<sup>42</sup></span><span>4 TB</span></div>
        </div>
        <div class="pow-units">
          <strong>Units:</strong> <span class="math">1 s = 10<sup>3</sup> ms = 10<sup>6</sup> &mu;s = 10<sup>9</sup> ns</span> &ensp;&vert;&ensp; <strong>Hex:</strong> 1 hex digit = 4 bits (3 hex digits = 12&#8208;bit 4 KB offset)
        </div>
      </div>
    </div>
  </div>
</div>

<div class="formula-backdrop" id="sync-modal" role="dialog" aria-modal="true" aria-labelledby="sync-title" hidden>
  <div class="formula-dialog sync-dialog">
    <div class="formula-head">
      <h2 id="sync-title">Sync Code</h2>
      <button class="btn btn-subtle" id="btn-sync-close" type="button" style="height:28px;padding:0 10px;font-size:12px;">Close</button>
    </div>
    <div class="formula-body">
      <div class="sync-section">
        <div class="sync-label-row">
          <span class="sync-label">Your progress</span>
          <span class="sync-meta" id="sync-meta" aria-live="polite"></span>
        </div>
        <div class="sync-bar">
          <div class="sync-code-text" id="sync-out" role="button" tabindex="0" aria-label="Your sync code, click to copy"></div>
          <button class="sync-icon-btn tip-right" id="btn-sync-copy-code" type="button" aria-label="Copy sync code" data-tip="Copy code"></button>
          <button class="sync-icon-btn tip-right" id="btn-sync-copy-link" type="button" aria-label="Copy sync link" data-tip="Copy link"></button>
        </div>
      </div>

      <div class="sync-section">
        <div class="sync-label-row">
          <label class="sync-label" for="sync-in">Load from another device</label>
        </div>
        <div class="sync-load-bar">
          <input class="sync-input" id="sync-in" type="text" autocomplete="off" spellcheck="false" placeholder="Paste sync code or link...">
          <button class="btn btn-subtle sync-load-btn" id="btn-sync-load" type="button">Load</button>
        </div>
        <div class="sync-err" id="sync-err" role="alert" hidden></div>
        <div class="sync-confirm" id="sync-confirm" hidden>
          <div class="sync-confirm-title">Replace browser progress?</div>
          <div class="sync-confirm-lines" id="sync-confirm-body"></div>
          <div class="sync-confirm-note">This overwrites local progress saved in this browser.</div>
          <div class="sync-actions">
            <button class="btn btn-subtle" id="btn-sync-cancel" type="button">Cancel</button>
            <button class="btn btn-primary" id="btn-sync-apply" type="button">Replace progress</button>
          </div>
        </div>
      </div>

      <div class="sync-foot">Progress is stored inside the code itself. No account or server required.</div>
    </div>
  </div>
</div>

<div class="formula-backdrop" id="help-modal" role="dialog" aria-modal="true" aria-labelledby="help-title" hidden>
  <div class="formula-dialog help-dialog">
    <div class="formula-head">
      <div><h2 id="help-title" style="display:inline">Help</h2><span class="formula-head-sub">Quick guide</span></div>
      <button class="btn btn-subtle" id="btn-help-close" type="button" style="height:28px;padding:0 10px;font-size:12px;">Close</button>
    </div>
    <div class="formula-body">
      <div class="formula-group">
        <div class="formula-group-title">Study Modes</div>
        <div class="help-mode-grid">
          <div class="help-mode-card">
            <div class="help-mode-name">SRS Mode</div>
            <p>Spaced repetition. Cards you miss return quickly; cards you know space out over days.</p>
          </div>
          <div class="help-mode-card">
            <div class="help-mode-name">Free Cram</div>
            <p>One linear pass through the current filter without changing your SRS schedule.</p>
          </div>
        </div>
      </div>

      <div class="formula-group">
        <div class="formula-group-title">How It Works</div>
        <table class="formula-table help-table">
          <tbody>
            <tr><td>Answering MCQs</td><td>Pick options before revealing, or leave them blank to answer in your head. If a pick is wrong, <kbd>Space</kbd> defaults to <strong>Again</strong> (press <kbd>2</kbd>&ndash;<kbd>4</kbd> to override).</td></tr>
            <tr><td>Exam date</td><td>Set an exam date in <strong>SRS settings</strong> so reviews compress before exam day instead of scheduling past it.</td></tr>
            <tr><td>Daily limits</td><td>Cap new cards per day or set a daily review goal in <strong>SRS settings</strong>. Due reviews stay unlimited.</td></tr>
            <tr><td>Exam style</td><td>Formats cards like a printed KTH exam sheet.</td></tr>
            <tr><td>Hidden cards</td><td><strong>Never show again</strong> removes a card from queues; restore it anytime from the eye icon.</td></tr>
            <tr><td>Saving &amp; sync</td><td>Saved locally in this browser. Use <strong>Sync code</strong> to move between devices, or <strong>Export (.json)</strong> for backups.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="formula-group">
        <div class="formula-group-title">Shortcuts</div>
        <div class="help-kbd-grid">
          <div class="help-kbd-pair"><span class="kbd-keys"><kbd>A</kbd><span class="kbd-dash">&ndash;</span><kbd>E</kbd></span><span>Pick option</span></div>
          <div class="help-kbd-pair"><span class="kbd-keys"><kbd>Space</kbd></span><span>Reveal / Grade</span></div>
          <div class="help-kbd-pair"><span class="kbd-keys"><kbd>1</kbd><span class="kbd-dash">&ndash;</span><kbd>4</kbd></span><span>Rate card</span></div>
          <div class="help-kbd-pair"><span class="kbd-keys"><kbd>H</kbd></span><span>Hide card</span></div>
          <div class="help-kbd-pair"><span class="kbd-keys"><kbd>&larr;</kbd><kbd>&rarr;</kbd></span><span>Prev / Next</span></div>
          <div class="help-kbd-pair"><span class="kbd-keys"><kbd>Esc</kbd></span><span>Close</span></div>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
const CARDS = /*__DATA_JSON__*/;
const DECKS = /*__DECKS_JSON__*/;
const STORE_KEY = "id1200_web_fc_v3";
const LEGACY_STORE_KEY = "id1200_web_fc_v2";
const EXPORT_SCHEMA = "id1200-os-flashcards-v2";

const DEFAULT_EASE = 2.3;
const MIN_EASE = 1.3;
const MAX_EASE = 3.0;
const LEARN_AHEAD_MIN = 15;
const MAX_HISTORY_KEEP = 100;
const EARLY_STUDY_BATCH = 20;

const SRS_PRESETS = {
  standard: {
    label: "Exam Week",
    desc: "Default (5\u201314 days)",
    againMin: 1,
    goodStepMin: 10,
    gradHours: 12,
    easyHours: 24,
    startEase: 2.3,
    intervalMod: 1.0,
    maxDays: 30,
    learnAheadMin: 15
  },
  intensive: {
    label: "Intensive",
    desc: "Tight cram (1\u20134 days)",
    againMin: 1,
    goodStepMin: 8,
    gradHours: 4,
    easyHours: 10,
    startEase: 1.9,
    intervalMod: 0.7,
    maxDays: 7,
    learnAheadMin: 15
  },
  longterm: {
    label: "Long\u2010Term",
    desc: "Classic Anki (2+ weeks)",
    againMin: 1,
    goodStepMin: 10,
    gradHours: 24,
    easyHours: 72,
    startEase: 2.5,
    intervalMod: 1.0,
    maxDays: 60,
    learnAheadMin: 20
  }
};

function defaultSrsConfig() {
  return {
    examDate: "",
    newPerDay: 0,
    dailyGoal: 0,
    againMin: 1,
    goodStepMin: 10,
    gradHours: 12,
    easyHours: 24,
    startEase: DEFAULT_EASE,
    intervalMod: 1.0,
    maxDays: 30,
    learnAheadMin: LEARN_AHEAD_MIN
  };
}

function getLocalDateKey(nowMs) {
  const d = new Date(typeof nowMs === "number" ? nowMs : Date.now());
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, "0");
  const day = String(d.getDate()).padStart(2, "0");
  return `${y}-${m}-${day}`;
}

function defaultDaily(nowMs) {
  return { date: getLocalDateKey(nowMs), newStudied: 0, reviews: 0, extraNew: 0 };
}

function sanitizeDaily(raw, nowMs) {
  const today = getLocalDateKey(nowMs);
  if (!raw || typeof raw !== "object" || Array.isArray(raw) || raw.date !== today) {
    return { date: today, newStudied: 0, reviews: 0, extraNew: 0 };
  }
  const nNew = toFiniteNumber(raw.newStudied);
  const nRev = toFiniteNumber(raw.reviews);
  const nExt = toFiniteNumber(raw.extraNew);
  return {
    date: today,
    newStudied: Number.isFinite(nNew) ? clamp(Math.floor(nNew), 0, 100000) : 0,
    reviews: Number.isFinite(nRev) ? clamp(Math.floor(nRev), 0, 100000) : 0,
    extraNew: Number.isFinite(nExt) ? clamp(Math.floor(nExt), 0, 100000) : 0
  };
}

function ensureTodayDaily(nowMs) {
  const today = getLocalDateKey(nowMs);
  if (!state.daily || state.daily.date !== today) {
    state.daily = { date: today, newStudied: 0, reviews: 0, extraNew: 0 };
  }
  return state.daily;
}

function detectSystemTheme() {
  try {
    if (typeof window !== "undefined" && window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
      return "dark";
    }
  } catch (e) {}
  return "light";
}

let state = {
  mode: "srs",
  theme: detectSystemTheme(),
  examStyle: false,
  deck: "all",
  type: "all",
  origin: "all",
  shuffle: false,
  hidden: [],
  srs: {},
  srsConfig: defaultSrsConfig(),
  daily: defaultDaily(),
  cramDone: [],
  stats: { reviews: 0, correct: 0 },
  view: "study",
  srsQueue: [],
  srsPos: 0,
  srsMaxPos: 0,
  srsEarly: false,
  cramQueue: [],
  cramPos: 0,
  cramMaxPos: 0,
  cramDoneCount: 0,
  cramAgainCount: 0,
  sessionHistory: { srs: [], cram: [] },
  revealed: false,
  picked: {},
  lastHidden: null,
  hiddenRestored: false,
  resetOpen: false,
  statusMsg: null,
  statusError: false,
  storageNoticeVisible: false
};

// Apply saved or system theme and exam style before first render
try {
  const bootRaw = localStorage.getItem(STORE_KEY);
  if (bootRaw) {
    const bootSaved = JSON.parse(bootRaw);
    if (bootSaved && (bootSaved.theme === "dark" || bootSaved.theme === "light")) {
      state.theme = bootSaved.theme;
    }
    if (bootSaved && typeof bootSaved.examStyle === "boolean") {
      state.examStyle = bootSaved.examStyle;
    }
  }
} catch (e) {}
if (state.theme === "dark" && typeof document !== "undefined" && document.documentElement) {
  document.documentElement.setAttribute("data-theme", "dark");
}
if (state.examStyle && typeof document !== "undefined" && document.documentElement) {
  document.documentElement.setAttribute("data-style", "exam");
}

const elModeSrs = document.getElementById("btn-mode-srs");
const elModeCram = document.getElementById("btn-mode-cram");
const elThemeBtn = document.getElementById("btn-theme");
const elDeck = document.getElementById("f-deck");
const elType = document.getElementById("f-type");
const elOrigin = document.getElementById("f-origin");
const elShuffle = document.getElementById("btn-shuffle");
const elFormulasBtn = document.getElementById("btn-formulas");
const elFormulaModal = document.getElementById("formula-modal");
const elFormulasClose = document.getElementById("btn-formulas-close");
const elGoalBtn = document.getElementById("btn-goal");
const elGoalCount = elGoalBtn.querySelector(".ib-count");
const elHiddenBtn = document.getElementById("btn-hidden");
const elHiddenCount = elHiddenBtn.querySelector(".ib-count");
const elMoreWrap = document.getElementById("more-wrap");
const elMoreBtn = document.getElementById("btn-more");
const elMoreMenu = document.getElementById("more-menu");
const elExamStyleBtn = document.getElementById("btn-exam-style");
const elExamStyleState = document.getElementById("exam-style-state");
const elSrsSettingsBtn = document.getElementById("btn-srs-settings");
const elHelpBtn = document.getElementById("btn-help");
const elHelpModal = document.getElementById("help-modal");
const elHelpClose = document.getElementById("btn-help-close");
const elSyncBtn = document.getElementById("btn-sync");
const elSyncModal = document.getElementById("sync-modal");
const elSyncClose = document.getElementById("btn-sync-close");
const elSyncMeta = document.getElementById("sync-meta");
const elSyncOut = document.getElementById("sync-out");
const elSyncCopyCode = document.getElementById("btn-sync-copy-code");
const elSyncCopyLink = document.getElementById("btn-sync-copy-link");
const elSyncIn = document.getElementById("sync-in");
const elSyncErr = document.getElementById("sync-err");
const elSyncLoadBtn = document.getElementById("btn-sync-load");
const elSyncConfirm = document.getElementById("sync-confirm");
const elSyncConfirmBody = document.getElementById("sync-confirm-body");
const elSyncCancelBtn = document.getElementById("btn-sync-cancel");
const elSyncApplyBtn = document.getElementById("btn-sync-apply");
const elExamPill = document.getElementById("btn-exam-pill");
const elExportBtn = document.getElementById("btn-export");
const elImportBtn = document.getElementById("btn-import");
const elFileImport = document.getElementById("file-import");
const elReset = document.getElementById("btn-reset");
const elStage = document.getElementById("stage");
const elStats = document.getElementById("stats");
const elProgress = document.getElementById("progress-fill");
const elStorageNotice = document.getElementById("storage-notice");
const elStorageDismiss = document.getElementById("btn-storage-dismiss");
const elStatusBar = document.getElementById("status-bar");
const elStatusText = document.getElementById("status-text");
const elStatusDismiss = document.getElementById("btn-status-dismiss");
const elUndoBar = document.getElementById("undo-bar");
const elUndoText = document.getElementById("undo-text");
const elUndoBtn = document.getElementById("btn-undo");
const elConfirmBar = document.getElementById("confirm-bar");
const elConfirmDesc = document.getElementById("confirm-desc");
const elConfirmActions = document.getElementById("confirm-actions");
const elConfirmNote = document.getElementById("confirm-note");
const elKbdHint = document.getElementById("kbd-hint");

const byId = Object.create(null);
const cardOrderMap = Object.create(null);
for (let i = 0; i < CARDS.length; i++) {
  byId[CARDS[i].id] = CARDS[i];
  cardOrderMap[CARDS[i].id] = i;
}
let statusTimer = null;

function hasOwn(obj, key) {
  return !!obj && Object.prototype.hasOwnProperty.call(obj, key);
}

function checkStorageAvailable() {
  try {
    const probeKey = "__id1200_storage_probe__";
    localStorage.setItem(probeKey, "1");
    localStorage.removeItem(probeKey);
    return true;
  } catch (e) {
    return false;
  }
}

const storageAvailable = checkStorageAvailable();

function uiIcon(paths) {
  return '<svg class="ui-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + paths + '</svg>';
}

const ICONS = {
  moon: uiIcon('<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>'),
  sun: uiIcon('<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32 1.41-1.41"/>'),
  eyeOff: uiIcon('<path d="M10.73 5.08A10.74 10.74 0 0 1 21.94 11.65a1 1 0 0 1 0 .7 10.75 10.75 0 0 1-1.44 2.49"/><path d="M14.08 14.16a3 3 0 0 1-4.24-4.24"/><path d="M17.48 17.5a10.75 10.75 0 0 1-15.42-5.15 1 1 0 0 1 0-.7 10.75 10.75 0 0 1 4.45-5.14"/><path d="m2 2 20 20"/>'),
  more: uiIcon('<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>'),
  download: uiIcon('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>'),
  upload: uiIcon('<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m17 8-5-5-5 5"/><path d="M12 3v12"/>'),
  sync: uiIcon('<path d="M8 3 4 7l4 4"/><path d="M4 7h16"/><path d="m16 21 4-4-4-4"/><path d="M20 17H4"/>'),
  copy: uiIcon('<rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>'),
  link: uiIcon('<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>'),
  check: uiIcon('<path d="M20 6 9 17l-5-5"/>'),
  reset: uiIcon('<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>'),
  shuffle: uiIcon('<path d="m18 14 4 4-4 4"/><path d="m18 2 4 4-4 4"/><path d="M2 18h1.97a4 4 0 0 0 3.3-1.7l5.45-7.6a4 4 0 0 1 3.3-1.7H22"/><path d="M2 6h1.97a4 4 0 0 1 3.6 2.2"/><path d="M22 18h-6.04a4 4 0 0 1-3.3-1.8l-.36-.45"/>'),
  sliders: uiIcon('<line x1="21" x2="14" y1="4" y2="4"/><line x1="10" x2="3" y1="4" y2="4"/><line x1="21" x2="12" y1="12" y2="12"/><line x1="8" x2="3" y1="12" y2="12"/><line x1="21" x2="16" y1="20" y2="20"/><line x1="12" x2="3" y1="20" y2="20"/><line x1="14" x2="14" y1="2" y2="6"/><line x1="8" x2="8" y1="10" y2="14"/><line x1="16" x2="16" y1="18" y2="22"/>'),
  examPaper: uiIcon('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/>'),
  help: uiIcon('<circle cx="12" cy="12" r="9.5"/><path d="M9.4 9.3a2.7 2.7 0 0 1 5.2.9c0 1.8-2.6 2.2-2.6 3.6"/><path d="M12 17h.01"/>'),
  sigma: uiIcon('<path d="M18 7V4H6l6 8-6 8h12v-3"/>'),
  target: uiIcon('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'),
  calendar: uiIcon('<rect width="18" height="18" x="3" y="4" rx="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/>'),
  github: uiIcon('<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.4 5.4 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>'),
  chevLeft: uiIcon('<path d="m15 18-6-6 6-6"/>'),
  chevRight: uiIcon('<path d="m9 18 6-6-6-6"/>')
};

document.querySelectorAll(".ib-icon[data-icon]").forEach(slot => {
  const svg = ICONS[slot.dataset.icon];
  if (svg) slot.outerHTML = svg;
});

function applyTheme() {
  const isDark = state.theme === "dark";
  if (typeof document !== "undefined" && document.documentElement) {
    if (isDark) {
      document.documentElement.setAttribute("data-theme", "dark");
    } else {
      document.documentElement.removeAttribute("data-theme");
    }
  }
  if (elThemeBtn) {
    const label = isDark ? "Switch to light mode" : "Switch to dark mode";
    elThemeBtn.innerHTML = isDark ? ICONS.sun : ICONS.moon;
    elThemeBtn.setAttribute("aria-pressed", String(isDark));
    elThemeBtn.setAttribute("aria-label", label);
    elThemeBtn.setAttribute("data-tip", label);
  }
}

function toggleTheme() {
  state.theme = state.theme === "dark" ? "light" : "dark";
  applyTheme();
  saveState();
}

function applyExamStyle() {
  const isExam = !!state.examStyle;
  if (typeof document !== "undefined" && document.documentElement) {
    if (isExam) {
      document.documentElement.setAttribute("data-style", "exam");
    } else {
      document.documentElement.removeAttribute("data-style");
    }
  }
  if (elExamStyleBtn) {
    elExamStyleBtn.setAttribute("aria-checked", String(isExam));
    elExamStyleBtn.classList.toggle("is-on", isExam);
  }
  if (elExamStyleState) {
    elExamStyleState.textContent = isExam ? "On" : "Off";
  }
}

function toggleExamStyle() {
  state.examStyle = !state.examStyle;
  applyExamStyle();
  saveState();
  render();
}

function escHtml(str) {
  return String(str == null ? "" : str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function stripHtml(htmlStr) {
  const supMap = { "0":"\u2070","1":"\u00b9","2":"\u00b2","3":"\u00b3","4":"\u2074","5":"\u2075","6":"\u2076","7":"\u2077","8":"\u2078","9":"\u2079","+":"\u207a","-":"\u207b","\u2212":"\u207b","n":"\u207f","i":"\u2071" };
  const subMap = { "0":"\u2080","1":"\u2081","2":"\u2082","3":"\u2083","4":"\u2084","5":"\u2085","6":"\u2086","7":"\u2087","8":"\u2088","9":"\u2089","+":"\u208a","-":"\u208b","\u2212":"\u208b","n":"\u2099","i":"\u1d62" };
  const mapChars = (txt, tbl, prefix) => {
    const out = Array.from(txt).map(ch => tbl[ch]);
    return out.every(Boolean) ? out.join("") : prefix + txt;
  };
  const tmp = document.createElement("div");
  tmp.innerHTML = (htmlStr || "").replace(/<(?:br|\/p|\/div|\/li)\b[^>]*>/gi, "$& ");
  tmp.querySelectorAll("sup").forEach(el => { el.textContent = mapChars(el.textContent || "", supMap, "^"); });
  tmp.querySelectorAll("sub").forEach(el => { el.textContent = mapChars(el.textContent || "", subMap, "_"); });
  return (tmp.textContent || tmp.innerText || "").replace(/\s+/g, " ").trim();
}

function clamp(val, lo, hi) {
  return Math.min(hi, Math.max(lo, val));
}

function round2(val) {
  return Math.round(val * 100) / 100;
}

function toFiniteNumber(val) {
  if (val === null || val === undefined || val === "" || typeof val === "boolean" || typeof val === "object") {
    return NaN;
  }
  if (typeof val === "string" && !val.trim()) {
    return NaN;
  }
  const n = Number(val);
  return Number.isFinite(n) ? n : NaN;
}

function parseExamDateMs(dateStr) {
  if (typeof dateStr !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(dateStr)) return 0;
  const parts = dateStr.split("-").map(Number);
  const y = parts[0], m = parts[1], d = parts[2];
  const dt = new Date(y, m - 1, d, 8, 0, 0, 0);
  if (dt.getFullYear() !== y || dt.getMonth() !== m - 1 || dt.getDate() !== d) return 0;
  const ms = dt.getTime();
  return Number.isFinite(ms) ? ms : 0;
}

function formatShortDate(dateStr) {
  const ms = parseExamDateMs(dateStr);
  if (!ms) return "";
  const dt = new Date(ms);
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  return `${months[dt.getMonth()]} ${dt.getDate()}`;
}

function sanitizeSrsConfig(raw) {
  const def = defaultSrsConfig();
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) return def;
  const examDate = parseExamDateMs(raw.examDate) ? String(raw.examDate) : "";
  const rawNewDay = toFiniteNumber(raw.newPerDay);
  const newPerDay = Number.isFinite(rawNewDay) ? clamp(Math.round(rawNewDay), 0, 500) : def.newPerDay;
  const rawDailyGoal = toFiniteNumber(raw.dailyGoal);
  const dailyGoal = Number.isFinite(rawDailyGoal) ? clamp(Math.round(rawDailyGoal), 0, 1000) : def.dailyGoal;
  const rawAgain = toFiniteNumber(raw.againMin);
  const againMin = Number.isFinite(rawAgain) ? clamp(Math.round(rawAgain), 1, 30) : def.againMin;
  const rawGoodStep = toFiniteNumber(raw.goodStepMin);
  const goodStepMin = Math.max(againMin + 1, Number.isFinite(rawGoodStep) ? clamp(Math.round(rawGoodStep), 2, 120) : def.goodStepMin);
  const rawGrad = toFiniteNumber(raw.gradHours);
  const gradHours = Math.max(Math.ceil((goodStepMin + 1) / 60), Number.isFinite(rawGrad) ? clamp(Math.round(rawGrad), 1, 168) : def.gradHours);
  const rawEasy = toFiniteNumber(raw.easyHours);
  const easyHours = Math.max(gradHours + 1, Number.isFinite(rawEasy) ? clamp(Math.round(rawEasy), 2, 336) : def.easyHours);
  const rawEase = toFiniteNumber(raw.startEase);
  const startEase = Number.isFinite(rawEase) ? round2(clamp(rawEase, MIN_EASE, MAX_EASE)) : def.startEase;
  const rawMod = toFiniteNumber(raw.intervalMod);
  const intervalMod = Number.isFinite(rawMod) ? round2(clamp(rawMod, 0.5, 2.0)) : def.intervalMod;
  const rawMax = toFiniteNumber(raw.maxDays);
  const maxDays = Number.isFinite(rawMax) ? clamp(Math.round(rawMax), 1, 365) : def.maxDays;
  const rawLearnAhead = toFiniteNumber(raw.learnAheadMin);
  const learnAheadMin = Number.isFinite(rawLearnAhead) ? clamp(Math.round(rawLearnAhead), 0, 60) : def.learnAheadMin;
  return { examDate, newPerDay, dailyGoal, againMin, goodStepMin, gradHours, easyHours, startEase, intervalMod, maxDays, learnAheadMin };
}

function detectSrsPreset(cfg) {
  for (const [key, p] of Object.entries(SRS_PRESETS)) {
    if (
      cfg.againMin === p.againMin &&
      cfg.goodStepMin === p.goodStepMin &&
      cfg.gradHours === p.gradHours &&
      cfg.easyHours === p.easyHours &&
      Math.abs(cfg.startEase - p.startEase) < 0.005 &&
      Math.abs(cfg.intervalMod - p.intervalMod) < 0.005 &&
      cfg.maxDays === p.maxDays &&
      cfg.learnAheadMin === p.learnAheadMin
    ) {
      return key;
    }
  }
  return "custom";
}

function getExamHorizon(cfgInput, nowMs) {
  const cfg = cfgInput || state.srsConfig;
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  const examMs = parseExamDateMs(cfg.examDate);
  if (!examMs) {
    return { active: false, passed: false, examMs: 0, remainingMin: Infinity, effMin: Infinity, cutoffMs: Infinity };
  }
  const remainingMs = examMs - now;
  if (remainingMs <= 0) {
    return { active: false, passed: true, examMs, remainingMin: 0, effMin: 0, cutoffMs: examMs };
  }
  const remainingMin = remainingMs / 60000;
  const bufferMin = Math.min(360, remainingMin * 0.15);
  const effMin = Math.max(30, remainingMin - bufferMin);
  const cutoffMs = now + effMin * 60000;
  const hardCap = Math.max(cfg.againMin + 1, Math.round(effMin * 0.35));
  const goodCap = Math.max(hardCap + 1, Math.round(effMin * 0.55));
  const easyCap = Math.max(goodCap + 1, Math.round(effMin * 0.80));
  return { active: true, passed: false, examMs, remainingMin, effMin, cutoffMs, hardCap, goodCap, easyCap };
}

function getEffectiveDue(rec, cfgInput, nowMs) {
  if (!rec || rec.state === "new") return 0;
  if (rec.state !== "review") return rec.due;
  const cfg = cfgInput || state.srsConfig;
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  const horizon = getExamHorizon(cfg, now);
  if (!horizon.active || rec.due <= horizon.cutoffMs) return rec.due;
  const lastTs = Math.min(now, rec.due - Math.max(1, rec.intervalMin) * 60000);
  const spanMs = Math.max(60 * 60000, horizon.cutoffMs - lastTs);
  return Math.min(rec.due, Math.round(lastTs + spanMs * 0.80));
}

function defaultSrsRecord(cfgInput) {
  const cfg = cfgInput || state.srsConfig;
  return {
    state: "new",
    reps: 0,
    intervalMin: 0,
    ease: cfg ? cfg.startEase : DEFAULT_EASE,
    due: 0,
    lapses: 0
  };
}

function getSrsRecord(cardId) {
  const rec = hasOwn(state.srs, cardId) ? state.srs[cardId] : null;
  if (!rec || typeof rec !== "object") return defaultSrsRecord(state.srsConfig);
  return {
    state: (rec.state === "learning" || rec.state === "review") ? rec.state : "new",
    reps: Math.max(0, Math.floor(Number(rec.reps) || 0)),
    intervalMin: Math.max(0, Number(rec.intervalMin) || 0),
    ease: clamp(Number(rec.ease) || state.srsConfig.startEase, MIN_EASE, MAX_EASE),
    due: Math.max(0, Number(rec.due) || 0),
    lapses: Math.max(0, Math.floor(Number(rec.lapses) || 0))
  };
}

function computeSrsTransition(recInput, rating, nowMs, cfgInput) {
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  const cfg = cfgInput ? sanitizeSrsConfig(cfgInput) : state.srsConfig;
  const base = recInput ? {
    state: (recInput.state === "learning" || recInput.state === "review") ? recInput.state : "new",
    reps: Math.max(0, Math.floor(Number(recInput.reps) || 0)),
    intervalMin: Math.max(0, Number(recInput.intervalMin) || 0),
    ease: clamp(Number(recInput.ease) || cfg.startEase, MIN_EASE, MAX_EASE),
    due: Math.max(0, Number(recInput.due) || 0),
    lapses: Math.max(0, Math.floor(Number(recInput.lapses) || 0))
  } : defaultSrsRecord(cfg);

  const horizon = getExamHorizon(cfg, now);
  const againMin = cfg.againMin;
  const maxGoodMin = cfg.maxDays * 1440;
  const maxHardMin = Math.max(againMin + 1, Math.round(maxGoodMin * 0.85));
  const maxEasyMin = Math.min(365 * 1440, Math.max(maxGoodMin + 1, Math.round(cfg.maxDays * 1.5) * 1440));

  let hardCap = horizon.active ? Math.min(maxHardMin, horizon.hardCap) : maxHardMin;
  let goodCap = horizon.active ? Math.min(maxGoodMin, horizon.goodCap) : maxGoodMin;
  let easyCap = horizon.active ? Math.min(maxEasyMin, horizon.easyCap) : maxEasyMin;
  hardCap = Math.max(againMin + 1, hardCap);
  goodCap = Math.max(hardCap + 1, goodCap);
  easyCap = Math.max(goodCap + 1, easyCap);

  if (base.state === "new" || base.state === "learning") {
    const startEase = (base.state === "new" && base.reps === 0 && base.lapses === 0) ? cfg.startEase : base.ease;
    const goodStepMin = Math.max(againMin + 2, Math.min(cfg.goodStepMin, Math.max(againMin + 2, goodCap - 1)));
    const gradMin = Math.min(goodCap, Math.max(goodStepMin + 1, Math.round(cfg.gradHours * 60)));
    const easyMin = Math.min(easyCap, Math.max(gradMin + 1, Math.round(cfg.easyHours * 60)));

    if (rating === "again") {
      return {
        state: "learning",
        reps: base.reps,
        intervalMin: againMin,
        ease: startEase,
        due: now + againMin * 60000,
        lapses: base.lapses
      };
    }
    if (rating === "hard") {
      let nextIvl;
      const firstHard = Math.max(againMin + 1, Math.min(goodStepMin - 1, Math.round((againMin + goodStepMin) / 2)));
      if (base.state === "new" || base.intervalMin < firstHard) {
        nextIvl = firstHard;
      } else if (base.intervalMin < goodStepMin) {
        nextIvl = Math.min(goodStepMin - 1, Math.max(firstHard + 1, Math.round((base.intervalMin + goodStepMin) / 2)));
      } else {
        nextIvl = Math.max(goodStepMin + 1, Math.min(gradMin - 1, Math.round(goodStepMin * 1.5)));
      }
      nextIvl = Math.min(hardCap, Math.max(againMin + 1, nextIvl));
      return {
        state: "learning",
        reps: base.reps,
        intervalMin: nextIvl,
        ease: startEase,
        due: now + nextIvl * 60000,
        lapses: base.lapses
      };
    }
    if (rating === "good") {
      if (base.state === "new" || base.intervalMin < goodStepMin) {
        return {
          state: "learning",
          reps: base.reps,
          intervalMin: goodStepMin,
          ease: startEase,
          due: now + goodStepMin * 60000,
          lapses: base.lapses
        };
      }
      return {
        state: "review",
        reps: Math.max(1, base.reps + 1),
        intervalMin: gradMin,
        ease: startEase,
        due: now + gradMin * 60000,
        lapses: base.lapses
      };
    }
    if (rating === "easy") {
      const nextEase = round2(Math.min(MAX_EASE, startEase + 0.15));
      return {
        state: "review",
        reps: Math.max(1, base.reps + 1),
        intervalMin: easyMin,
        ease: nextEase,
        due: now + easyMin * 60000,
        lapses: base.lapses
      };
    }
  } else {
    if (rating === "again") {
      return {
        state: "learning",
        reps: 0,
        intervalMin: againMin,
        ease: round2(Math.max(MIN_EASE, base.ease - 0.2)),
        due: now + againMin * 60000,
        lapses: base.lapses + 1
      };
    }

    const baseIvl = Math.max(againMin + 1, base.intervalMin || Math.round(cfg.gradHours * 60));
    const lastTs = base.due > 0 ? (base.due - baseIvl * 60000) : (now - baseIvl * 60000);
    const elapsedMin = Math.max(1, (now - lastTs) / 60000);
    const overdueMin = Math.max(0, elapsedMin - baseIvl);
    const cappedOverdue = Math.min(overdueMin, baseIvl * 2);
    const isEarly = base.due > 0 && elapsedMin < baseIvl * 0.98;
    const earlyFactor = isEarly ? clamp(elapsedMin / Math.max(1, baseIvl), 0.15, 1.0) : 1.0;

    // Keep hard < good < easy across all presets and exam dates
    const hardFloor = Math.min(hardCap, Math.max(againMin + 1, Math.round(cfg.gradHours * 30 * cfg.intervalMod)));
    let rawHard = Math.round(baseIvl * 1.2 * cfg.intervalMod);
    if (isEarly) rawHard = Math.round(baseIvl + Math.max(0, rawHard - baseIvl) * earlyFactor);
    const hardIvl = clamp(Math.max(hardFloor, rawHard), againMin + 1, hardCap);

    const goodFloor = Math.max(hardIvl + 1, Math.min(goodCap, Math.round(cfg.gradHours * 60 * cfg.intervalMod)));
    let rawGood = Math.round((baseIvl + cappedOverdue * 0.5) * base.ease * cfg.intervalMod);
    if (isEarly) rawGood = Math.round(baseIvl + Math.max(0, rawGood - baseIvl) * earlyFactor);
    const goodIvl = clamp(Math.max(goodFloor, rawGood), Math.min(goodCap, hardIvl + 1), goodCap);

    const nextEasyEase = round2(Math.min(MAX_EASE, base.ease + 0.15));
    const easyFloor = Math.max(goodIvl + 1, Math.min(easyCap, Math.round(cfg.easyHours * 60 * cfg.intervalMod)));
    let rawEasy = Math.round((baseIvl + cappedOverdue) * nextEasyEase * 1.3 * cfg.intervalMod);
    if (isEarly) rawEasy = Math.round(baseIvl + Math.max(0, rawEasy - baseIvl) * earlyFactor);
    const easyIvl = clamp(Math.max(easyFloor, rawEasy), Math.min(easyCap, goodIvl + 1), easyCap);

    if (rating === "hard") {
      return {
        state: "review",
        reps: base.reps,
        intervalMin: hardIvl,
        ease: round2(Math.max(MIN_EASE, base.ease - 0.15)),
        due: now + hardIvl * 60000,
        lapses: base.lapses
      };
    }
    if (rating === "good") {
      return {
        state: "review",
        reps: base.reps + 1,
        intervalMin: goodIvl,
        ease: base.ease,
        due: now + goodIvl * 60000,
        lapses: base.lapses
      };
    }
    if (rating === "easy") {
      return {
        state: "review",
        reps: base.reps + 1,
        intervalMin: easyIvl,
        ease: nextEasyEase,
        due: now + easyIvl * 60000,
        lapses: base.lapses
      };
    }
  }
  return base;
}

function formatInterval(minutes) {
  const m = Math.max(1, Math.round(Number(minutes) || 0));
  if (m < 60) return m + "m";
  if (m < 360) {
    const hrs1 = Math.round((m / 60) * 10) / 10;
    return (Number.isInteger(hrs1) ? String(hrs1) : hrs1.toFixed(1)) + "h";
  }
  if (m < 1440) {
    const hrs = Math.round(m / 60);
    if (hrs >= 24) return "1d";
    return hrs + "h";
  }
  const days = m / 1440;
  if (days < 10) {
    const rounded1 = Math.round(days * 10) / 10;
    return (Number.isInteger(rounded1) ? String(rounded1) : rounded1.toFixed(1)) + "d";
  }
  return Math.round(days) + "d";
}

function formatTimeUntil(ms) {
  if (ms <= 0) return "now";
  if (ms < 60000) return "<1m";
  const totalMin = Math.ceil(ms / 60000);
  if (totalMin < 60) return totalMin + "m";
  const totalHrs = Math.floor(totalMin / 60);
  const remMin = totalMin % 60;
  if (totalHrs < 24) {
    return remMin === 0 ? (totalHrs + "h") : (totalHrs + "h " + remMin + "m");
  }
  const days = Math.floor(totalHrs / 24);
  const remHrs = totalHrs % 24;
  return remHrs === 0 ? (days + "d") : (days + "d " + remHrs + "h");
}

function hiddenSet() {
  return new Set(state.hidden);
}

function matchesFilter(c) {
  if (hiddenSet().has(c.id)) return false;
  if (state.deck !== "all" && c.deck !== state.deck) return false;
  if (state.type !== "all" && c.type !== state.type) return false;
  if (state.origin === "new") {
    if (c.origin !== "practice" && c.origin !== "concept") return false;
  } else if (state.origin !== "all" && c.origin !== state.origin) {
    return false;
  }
  return true;
}

function hasActiveFilter() {
  return state.deck !== "all" || state.type !== "all" || state.origin !== "all";
}

function updateFilterCounts() {
  const hSet = hiddenSet();
  const visibleCards = CARDS.filter(c => !hSet.has(c.id));
  const deckCounts = {};
  let nMcq = 0, nFree = 0, nPast = 0, nQuiz = 0, nMid = 0, nNew = 0;

  for (const c of visibleCards) {
    deckCounts[c.deck] = (deckCounts[c.deck] || 0) + 1;
    if (c.type === "mcq") nMcq++;
    else nFree++;
    if (c.origin === "past-exam") nPast++;
    else if (c.origin === "quiz") nQuiz++;
    else if (c.origin === "midterm") nMid++;
    else if (c.origin === "practice" || c.origin === "concept") nNew++;
  }

  elDeck.innerHTML =
    `<option value="all">All chapters (${visibleCards.length})</option>` +
    DECKS.map(d => `<option value="${escHtml(d)}">${escHtml(d)} (${deckCounts[d] || 0})</option>`).join("");

  elType.innerHTML =
    `<option value="all">All types (${visibleCards.length})</option>` +
    `<option value="mcq">Multiple choice (${nMcq})</option>` +
    `<option value="free">Free\u2010text &amp; calc (${nFree})</option>`;

  elOrigin.innerHTML =
    `<option value="all">All sources (${visibleCards.length})</option>` +
    `<option value="past-exam">Past exams &amp; mock (${nPast})</option>` +
    `<option value="quiz">Canvas quizzes (${nQuiz})</option>` +
    `<option value="midterm">Midterm (${nMid})</option>` +
    `<option value="new">Practice &amp; concepts (${nNew})</option>`;

  elDeck.value = state.deck;
  elType.value = state.type;
  elOrigin.value = state.origin;
}

function shuffleArray(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function buildSrsBuckets(activeCards, srsMap, nowMs, doShuffle) {
  const learningDueNow = [];
  const reviewDueNow = [];
  const newCards = [];
  const learningSoon = [];
  const futureCards = [];
  const learnAheadLimit = nowMs + state.srsConfig.learnAheadMin * 60000 + 1000;

  let learnTotal = 0;

  for (const c of activeCards) {
    const rec = hasOwn(srsMap, c.id) ? srsMap[c.id] : null;
    if (!rec || rec.state === "new") {
      newCards.push(c.id);
    } else if (rec.state === "learning") {
      learnTotal += 1;
      if (rec.due <= nowMs) {
        learningDueNow.push({ id: c.id, due: rec.due });
      } else if (rec.due <= learnAheadLimit) {
        learningSoon.push({ id: c.id, due: rec.due });
      } else {
        futureCards.push({ id: c.id, due: rec.due });
      }
    } else if (rec.state === "review") {
      const effDue = getEffectiveDue(rec, state.srsConfig, nowMs);
      if (effDue <= nowMs) {
        reviewDueNow.push({ id: c.id, due: effDue });
      } else {
        futureCards.push({ id: c.id, due: effDue });
      }
    } else {
      newCards.push(c.id);
    }
  }

  learningDueNow.sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]));
  learningSoon.sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]));
  futureCards.sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]));

  let reviewIds;
  if (doShuffle) {
    reviewIds = shuffleArray(reviewDueNow.map(x => x.id));
  } else {
    reviewDueNow.sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]));
    reviewIds = reviewDueNow.map(x => x.id);
  }

  let newIds = newCards.slice();
  if (doShuffle) shuffleArray(newIds);

  const daily = ensureTodayDaily(nowMs);
  const newCap = state.srsConfig.newPerDay;
  const newBudget = newCap > 0 ? Math.max(0, newCap + daily.extraNew - daily.newStudied) : Infinity;
  const newTodayIds = Number.isFinite(newBudget) ? newIds.slice(0, newBudget) : newIds;
  const cappedNew = Math.max(0, newIds.length - newTodayIds.length);

  const learningNowIds = learningDueNow.map(x => x.id);
  const learningSoonIds = learningSoon.map(x => x.id);

  let queue = learningNowIds.concat(reviewIds, newTodayIds);
  if (queue.length === 0 && learningSoonIds.length > 0) {
    queue = learningSoonIds.slice();
  }

  return {
    queue,
    learningDueNow: learningNowIds,
    reviewDueNow: reviewIds,
    newCards: newTodayIds,
    learningSoon: learningSoonIds,
    futureCards,
    counts: {
      newCount: newTodayIds.length,
      unseenTotal: newCards.length,
      cappedNew,
      learnCount: learnTotal,
      dueCount: reviewDueNow.length,
      totalActive: activeCards.length
    }
  };
}

function rebuildSrsQueue(nowMs) {
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  const activeCards = CARDS.filter(matchesFilter);
  const buckets = buildSrsBuckets(activeCards, state.srs, now, state.shuffle);
  state.srsQueue = buckets.queue;
  state.srsPos = 0;
  state.srsMaxPos = 0;
  state.srsEarly = false;
  state.sessionHistory.srs = [];
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
}

function rebuildCramQueue(resetSessionCounts = true) {
  let ids = CARDS.filter(matchesFilter).map(c => c.id);
  if (state.shuffle) shuffleArray(ids);
  state.cramQueue = ids;
  state.cramPos = 0;
  state.cramMaxPos = 0;
  state.sessionHistory.cram = [];
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  if (resetSessionCounts) {
    state.cramDoneCount = 0;
    state.cramAgainCount = 0;
  }
  saveState();
  render();
}

function rebuildActiveMode(resetSessionCounts = true) {
  if (state.mode === "srs") {
    rebuildSrsQueue();
  } else {
    rebuildCramQueue(resetSessionCounts);
  }
}

function showStatus(message, isError = false) {
  state.statusMsg = message;
  state.statusError = !!isError;
  if (statusTimer) {
    clearTimeout(statusTimer);
    statusTimer = null;
  }
  if (!isError) {
    statusTimer = setTimeout(() => {
      state.statusMsg = null;
      state.statusError = false;
      renderStatusBar();
    }, 6500);
  }
  renderStatusBar();
}

function clearStatus() {
  if (statusTimer) {
    clearTimeout(statusTimer);
    statusTimer = null;
  }
  state.statusMsg = null;
  state.statusError = false;
  renderStatusBar();
}

function renderStorageNotice() {
  if (!elStorageNotice) return;
  elStorageNotice.classList.toggle("visible", !!state.storageNoticeVisible);
}

function renderStatusBar() {
  if (state.statusMsg) {
    elStatusText.textContent = state.statusMsg;
    elStatusBar.classList.toggle("is-error", !!state.statusError);
    elStatusBar.classList.add("visible");
  } else {
    elStatusBar.classList.remove("visible", "is-error");
  }
}

function saveState() {
  try {
    localStorage.setItem(STORE_KEY, JSON.stringify({
      mode: state.mode,
      theme: state.theme,
      examStyle: state.examStyle,
      deck: state.deck,
      type: state.type,
      origin: state.origin,
      shuffle: state.shuffle,
      hidden: state.hidden,
      srs: state.srs,
      srsConfig: state.srsConfig,
      daily: ensureTodayDaily(),
      cramDone: state.cramDone,
      stats: state.stats,
      cramQueue: state.cramQueue,
      cramPos: state.cramPos,
      cramDoneCount: state.cramDoneCount,
      cramAgainCount: state.cramAgainCount
    }));
  } catch (e) {}
}

function sanitizeSrsMap(rawSrs, knownById) {
  const clean = {};
  let ignored = 0;
  if (!rawSrs || typeof rawSrs !== "object" || Array.isArray(rawSrs)) {
    return { clean, ignored };
  }
  for (const [id, rec] of Object.entries(rawSrs)) {
    if (!hasOwn(knownById, id)) {
      ignored += 1;
      continue;
    }
    if (!rec || typeof rec !== "object" || Array.isArray(rec)) {
      ignored += 1;
      continue;
    }
    const st = rec.state;
    if (st !== "new" && st !== "learning" && st !== "review") {
      ignored += 1;
      continue;
    }
    const rawReps = toFiniteNumber(rec.reps);
    const rawIvl = toFiniteNumber(rec.intervalMin);
    const rawEase = toFiniteNumber(rec.ease);
    const rawDue = toFiniteNumber(rec.due);
    const rawLapses = toFiniteNumber(rec.lapses);

    const reps = Number.isFinite(rawReps) ? clamp(Math.floor(rawReps), 0, 100000) : 0;
    let intervalMin = Number.isFinite(rawIvl) ? clamp(Math.round(rawIvl), 0, 365 * 1440) : 0;
    if (st === "review" && intervalMin < 1) intervalMin = 720;
    const ease = Number.isFinite(rawEase) ? round2(clamp(rawEase, MIN_EASE, MAX_EASE)) : DEFAULT_EASE;
    const due = Number.isFinite(rawDue) ? clamp(Math.round(rawDue), 0, 8640000000000000) : 0;
    const lapses = Number.isFinite(rawLapses) ? clamp(Math.floor(rawLapses), 0, 100000) : 0;
    if (st !== "new" || reps > 0 || lapses > 0) {
      clean[id] = { state: st, reps, intervalMin, ease, due, lapses };
    }
  }
  return { clean, ignored };
}

function sanitizeIdArray(rawArr, knownById) {
  const seen = new Set();
  const clean = [];
  let ignored = 0;
  if (!Array.isArray(rawArr)) return { clean, ignored };
  for (const item of rawArr) {
    if (typeof item !== "string" || !hasOwn(knownById, item)) {
      ignored += 1;
      continue;
    }
    if (!seen.has(item)) {
      seen.add(item);
      clean.push(item);
    }
  }
  return { clean, ignored };
}

function filterQueuePreservePos(rawQueue, rawPos, hSet) {
  const rawNum = toFiniteNumber(rawPos);
  const numericPos = Number.isFinite(rawNum) ? Math.max(0, Math.floor(rawNum)) : 0;
  const clean = [];
  let removedBefore = 0;
  for (let i = 0; i < rawQueue.length; i++) {
    const id = rawQueue[i];
    if (typeof id === "string" && hasOwn(byId, id) && !hSet.has(id)) {
      clean.push(id);
    } else if (i < numericPos) {
      removedBefore += 1;
    }
  }
  const adjustedPos = clamp(numericPos - removedBefore, 0, clean.length);
  return { queue: clean, pos: adjustedPos };
}

function loadState() {
  try {
    const raw = localStorage.getItem(STORE_KEY);
    if (raw) {
      const saved = JSON.parse(raw);
      if (!saved || typeof saved !== "object") return false;
      state.mode = (saved.mode === "cram" || saved.mode === "srs") ? saved.mode : "srs";
      state.theme = (saved.theme === "dark" || saved.theme === "light") ? saved.theme : detectSystemTheme();
      state.examStyle = !!saved.examStyle;
      state.deck = (saved.deck === "all" || DECKS.includes(saved.deck)) ? saved.deck : "all";
      state.type = ["all", "mcq", "free"].includes(saved.type) ? saved.type : "all";
      state.origin = ["all", "past-exam", "quiz", "midterm", "new"].includes(saved.origin) ? saved.origin : "all";
      state.shuffle = !!saved.shuffle;
      state.hidden = sanitizeIdArray(saved.hidden, byId).clean;
      state.srs = sanitizeSrsMap(saved.srs, byId).clean;
      state.srsConfig = sanitizeSrsConfig(saved.srsConfig);
      state.daily = sanitizeDaily(saved.daily);
      state.cramDone = sanitizeIdArray(saved.cramDone, byId).clean;
      const rawRev = saved.stats ? toFiniteNumber(saved.stats.reviews) : NaN;
      const rawCor = saved.stats ? toFiniteNumber(saved.stats.correct) : NaN;
      const rev = Number.isFinite(rawRev) ? Math.max(0, Math.floor(rawRev)) : 0;
      const cor = Number.isFinite(rawCor) ? clamp(Math.floor(rawCor), 0, rev) : 0;
      state.stats = { reviews: rev, correct: cor };
      const hSet = new Set(state.hidden);
      if (Array.isArray(saved.cramQueue)) {
        const filtered = filterQueuePreservePos(saved.cramQueue, saved.cramPos, hSet);
        state.cramQueue = filtered.queue;
        state.cramPos = filtered.pos;
        state.cramMaxPos = filtered.pos;
        state.sessionHistory.cram = [];
      }
      const rawDoneCnt = toFiniteNumber(saved.cramDoneCount);
      const rawAgainCnt = toFiniteNumber(saved.cramAgainCount);
      state.cramDoneCount = Number.isFinite(rawDoneCnt) ? Math.max(0, Math.floor(rawDoneCnt)) : 0;
      state.cramAgainCount = Number.isFinite(rawAgainCnt) ? Math.max(0, Math.floor(rawAgainCnt)) : 0;
      return true;
    }

    const legacyRaw = localStorage.getItem(LEGACY_STORE_KEY);
    if (legacyRaw) {
      const legacy = JSON.parse(legacyRaw);
      if (legacy && typeof legacy === "object") {
        state.mode = "srs";
        state.theme = detectSystemTheme();
        state.deck = (legacy.deck === "all" || DECKS.includes(legacy.deck)) ? legacy.deck : "all";
        state.type = ["all", "mcq", "free"].includes(legacy.type) ? legacy.type : "all";
        state.origin = ["all", "past-exam", "quiz", "midterm", "new"].includes(legacy.origin) ? legacy.origin : "all";
        state.shuffle = !!legacy.shuffle;
        state.hidden = sanitizeIdArray(legacy.hidden, byId).clean;
        const rawLegacyDone = toFiniteNumber(legacy.doneCount);
        const legacyDone = Number.isFinite(rawLegacyDone) ? Math.max(0, Math.floor(rawLegacyDone)) : 0;
        state.stats = { reviews: legacyDone, correct: legacyDone };
        if (Array.isArray(legacy.queue)) {
          const hSet = new Set(state.hidden);
          const filtered = filterQueuePreservePos(legacy.queue, legacy.pos, hSet);
          state.cramDone = Array.from(new Set(filtered.queue.slice(0, filtered.pos)));
          state.cramQueue = filtered.queue;
          state.cramPos = filtered.pos;
          state.cramMaxPos = filtered.pos;
          state.sessionHistory.cram = [];
          state.cramDoneCount = legacyDone;
        }
        saveState();
        return true;
      }
    }
    return false;
  } catch (e) {
    return false;
  }
}

function buildExportPayload(nowDate) {
  const d = (nowDate && typeof nowDate.toISOString === "function") ? nowDate : new Date();
  const cleanSrs = {};
  for (const [id, rec] of Object.entries(state.srs)) {
    if (!hasOwn(byId, id) || !rec || rec.state === "new") continue;
    cleanSrs[id] = {
      state: rec.state,
      reps: rec.reps,
      intervalMin: rec.intervalMin,
      ease: rec.ease,
      due: rec.due,
      lapses: rec.lapses
    };
  }
  return {
    schema: EXPORT_SCHEMA,
    exportedAt: d.toISOString(),
    mode: state.mode,
    theme: state.theme,
    srs: cleanSrs,
    srsConfig: sanitizeSrsConfig(state.srsConfig),
    daily: ensureTodayDaily(d.getTime()),
    cramDone: state.cramDone.filter(id => hasOwn(byId, id)),
    hidden: state.hidden.filter(id => hasOwn(byId, id)),
    stats: {
      reviews: state.stats.reviews,
      correct: state.stats.correct
    }
  };
}

function formatExportFilename(nowDate) {
  const d = (nowDate && typeof nowDate.getFullYear === "function") ? nowDate : new Date();
  const yyyy = d.getFullYear();
  const mm = String(d.getMonth() + 1).padStart(2, "0");
  const dd = String(d.getDate()).padStart(2, "0");
  return `id1200-os-progress-${yyyy}-${mm}-${dd}.json`;
}

function exportProgress() {
  const nowDate = new Date();
  const payload = buildExportPayload(nowDate);
  const filename = formatExportFilename(nowDate);
  const jsonText = JSON.stringify(payload, null, 2);
  const blob = new Blob([jsonText], { type: "application/json;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  showStatus(`Exported progress to ${filename}`);
}

function validateAndParseImport(rawText, knownById) {
  if (typeof rawText !== "string" || !rawText.trim()) {
    return { ok: false, error: "File is empty." };
  }
  let data;
  try {
    data = JSON.parse(rawText);
  } catch (e) {
    return { ok: false, error: "Invalid JSON syntax." };
  }
  if (!data || typeof data !== "object" || Array.isArray(data)) {
    return { ok: false, error: "Expected a JSON object at top level." };
  }
  if (data.schema !== EXPORT_SCHEMA) {
    return { ok: false, error: `Unsupported progress file schema (expected "${EXPORT_SCHEMA}").` };
  }
  if (data.srs !== undefined && (typeof data.srs !== "object" || data.srs === null || Array.isArray(data.srs))) {
    return { ok: false, error: "Invalid 'srs' field in progress file." };
  }
  if (data.cramDone !== undefined && !Array.isArray(data.cramDone)) {
    return { ok: false, error: "Invalid 'cramDone' field in progress file." };
  }
  if (data.hidden !== undefined && !Array.isArray(data.hidden)) {
    return { ok: false, error: "Invalid 'hidden' field in progress file." };
  }
  if (data.stats !== undefined && (typeof data.stats !== "object" || data.stats === null || Array.isArray(data.stats))) {
    return { ok: false, error: "Invalid 'stats' field in progress file." };
  }

  const mode = (data.mode === "srs" || data.mode === "cram") ? data.mode : "srs";
  const theme = (data.theme === "dark" || data.theme === "light") ? data.theme : null;
  const srsConfig = (data.srsConfig && typeof data.srsConfig === "object" && !Array.isArray(data.srsConfig))
    ? sanitizeSrsConfig(data.srsConfig)
    : null;
  const daily = (data.daily && typeof data.daily === "object" && !Array.isArray(data.daily))
    ? sanitizeDaily(data.daily)
    : null;
  const srsRes = sanitizeSrsMap(data.srs || {}, knownById);
  const cramRes = sanitizeIdArray(data.cramDone || [], knownById);
  const hiddenRes = sanitizeIdArray(data.hidden || [], knownById);

  const rawReviews = data.stats ? toFiniteNumber(data.stats.reviews) : NaN;
  const rawCorrect = data.stats ? toFiniteNumber(data.stats.correct) : NaN;
  const reviews = Number.isFinite(rawReviews) ? clamp(Math.floor(rawReviews), 0, 10000000) : 0;
  const correct = Number.isFinite(rawCorrect) ? clamp(Math.floor(rawCorrect), 0, reviews) : 0;

  const srsCount = Object.keys(srsRes.clean).length;
  const cramDoneCount = cramRes.clean.length;
  const hiddenCount = hiddenRes.clean.length;
  const ignoredCount = srsRes.ignored + cramRes.ignored + hiddenRes.ignored;

  return {
    ok: true,
    payload: {
      mode,
      theme,
      srs: srsRes.clean,
      srsConfig,
      daily,
      cramDone: cramRes.clean,
      hidden: hiddenRes.clean,
      stats: { reviews, correct }
    },
    summary: { srsCount, cramDoneCount, hiddenCount, ignoredCount }
  };
}

function applyNormalizedProgress(res, label) {
  state.mode = res.payload.mode;
  if (res.payload.theme === "dark" || res.payload.theme === "light") {
    state.theme = res.payload.theme;
    applyTheme();
  }
  state.srs = res.payload.srs;
  if (res.payload.srsConfig) {
    state.srsConfig = res.payload.srsConfig;
  }
  state.daily = res.payload.daily || defaultDaily();
  state.cramDone = res.payload.cramDone;
  state.hidden = res.payload.hidden;
  state.stats = res.payload.stats;
  state.view = "study";
  state.resetOpen = false;
  state.lastHidden = null;
  state.hiddenRestored = false;
  state.revealed = false;
  state.picked = {};

  updateFilterCounts();
  const activeIds = CARDS.filter(matchesFilter).map(c => c.id);
  state.cramQueue = state.shuffle ? shuffleArray(activeIds.slice()) : activeIds.slice();
  state.cramPos = 0;
  state.cramMaxPos = 0;
  state.cramDoneCount = 0;
  state.cramAgainCount = 0;
  state.sessionHistory.cram = [];

  const buckets = buildSrsBuckets(CARDS.filter(matchesFilter), state.srs, Date.now(), state.shuffle);
  state.srsQueue = buckets.queue;
  state.srsPos = 0;
  state.srsMaxPos = 0;
  state.srsEarly = false;
  state.sessionHistory.srs = [];

  saveState();
  render();

  const { srsCount, cramDoneCount, hiddenCount, ignoredCount } = res.summary;
  const parts = [`${srsCount} SRS`, `${cramDoneCount} cram done`, `${hiddenCount} hidden`];
  let msg = `${label}: ${parts.join(", ")}`;
  if (ignoredCount > 0) {
    msg += ` (${ignoredCount} ${ignoredCount === 1 ? "entry" : "entries"} skipped)`;
  }
  showStatus(msg, false);
  return true;
}

function applyImportedProgress(rawText) {
  const res = validateAndParseImport(rawText, byId);
  if (!res.ok) {
    showStatus(`Import failed: ${res.error}`, true);
    return false;
  }
  return applyNormalizedProgress(res, "Imported progress");
}

// Compact binary sync code (ID1200-1.<base64url>)
const SYNC_PREFIX = "ID1200-1.";
const SYNC_MAX_INFLATED = 262144;
const CRC32_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let i = 0; i < 256; i++) {
    let c = i;
    for (let j = 0; j < 8; j++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
    t[i] = c >>> 0;
  }
  return t;
})();

function crc32Bytes(bytes) {
  let c = 0xFFFFFFFF;
  for (let i = 0; i < bytes.length; i++) {
    c = CRC32_TABLE[(c ^ bytes[i]) & 0xFF] ^ (c >>> 8);
  }
  return (c ^ 0xFFFFFFFF) >>> 0;
}

function bytesToBase64Url(bytes) {
  let bin = "";
  for (let i = 0; i < bytes.length; i += 4096) {
    bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 4096));
  }
  return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function base64UrlToBytes(str) {
  if (!str || !/^[A-Za-z0-9_-]+$/.test(str)) throw new Error("Invalid sync code characters.");
  const pad = (4 - (str.length % 4)) % 4;
  const bin = atob(str.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat(pad));
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}

function dateStrToDayNum(dateStr) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(dateStr || ""));
  if (!m) return 0;
  const y = Number(m[1]), mo = Number(m[2]), d = Number(m[3]);
  const ms = Date.UTC(y, mo - 1, d);
  const dt = new Date(ms);
  if (dt.getUTCFullYear() !== y || dt.getUTCMonth() !== mo - 1 || dt.getUTCDate() !== d) return 0;
  return Math.floor(ms / 86400000);
}

function dayNumToDateStr(dayNum) {
  if (!Number.isFinite(dayNum) || dayNum < 10000 || dayNum > 100000) return "";
  const dt = new Date(dayNum * 86400000);
  const y = dt.getUTCFullYear();
  const m = String(dt.getUTCMonth() + 1).padStart(2, "0");
  const d = String(dt.getUTCDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

function cardIdToNumKey(id) {
  const m = /^m(\d+)_(\d{3})$/.exec(String(id || ""));
  if (!m) return 0;
  const mod = Number(m[1]), num = Number(m[2]);
  if (mod < 1 || mod > 15 || num < 0 || num > 511) return 0;
  return (mod << 9) | num;
}

function numKeyToCardId(key) {
  const mod = key >> 9;
  const num = key & 511;
  if (mod < 1 || mod > 15 || num < 0 || num > 511) return "";
  return "m" + mod + "_" + String(num).padStart(3, "0");
}

function makeByteWriter() {
  const buf = [];
  const te = typeof TextEncoder !== "undefined" ? new TextEncoder() : null;
  return {
    u8(v) { buf.push(v & 0xFF); },
    varUint(n) {
      let v = Math.max(0, Math.floor(Number(n) || 0));
      while (v >= 128) {
        buf.push((v % 128) | 0x80);
        v = Math.floor(v / 128);
      }
      buf.push(v);
    },
    varInt(n) {
      const v = Math.trunc(Number(n) || 0);
      this.varUint(v >= 0 ? v * 2 : (-v) * 2 - 1);
    },
    str(s) {
      const bytes = te ? te.encode(s) : Array.from(s, ch => ch.charCodeAt(0) & 0xFF);
      this.varUint(bytes.length);
      for (let i = 0; i < bytes.length; i++) buf.push(bytes[i]);
    },
    toUint8Array() { return new Uint8Array(buf); }
  };
}

function makeByteReader(bytes) {
  let pos = 0;
  const td = typeof TextDecoder !== "undefined" ? new TextDecoder() : null;
  return {
    get pos() { return pos; },
    get length() { return bytes.length; },
    u8() {
      if (pos >= bytes.length) throw new Error("Sync code is incomplete.");
      return bytes[pos++];
    },
    varUint() {
      let res = 0, mult = 1;
      for (let i = 0; i < 8; i++) {
        const b = this.u8();
        res += (b & 0x7F) * mult;
        if (!(b & 0x80)) return res;
        mult *= 128;
      }
      throw new Error("Corrupted sync code.");
    },
    varInt() {
      const z = this.varUint();
      return (z % 2 === 0) ? (z / 2) : -((z + 1) / 2);
    },
    str() {
      const len = this.varUint();
      if (pos + len > bytes.length) throw new Error("Sync code is incomplete.");
      const slice = bytes.subarray(pos, pos + len);
      pos += len;
      return td ? td.decode(slice) : String.fromCharCode.apply(null, slice);
    }
  };
}

async function runStreamCodec(bytes, Ctor, maxLen) {
  const cs = new Ctor("deflate-raw");
  const writer = cs.writable.getWriter();
  const writeP = writer.write(bytes).then(() => writer.close());
  const reader = cs.readable.getReader();
  const chunks = [];
  let total = 0;
  try {
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      total += value.byteLength;
      if (maxLen && total > maxLen) throw new Error("Sync code is too large.");
      chunks.push(value);
    }
    await writeP;
  } catch (e) {
    try { await reader.cancel(); } catch (_) {}
    try { await writeP; } catch (_) {}
    throw e;
  }
  const out = new Uint8Array(total);
  let off = 0;
  for (const ch of chunks) {
    out.set(ch, off);
    off += ch.byteLength;
  }
  return out;
}

function packSyncPayloadBytes(nowDate) {
  const payload = buildExportPayload(nowDate);
  const baseMin = Math.floor(new Date(payload.exportedAt).getTime() / 60000);
  const defCfg = defaultSrsConfig();
  const cfg = payload.srsConfig;

  let cfgMask = 0;
  if (cfg.examDate !== defCfg.examDate) cfgMask |= 1;
  if (cfg.newPerDay !== defCfg.newPerDay) cfgMask |= 2;
  if (cfg.dailyGoal !== defCfg.dailyGoal) cfgMask |= 4;
  if (cfg.againMin !== defCfg.againMin) cfgMask |= 8;
  if (cfg.goodStepMin !== defCfg.goodStepMin) cfgMask |= 16;
  if (cfg.gradHours !== defCfg.gradHours) cfgMask |= 32;
  if (cfg.easyHours !== defCfg.easyHours) cfgMask |= 64;
  if (Math.abs(cfg.startEase - defCfg.startEase) >= 0.005) cfgMask |= 128;
  if (Math.abs(cfg.intervalMod - defCfg.intervalMod) >= 0.005) cfgMask |= 256;
  if (cfg.maxDays !== defCfg.maxDays) cfgMask |= 512;
  if (cfg.learnAheadMin !== defCfg.learnAheadMin) cfgMask |= 1024;

  const splitIds = ids => {
    const nums = [], custom = [];
    for (const id of ids) {
      const k = cardIdToNumKey(id);
      if (k > 0) nums.push(k);
      else custom.push(id);
    }
    nums.sort((a, b) => a - b);
    return { nums, custom };
  };

  const hiddenSplit = splitIds(payload.hidden);
  const cramSplit = splitIds(payload.cramDone);
  const srsNums = [], srsCustom = [];
  for (const [id, rec] of Object.entries(payload.srs)) {
    const k = cardIdToNumKey(id);
    if (k > 0) srsNums.push({ k, rec });
    else srsCustom.push({ id, rec });
  }
  srsNums.sort((a, b) => a.k - b.k);

  const hasDaily = payload.daily.newStudied > 0 || payload.daily.reviews > 0 || payload.daily.extraNew > 0;
  const hasStats = payload.stats.reviews > 0 || payload.stats.correct > 0;
  const hasCustom = hiddenSplit.custom.length > 0 || cramSplit.custom.length > 0 || srsCustom.length > 0;

  let flags = 0;
  if (payload.mode === "cram") flags |= 1;
  if (hasDaily) flags |= 2;
  if (cfgMask !== 0) flags |= 4;
  if (hasStats) flags |= 8;
  if (hiddenSplit.nums.length > 0) flags |= 16;
  if (cramSplit.nums.length > 0) flags |= 32;
  if (srsNums.length > 0) flags |= 64;
  if (hasCustom) flags |= 128;

  const w = makeByteWriter();
  w.u8(flags);
  w.varUint(baseMin);

  if (hasStats) {
    w.varUint(payload.stats.reviews);
    w.varUint(payload.stats.correct);
  }
  if (hasDaily) {
    w.varInt(dateStrToDayNum(payload.daily.date) - 20000);
    w.varUint(payload.daily.newStudied);
    w.varUint(payload.daily.reviews);
    w.varUint(payload.daily.extraNew);
  }
  if (cfgMask !== 0) {
    w.varUint(cfgMask);
    if (cfgMask & 1) w.varInt(cfg.examDate ? dateStrToDayNum(cfg.examDate) - 19000 : 0);
    if (cfgMask & 2) w.varUint(cfg.newPerDay);
    if (cfgMask & 4) w.varUint(cfg.dailyGoal);
    if (cfgMask & 8) w.varUint(cfg.againMin);
    if (cfgMask & 16) w.varUint(cfg.goodStepMin);
    if (cfgMask & 32) w.varUint(cfg.gradHours);
    if (cfgMask & 64) w.varUint(cfg.easyHours);
    if (cfgMask & 128) w.varUint(clamp(Math.round((cfg.startEase - MIN_EASE) * 100), 0, 170));
    if (cfgMask & 256) w.varUint(clamp(Math.round((cfg.intervalMod - 0.5) * 100), 0, 150));
    if (cfgMask & 512) w.varUint(cfg.maxDays);
    if (cfgMask & 1024) w.varUint(cfg.learnAheadMin);
  }

  const writeDeltaNums = nums => {
    w.varUint(nums.length);
    let prev = 0;
    for (const k of nums) {
      w.varUint(k - prev);
      prev = k;
    }
  };
  const writeSrsColumns = items => {
    for (const item of items) {
      const rec = item.rec;
      const isRev = rec.state === "review" ? 1 : 0;
      const hasEase = Math.abs(rec.ease - cfg.startEase) >= 0.005 ? 2 : 0;
      const hasLapses = rec.lapses > 0 ? 4 : 0;
      const repsInline = rec.reps < 31 ? rec.reps : 31;
      w.u8(isRev | hasEase | hasLapses | (repsInline << 3));
    }
    for (const item of items) {
      if (item.rec.reps >= 31) w.varUint(item.rec.reps);
    }
    for (const item of items) {
      const ivl = Math.max(0, Math.round(item.rec.intervalMin));
      if (ivl >= 60 && ivl % 60 === 0) w.varUint((ivl / 60) * 2 + 1);
      else w.varUint(ivl * 2);
    }
    for (const item of items) {
      const rec = item.rec;
      if (rec.state === "review") {
        if (rec.due <= 0) w.varInt(-Math.ceil(baseMin / 15));
        else w.varInt(Math.round((Math.round(rec.due / 60000) - baseMin) / 15));
      } else {
        const dueMin = rec.due > 0 ? Math.round(rec.due / 60000) : 0;
        w.varInt(dueMin - baseMin);
      }
    }
    for (const item of items) {
      if (Math.abs(item.rec.ease - cfg.startEase) >= 0.005) {
        w.u8(clamp(Math.round((item.rec.ease - MIN_EASE) * 100), 0, 170));
      }
    }
    for (const item of items) {
      if (item.rec.lapses > 0) w.varUint(item.rec.lapses);
    }
  };

  if (flags & 16) writeDeltaNums(hiddenSplit.nums);
  if (flags & 32) writeDeltaNums(cramSplit.nums);
  if (flags & 64) {
    writeDeltaNums(srsNums.map(x => x.k));
    writeSrsColumns(srsNums);
  }
  if (hasCustom) {
    w.varUint(hiddenSplit.custom.length);
    for (const id of hiddenSplit.custom) w.str(id);
    w.varUint(cramSplit.custom.length);
    for (const id of cramSplit.custom) w.str(id);
    w.varUint(srsCustom.length);
    for (const item of srsCustom) w.str(item.id);
    if (srsCustom.length > 0) writeSrsColumns(srsCustom);
  }
  return { raw: w.toUint8Array(), payload };
}

async function encodeSyncCode(nowDate) {
  const { raw, payload } = packSyncPayloadBytes(nowDate);
  const crc = crc32Bytes(raw);
  let body = raw;
  let envFlags = 1;
  if (typeof CompressionStream === "function") {
    try {
      const comp = await runStreamCodec(raw, CompressionStream, 0);
      if (comp.length < raw.length) {
        body = comp;
        envFlags = 1 | 16;
      }
    } catch (e) {}
  }
  const env = new Uint8Array(5 + body.length);
  env[0] = envFlags;
  env[1] = (crc >>> 24) & 0xFF;
  env[2] = (crc >>> 16) & 0xFF;
  env[3] = (crc >>> 8) & 0xFF;
  env[4] = crc & 0xFF;
  env.set(body, 5);
  return { code: SYNC_PREFIX + bytesToBase64Url(env), payload };
}

function extractSyncCode(rawInput) {
  const s = String(rawInput || "").trim();
  if (!s) return "";
  const hashIdx = s.indexOf("#sync=");
  if (hashIdx >= 0) {
    const rest = s.slice(hashIdx + 6).split("&")[0];
    try { return decodeURIComponent(rest).replace(/\s+/g, ""); }
    catch (e) { return rest.replace(/\s+/g, ""); }
  }
  return s.replace(/\s+/g, "");
}

async function decodeSyncCode(rawInput, knownById) {
  const code = extractSyncCode(rawInput);
  if (!code) return { ok: false, error: "Paste a sync code or link first." };
  if (!code.startsWith(SYNC_PREFIX)) {
    return { ok: false, error: "Unrecognized sync code format (expected ID1200-1...)." };
  }
  let env;
  try {
    env = base64UrlToBytes(code.slice(SYNC_PREFIX.length));
  } catch (e) {
    return { ok: false, error: "Invalid sync code encoding." };
  }
  if (env.length < 6) return { ok: false, error: "Sync code is incomplete." };

  const envFlags = env[0];
  if ((envFlags & 0x0F) !== 1 || (envFlags & 0xE0) !== 0) {
    return { ok: false, error: "Unsupported sync code version." };
  }
  const expectedCrc = (((env[1] << 24) | (env[2] << 16) | (env[3] << 8) | env[4]) >>> 0);
  const body = env.subarray(5);

  let raw;
  if (envFlags & 16) {
    if (typeof DecompressionStream !== "function") {
      return { ok: false, error: "This browser cannot decode compressed sync codes. Use Export/Import (.json) instead." };
    }
    try {
      raw = await runStreamCodec(body, DecompressionStream, SYNC_MAX_INFLATED);
    } catch (e) {
      return { ok: false, error: "Sync code is corrupted or incomplete." };
    }
  } else {
    raw = body;
  }

  if (crc32Bytes(raw) !== expectedCrc) {
    return { ok: false, error: "Sync code checksum failed. Make sure the full code was copied." };
  }

  try {
    const r = makeByteReader(raw);
    const flags = r.u8();
    const baseMin = r.varUint();
    const exportedAtMs = baseMin * 60000;
    const mode = (flags & 1) ? "cram" : "srs";

    let reviews = 0, correct = 0;
    if (flags & 8) {
      reviews = clamp(r.varUint(), 0, 10000000);
      correct = clamp(r.varUint(), 0, reviews);
    }

    let rawDaily = null;
    if (flags & 2) {
      const dayNum = r.varInt() + 20000;
      rawDaily = {
        date: dayNumToDateStr(dayNum),
        newStudied: r.varUint(),
        reviews: r.varUint(),
        extraNew: r.varUint()
      };
    }

    const rawCfg = defaultSrsConfig();
    if (flags & 4) {
      const mask = r.varUint();
      if (mask & 1) {
        const dOff = r.varInt();
        rawCfg.examDate = dOff ? dayNumToDateStr(dOff + 19000) : "";
      }
      if (mask & 2) rawCfg.newPerDay = r.varUint();
      if (mask & 4) rawCfg.dailyGoal = r.varUint();
      if (mask & 8) rawCfg.againMin = r.varUint();
      if (mask & 16) rawCfg.goodStepMin = r.varUint();
      if (mask & 32) rawCfg.gradHours = r.varUint();
      if (mask & 64) rawCfg.easyHours = r.varUint();
      if (mask & 128) rawCfg.startEase = round2(MIN_EASE + r.varUint() / 100);
      if (mask & 256) rawCfg.intervalMod = round2(0.5 + r.varUint() / 100);
      if (mask & 512) rawCfg.maxDays = r.varUint();
      if (mask & 1024) rawCfg.learnAheadMin = r.varUint();
    }
    const srsConfig = sanitizeSrsConfig(rawCfg);

    const readDeltaIds = () => {
      const cnt = r.varUint();
      if (cnt > 10000) throw new Error("Corrupted sync code.");
      const out = [];
      let prev = 0;
      for (let i = 0; i < cnt; i++) {
        const delta = r.varUint();
        if (delta <= 0) throw new Error("Corrupted sync code.");
        prev += delta;
        out.push(numKeyToCardId(prev));
      }
      return out;
    };

    const readSrsColumns = ids => {
      const n = ids.length;
      const metas = new Uint8Array(n);
      for (let i = 0; i < n; i++) metas[i] = r.u8();
      const repsArr = new Array(n);
      for (let i = 0; i < n; i++) {
        const inline = metas[i] >> 3;
        repsArr[i] = inline === 31 ? r.varUint() : inline;
      }
      const ivlArr = new Array(n);
      for (let i = 0; i < n; i++) {
        const encIvl = r.varUint();
        ivlArr[i] = (encIvl % 2 === 1) ? ((encIvl - 1) / 2) * 60 : (encIvl / 2);
      }
      const dueArr = new Array(n);
      for (let i = 0; i < n; i++) {
        const d = r.varInt();
        const dueMin = (metas[i] & 1) ? (baseMin + d * 15) : (baseMin + d);
        dueArr[i] = dueMin > 0 ? dueMin * 60000 : 0;
      }
      const easeArr = new Array(n);
      for (let i = 0; i < n; i++) {
        easeArr[i] = (metas[i] & 2) ? round2(MIN_EASE + r.u8() / 100) : srsConfig.startEase;
      }
      const lapsesArr = new Array(n);
      for (let i = 0; i < n; i++) {
        lapsesArr[i] = (metas[i] & 4) ? r.varUint() : 0;
      }
      for (let i = 0; i < n; i++) {
        rawSrs[ids[i]] = {
          state: (metas[i] & 1) ? "review" : "learning",
          reps: repsArr[i],
          intervalMin: ivlArr[i],
          ease: easeArr[i],
          due: dueArr[i],
          lapses: lapsesArr[i]
        };
      }
    };

    const rawHidden = (flags & 16) ? readDeltaIds() : [];
    const rawCram = (flags & 32) ? readDeltaIds() : [];
    const rawSrs = {};
    if (flags & 64) {
      readSrsColumns(readDeltaIds());
    }
    if (flags & 128) {
      const hc = r.varUint();
      if (hc > 10000) throw new Error("Corrupted sync code.");
      for (let i = 0; i < hc; i++) rawHidden.push(r.str());
      const cc = r.varUint();
      if (cc > 10000) throw new Error("Corrupted sync code.");
      for (let i = 0; i < cc; i++) rawCram.push(r.str());
      const sc = r.varUint();
      if (sc > 10000) throw new Error("Corrupted sync code.");
      const cIds = [];
      for (let i = 0; i < sc; i++) cIds.push(r.str());
      if (sc > 0) readSrsColumns(cIds);
    }
    if (r.pos !== r.length) {
      return { ok: false, error: "Sync code has unexpected trailing data." };
    }

    const srsRes = sanitizeSrsMap(rawSrs, knownById);
    const cramRes = sanitizeIdArray(rawCram, knownById);
    const hiddenRes = sanitizeIdArray(rawHidden, knownById);
    const daily = rawDaily ? sanitizeDaily(rawDaily) : defaultDaily();
    const ignoredCount = srsRes.ignored + cramRes.ignored + hiddenRes.ignored;

    return {
      ok: true,
      exportedAtMs,
      payload: {
        mode,
        theme: null,
        srs: srsRes.clean,
        srsConfig,
        daily,
        cramDone: cramRes.clean,
        hidden: hiddenRes.clean,
        stats: { reviews, correct }
      },
      summary: {
        srsCount: Object.keys(srsRes.clean).length,
        cramDoneCount: cramRes.clean.length,
        hiddenCount: hiddenRes.clean.length,
        ignoredCount
      }
    };
  } catch (e) {
    return { ok: false, error: e && e.message ? e.message : "Invalid sync code." };
  }
}

function formatSyncAge(tsMs) {
  if (!Number.isFinite(tsMs) || tsMs <= 0) return "";
  const diffMin = Math.round((Date.now() - tsMs) / 60000);
  if (diffMin <= 1) return "just now";
  if (diffMin < 60) return `${diffMin}m ago`;
  const diffHr = Math.round(diffMin / 60);
  if (diffHr < 48) return `${diffHr}h ago`;
  const diffDays = Math.round(diffHr / 24);
  return `${diffDays}d ago`;
}

async function copyTextToClipboard(text) {
  if (navigator.clipboard && window.isSecureContext) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {}
  }
  try {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "-9999px";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    ta.setSelectionRange(0, text.length);
    const ok = document.execCommand("copy");
    document.body.removeChild(ta);
    return !!ok;
  } catch (e) {
    return false;
  }
}

function getCurrentQueueAndPos() {
  if (state.mode === "srs") {
    return { queue: state.srsQueue, pos: state.srsPos };
  }
  return { queue: state.cramQueue, pos: state.cramPos };
}

function getStepSnapshot(mode, pos) {
  const h = state.sessionHistory[mode];
  const q = mode === "srs" ? state.srsQueue : state.cramQueue;
  if (!h || pos < 0 || pos >= q.length) return null;
  const snap = h[pos];
  return (snap && snap.cardId === q[pos]) ? snap : null;
}

function removeQueueIndex(mode, idx) {
  const q = mode === "srs" ? state.srsQueue : state.cramQueue;
  const h = state.sessionHistory[mode];
  if (idx < 0 || idx >= q.length) return null;
  q.splice(idx, 1);
  const removedSnap = h.splice(idx, 1)[0] || null;
  if (mode === "srs") {
    if (idx < state.srsMaxPos) state.srsMaxPos = Math.max(state.srsPos, state.srsMaxPos - 1);
  } else {
    if (idx < state.cramMaxPos) state.cramMaxPos = Math.max(state.cramPos, state.cramMaxPos - 1);
  }
  return removedSnap;
}

function insertQueueItems(mode, idx, ids, snaps) {
  const q = mode === "srs" ? state.srsQueue : state.cramQueue;
  const h = state.sessionHistory[mode];
  const at = clamp(idx, 0, q.length);
  const fillSnaps = snaps || new Array(ids.length).fill(null);
  q.splice(at, 0, ...ids);
  while (h.length < at) h.push(null);
  h.splice(at, 0, ...fillSnaps);
  if (mode === "srs") {
    if (at < state.srsMaxPos) state.srsMaxPos += ids.length;
  } else {
    if (at < state.cramMaxPos) state.cramMaxPos += ids.length;
  }
}

function removeCardFromQueue(queue, pos, maxPos, hist, targetId) {
  let removedBeforePos = 0;
  let removedBeforeMax = 0;
  const nextQueue = [];
  const nextHist = [];
  queue.forEach((id, idx) => {
    if (id === targetId) {
      if (idx < pos) removedBeforePos += 1;
      if (idx < maxPos) removedBeforeMax += 1;
    } else {
      nextQueue.push(id);
      nextHist.push(hist[idx] || null);
    }
  });
  const newPos = Math.max(0, pos - removedBeforePos);
  const newMax = clamp(maxPos - removedBeforeMax, newPos, nextQueue.length);
  return { queue: nextQueue, pos: newPos, maxPos: newMax, hist: nextHist };
}

function ensureSrsQueueHasWork(nowMs) {
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  if (state.srsPos < state.srsQueue.length) return;
  if (state.srsEarly) {
    state.srsEarly = false;
  }
  const activeCards = CARDS.filter(matchesFilter);
  const buckets = buildSrsBuckets(activeCards, state.srs, now, state.shuffle);
  if (buckets.queue.length > 0) {
    state.srsQueue = state.srsQueue.concat(buckets.queue);
    trimSrsHistory();
  }
}

function trimSrsHistory() {
  if (state.srsPos > MAX_HISTORY_KEEP) {
    const drop = state.srsPos - MAX_HISTORY_KEEP;
    state.srsQueue.splice(0, drop);
    state.sessionHistory.srs.splice(0, drop);
    state.srsPos -= drop;
    state.srsMaxPos = Math.max(state.srsPos, state.srsMaxPos - drop);
  }
}

function hideCurrentCard() {
  const { queue, pos } = getCurrentQueueAndPos();
  if (pos >= queue.length) return;
  const curId = queue[pos];
  if (!state.hidden.includes(curId)) {
    state.hidden.unshift(curId);
  }

  const wasEarly = state.srsEarly;
  const hadInSrs = state.srsQueue.includes(curId);
  const srsOrigIdx = state.mode === "srs" ? state.srsPos : state.srsQueue.indexOf(curId);
  const srsWasBeforePos = state.mode !== "srs" && srsOrigIdx >= 0 && srsOrigIdx < state.srsPos;
  const srsSnap = (srsOrigIdx >= 0 && state.sessionHistory.srs[srsOrigIdx]) ? state.sessionHistory.srs[srsOrigIdx] : null;
  const prevSrsMaxPos = state.srsMaxPos;

  const hadInCram = state.cramQueue.includes(curId);
  const cramOrigIdx = state.mode === "cram" ? state.cramPos : state.cramQueue.indexOf(curId);
  const cramWasBeforePos = state.mode !== "cram" && cramOrigIdx >= 0 && cramOrigIdx < state.cramPos;
  const cramSnap = (cramOrigIdx >= 0 && state.sessionHistory.cram[cramOrigIdx]) ? state.sessionHistory.cram[cramOrigIdx] : null;
  const prevCramMaxPos = state.cramMaxPos;

  const srsClean = removeCardFromQueue(state.srsQueue, state.srsPos, state.srsMaxPos, state.sessionHistory.srs, curId);
  const cramClean = removeCardFromQueue(state.cramQueue, state.cramPos, state.cramMaxPos, state.sessionHistory.cram, curId);

  state.srsQueue = srsClean.queue;
  state.srsPos = srsClean.pos;
  state.srsMaxPos = srsClean.maxPos;
  state.sessionHistory.srs = srsClean.hist;

  state.cramQueue = cramClean.queue;
  state.cramPos = cramClean.pos;
  state.cramMaxPos = cramClean.maxPos;
  state.sessionHistory.cram = cramClean.hist;

  state.lastHidden = {
    id: curId,
    mode: state.mode,
    wasEarly,
    hadInSrs,
    srsRestorePos: state.mode === "srs" ? srsClean.pos : (hadInSrs ? clamp(srsOrigIdx, 0, srsClean.queue.length) : -1),
    srsWasBeforePos,
    srsSnap,
    prevSrsMaxPos,
    hadInCram,
    cramRestorePos: state.mode === "cram" ? cramClean.pos : (hadInCram ? clamp(cramOrigIdx, 0, cramClean.queue.length) : -1),
    cramWasBeforePos,
    cramSnap,
    prevCramMaxPos
  };
  state.revealed = false;
  state.picked = {};

  if (state.mode === "srs") {
    ensureSrsQueueHasWork();
  }
  updateFilterCounts();
  saveState();
  render();
}

function undoLastHide() {
  if (!state.lastHidden) return;
  const {
    id, mode, wasEarly,
    hadInSrs, srsRestorePos, srsWasBeforePos, srsSnap, prevSrsMaxPos,
    hadInCram, cramRestorePos, cramWasBeforePos, cramSnap, prevCramMaxPos
  } = state.lastHidden;

  state.hidden = state.hidden.filter(x => x !== id);

  if (hadInSrs && srsRestorePos >= 0) {
    const sIdx = clamp(srsRestorePos, 0, state.srsQueue.length);
    if (state.srsQueue[sIdx] !== id) {
      insertQueueItems("srs", sIdx, [id], [srsSnap || null]);
    }
    if (mode === "srs" && state.mode === "srs") {
      state.srsPos = sIdx;
      if (wasEarly) state.srsEarly = true;
    } else if (srsWasBeforePos) {
      state.srsPos = clamp(state.srsPos + 1, 0, state.srsQueue.length);
    }
    state.srsMaxPos = clamp(Math.max(state.srsPos, prevSrsMaxPos), state.srsPos, state.srsQueue.length);
  }

  if (hadInCram && cramRestorePos >= 0 && !state.cramQueue.includes(id)) {
    const cIdx = clamp(cramRestorePos, 0, state.cramQueue.length);
    insertQueueItems("cram", cIdx, [id], [cramSnap || null]);
    if (mode === "cram" && state.mode === "cram") {
      state.cramPos = cIdx;
    } else if (cramWasBeforePos) {
      state.cramPos = clamp(state.cramPos + 1, 0, state.cramQueue.length);
    }
    state.cramMaxPos = clamp(Math.max(state.cramPos, prevCramMaxPos), state.cramPos, state.cramQueue.length);
  }

  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  updateFilterCounts();
  saveState();
  render();
}

function restoreOneCard(id) {
  state.hidden = state.hidden.filter(x => x !== id);
  if (state.lastHidden && state.lastHidden.id === id) state.lastHidden = null;
  const c = hasOwn(byId, id) ? byId[id] : null;
  updateFilterCounts();
  let modifiedQueue = false;
  if (c && matchesFilter(c)) {
    if (!state.cramQueue.includes(id)) {
      insertQueueItems("cram", state.cramPos, [id], [null]);
      modifiedQueue = true;
    }
    const rec = hasOwn(state.srs, id) ? state.srs[id] : null;
    const now = Date.now();
    const isDueOrNew = !rec || rec.state === "new" ||
      (rec.state === "learning" ? rec.due <= now + state.srsConfig.learnAheadMin * 60000 + 1000 : getEffectiveDue(rec, state.srsConfig, now) <= now);
    if (isDueOrNew) {
      if (state.srsEarly) {
        state.srsEarly = false;
        const buckets = buildSrsBuckets(CARDS.filter(matchesFilter), state.srs, now, state.shuffle);
        state.srsQueue = buckets.queue;
        state.srsPos = 0;
        state.srsMaxPos = 0;
        state.sessionHistory.srs = [];
        modifiedQueue = true;
      } else if (!state.srsQueue.slice(state.srsPos).includes(id)) {
        insertQueueItems("srs", state.srsPos, [id], [null]);
        modifiedQueue = true;
      }
    }
  }
  if (modifiedQueue) {
    state.revealed = false;
    state.picked = {};
    state.hiddenRestored = true;
  }
  saveState();
  render();
}

function closeHiddenView() {
  state.view = "study";
  if (state.hiddenRestored) {
    state.revealed = false;
    state.picked = {};
    state.hiddenRestored = false;
  }
  render();
}

function restoreAllCards() {
  if (state.hidden.length === 0) return;
  state.hidden = [];
  state.lastHidden = null;
  state.hiddenRestored = false;
  state.view = "study";
  updateFilterCounts();
  rebuildActiveMode(false);
}

function gradeSrs(rating, nowMs) {
  if (state.mode !== "srs") return;
  if (state.srsPos >= state.srsQueue.length) return;
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  const curId = state.srsQueue[state.srsPos];
  const existingSnap = getStepSnapshot("srs", state.srsPos);

  let basePrevSrsRec;
  let basePrevReviews;
  let basePrevCorrect;

  const daily = ensureTodayDaily(now);

  if (existingSnap) {
    // Revert prior grade when re-grading via Previous
    if (existingSnap.prevSrsRec) {
      state.srs[curId] = { ...existingSnap.prevSrsRec };
    } else {
      delete state.srs[curId];
    }
    state.stats.reviews = Math.max(0, state.stats.reviews - (existingSnap.deltaReviews || 0));
    state.stats.correct = clamp(state.stats.correct - (existingSnap.deltaCorrect || 0), 0, state.stats.reviews);
    if (existingSnap.dailyDate === daily.date) {
      daily.newStudied = Math.max(0, daily.newStudied - (existingSnap.deltaNewStudied || 0));
      daily.reviews = Math.max(0, daily.reviews - (existingSnap.deltaDailyReviews || 0));
    }
    basePrevSrsRec = existingSnap.prevSrsRec ? { ...existingSnap.prevSrsRec } : null;
    basePrevReviews = existingSnap.prevStatsReviews;
    basePrevCorrect = existingSnap.prevStatsCorrect;
  } else {
    basePrevSrsRec = hasOwn(state.srs, curId) ? { ...state.srs[curId] } : null;
    basePrevReviews = state.stats.reviews;
    basePrevCorrect = state.stats.correct;
  }

  const prevRec = getSrsRecord(curId);
  const nextRec = computeSrsTransition(prevRec, rating, now);
  state.srs[curId] = nextRec;

  const deltaReviews = 1;
  const deltaCorrect = rating !== "again" ? 1 : 0;
  const deltaNewStudied = (!basePrevSrsRec || basePrevSrsRec.state === "new") ? 1 : 0;
  const deltaDailyReviews = 1;
  state.stats.reviews += deltaReviews;
  state.stats.correct += deltaCorrect;
  daily.newStudied += deltaNewStudied;
  daily.reviews += deltaDailyReviews;

  while (state.sessionHistory.srs.length <= state.srsPos) {
    state.sessionHistory.srs.push(null);
  }
  state.sessionHistory.srs[state.srsPos] = {
    cardId: curId,
    prevSrsRec: basePrevSrsRec,
    prevCramDone: false,
    prevStatsReviews: basePrevReviews,
    prevStatsCorrect: basePrevCorrect,
    mode: "srs",
    grade: rating,
    deltaReviews,
    deltaCorrect,
    dailyDate: daily.date,
    deltaNewStudied,
    deltaDailyReviews
  };

  // Deduplicate any future copies of curId in the queue
  for (let i = state.srsQueue.length - 1; i > state.srsPos; i--) {
    if (state.srsQueue[i] === curId) {
      const removedSnap = removeQueueIndex("srs", i);
      if (removedSnap && removedSnap.cardId === curId) {
        state.stats.reviews = Math.max(0, state.stats.reviews - (removedSnap.deltaReviews || 0));
        state.stats.correct = clamp(state.stats.correct - (removedSnap.deltaCorrect || 0), 0, state.stats.reviews);
        if (removedSnap.dailyDate === daily.date) {
          daily.newStudied = Math.max(0, daily.newStudied - (removedSnap.deltaNewStudied || 0));
          daily.reviews = Math.max(0, daily.reviews - (removedSnap.deltaDailyReviews || 0));
        }
      }
    }
  }

  // Enforce daily new-card cap on remaining queued new cards
  if (state.srsConfig.newPerDay > 0 && !state.srsEarly) {
    let allowedNew = Math.max(0, state.srsConfig.newPerDay + daily.extraNew - daily.newStudied);
    let keptNew = 0;
    for (let i = state.srsPos + 1; i < state.srsQueue.length; i++) {
      const id = state.srsQueue[i];
      const r = hasOwn(state.srs, id) ? state.srs[id] : null;
      if (!r || r.state === "new") {
        if (keptNew < allowedNew) {
          keptNew += 1;
        } else {
          removeQueueIndex("srs", i);
          i -= 1;
        }
      }
    }
  }

  const remainingAfter = state.srsQueue.length - (state.srsPos + 1);
  if (rating === "again") {
    if (remainingAfter > 0) {
      const insertAt = Math.min(state.srsPos + 4, state.srsQueue.length);
      insertQueueItems("srs", insertAt, [curId], [null]);
    } else {
      insertQueueItems("srs", state.srsPos + 1, [curId], [null]);
    }
  }
  if (!state.srsEarly) {
    // Surface learning and review cards that became due
    const activeCards = CARDS.filter(matchesFilter);
    const newlyDueLearning = [];
    const newlyDueReview = [];
    for (const c of activeCards) {
      if (c.id === curId) continue;
      const r = hasOwn(state.srs, c.id) ? state.srs[c.id] : null;
      if (!r) continue;
      if (r.state === "learning" && r.due <= now) {
        newlyDueLearning.push({ id: c.id, due: r.due });
      } else if (r.state === "review") {
        const effDue = getEffectiveDue(r, state.srsConfig, now);
        if (effDue <= now) newlyDueReview.push({ id: c.id, due: effDue });
      }
    }
    newlyDueLearning.sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]));
    newlyDueReview.sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]));
    const urgentIds = newlyDueLearning.map(x => x.id);
    if (urgentIds.length > 0) {
      const urgentSet = new Set(urgentIds);
      for (let i = state.srsQueue.length - 1; i > state.srsPos; i--) {
        if (urgentSet.has(state.srsQueue[i])) removeQueueIndex("srs", i);
      }
      insertQueueItems("srs", state.srsPos + 1, urgentIds);
    }
    if (newlyDueReview.length > 0) {
      const futureSet = new Set(state.srsQueue.slice(state.srsPos + 1));
      const missingDue = newlyDueReview.map(x => x.id).filter(id => !futureSet.has(id));
      if (missingDue.length > 0) {
        const afterUrgent = state.srsPos + 1 + urgentIds.length;
        insertQueueItems("srs", afterUrgent, missingDue);
      }
    }
  }

  state.srsPos += 1;
  state.srsMaxPos = Math.max(state.srsMaxPos, state.srsPos);
  trimSrsHistory();

  // Pull learn-ahead or newly due cards when queue ends
  if (state.srsPos >= state.srsQueue.length) {
    if (state.srsEarly) {
      state.srsEarly = false;
    }
    const activeCards = CARDS.filter(matchesFilter);
    const buckets = buildSrsBuckets(activeCards, state.srs, now, state.shuffle);
    if (buckets.queue.length > 0) {
      state.srsQueue = state.srsQueue.concat(buckets.queue);
      trimSrsHistory();
    }
  }

  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
  if (typeof window !== "undefined" && window.scrollTo) {
    window.scrollTo(0, 0);
  }
}

function studyNextDueEarly(nowMs) {
  const now = typeof nowMs === "number" ? nowMs : Date.now();
  const activeCards = CARDS.filter(matchesFilter);
  const upcoming = activeCards
    .map(c => {
      const r = hasOwn(state.srs, c.id) ? state.srs[c.id] : null;
      return { id: c.id, due: r ? getEffectiveDue(r, state.srsConfig, now) : 0 };
    })
    .filter(x => x.due > now)
    .sort((a, b) => a.due - b.due || (cardOrderMap[a.id] - cardOrderMap[b.id]))
    .slice(0, EARLY_STUDY_BATCH)
    .map(x => x.id);
  if (upcoming.length === 0) {
    rebuildSrsQueue(now);
    return;
  }
  state.srsQueue = upcoming;
  state.srsPos = 0;
  state.srsMaxPos = 0;
  state.sessionHistory.srs = [];
  state.srsEarly = true;
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
}

function undoCramStepSnapshot(snap, curPos, curId) {
  if (!snap || snap.cardId !== curId) return;
  state.stats.reviews = Math.max(0, state.stats.reviews - (snap.deltaReviews || 0));
  state.stats.correct = clamp(state.stats.correct - (snap.deltaCorrect || 0), 0, state.stats.reviews);
  state.cramDoneCount = Math.max(0, state.cramDoneCount - (snap.deltaDoneCount || 0));
  state.cramAgainCount = Math.max(0, state.cramAgainCount - (snap.deltaAgainCount || 0));
  for (let i = state.cramQueue.length - 1; i > curPos; i--) {
    if (state.cramQueue[i] === curId) {
      const futureSnap = removeQueueIndex("cram", i);
      if (futureSnap && futureSnap.cardId === curId) {
        state.stats.reviews = Math.max(0, state.stats.reviews - (futureSnap.deltaReviews || 0));
        state.stats.correct = clamp(state.stats.correct - (futureSnap.deltaCorrect || 0), 0, state.stats.reviews);
        state.cramDoneCount = Math.max(0, state.cramDoneCount - (futureSnap.deltaDoneCount || 0));
        state.cramAgainCount = Math.max(0, state.cramAgainCount - (futureSnap.deltaAgainCount || 0));
      }
    }
  }
  const otherGood = state.sessionHistory.cram.some((s, idx) => idx !== curPos && s && s.cardId === curId && s.grade === "good");
  if (snap.prevCramDone || otherGood) {
    if (!state.cramDone.includes(curId)) state.cramDone.push(curId);
  } else {
    state.cramDone = state.cramDone.filter(id => id !== curId);
  }
}

function cramGood() {
  if (state.mode !== "cram") return;
  if (state.cramPos >= state.cramQueue.length) return;
  const curId = state.cramQueue[state.cramPos];
  const existingSnap = getStepSnapshot("cram", state.cramPos);

  let basePrevCramDone;
  let basePrevReviews;
  let basePrevCorrect;

  if (existingSnap) {
    undoCramStepSnapshot(existingSnap, state.cramPos, curId);
    basePrevCramDone = existingSnap.prevCramDone;
    basePrevReviews = existingSnap.prevStatsReviews;
    basePrevCorrect = existingSnap.prevStatsCorrect;
  } else {
    basePrevCramDone = state.cramDone.includes(curId);
    basePrevReviews = state.stats.reviews;
    basePrevCorrect = state.stats.correct;
  }

  if (!state.cramDone.includes(curId)) {
    state.cramDone.push(curId);
  }
  state.cramDoneCount += 1;
  state.stats.reviews += 1;
  state.stats.correct += 1;

  while (state.sessionHistory.cram.length <= state.cramPos) {
    state.sessionHistory.cram.push(null);
  }
  state.sessionHistory.cram[state.cramPos] = {
    cardId: curId,
    prevSrsRec: null,
    prevCramDone: basePrevCramDone,
    prevStatsReviews: basePrevReviews,
    prevStatsCorrect: basePrevCorrect,
    mode: "cram",
    grade: "good",
    deltaReviews: 1,
    deltaCorrect: 1,
    deltaDoneCount: 1,
    deltaAgainCount: 0
  };

  state.cramPos += 1;
  state.cramMaxPos = Math.max(state.cramMaxPos, state.cramPos);
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
  if (typeof window !== "undefined" && window.scrollTo) {
    window.scrollTo(0, 0);
  }
}

function cramAgain() {
  if (state.mode !== "cram") return;
  if (state.cramPos >= state.cramQueue.length) return;
  const curId = state.cramQueue[state.cramPos];
  const existingSnap = getStepSnapshot("cram", state.cramPos);

  let basePrevCramDone;
  let basePrevReviews;
  let basePrevCorrect;

  if (existingSnap) {
    undoCramStepSnapshot(existingSnap, state.cramPos, curId);
    basePrevCramDone = existingSnap.prevCramDone;
    basePrevReviews = existingSnap.prevStatsReviews;
    basePrevCorrect = existingSnap.prevStatsCorrect;
  } else {
    basePrevCramDone = state.cramDone.includes(curId);
    basePrevReviews = state.stats.reviews;
    basePrevCorrect = state.stats.correct;
  }

  state.cramAgainCount += 1;
  state.stats.reviews += 1;

  while (state.sessionHistory.cram.length <= state.cramPos) {
    state.sessionHistory.cram.push(null);
  }
  state.sessionHistory.cram[state.cramPos] = {
    cardId: curId,
    prevSrsRec: null,
    prevCramDone: basePrevCramDone,
    prevStatsReviews: basePrevReviews,
    prevStatsCorrect: basePrevCorrect,
    mode: "cram",
    grade: "again",
    deltaReviews: 1,
    deltaCorrect: 0,
    deltaDoneCount: 0,
    deltaAgainCount: 1
  };

  const insertAt = Math.min(state.cramPos + 5, state.cramQueue.length);
  insertQueueItems("cram", insertAt, [curId], [null]);
  state.cramPos += 1;
  state.cramMaxPos = Math.max(state.cramMaxPos, state.cramPos);
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
  if (typeof window !== "undefined" && window.scrollTo) {
    window.scrollTo(0, 0);
  }
}

function toggleOption(letter, isSingle, refocus = false) {
  if (state.revealed) return;
  if (isSingle) {
    const was = !!state.picked[letter];
    state.picked = {};
    if (!was) state.picked[letter] = true;
  } else {
    state.picked[letter] = !state.picked[letter];
  }
  render();
  if (refocus) {
    const row = elStage.querySelector(`.opt-row[data-opt="${letter}"]`);
    if (row && row.focus) row.focus();
  }
}

function reveal() {
  const { queue, pos } = getCurrentQueueAndPos();
  if (pos >= queue.length) return;
  state.revealed = true;
  state.lastHidden = null;
  render();
}

function goPrev() {
  if (state.mode === "srs") {
    if (state.srsPos <= 0) return;
    state.srsMaxPos = Math.max(state.srsMaxPos, state.srsPos);
    state.srsPos -= 1;
  } else {
    if (state.cramPos <= 0) return;
    state.cramMaxPos = Math.max(state.cramMaxPos, state.cramPos);
    state.cramPos -= 1;
  }
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
}

function goNextBrowse() {
  if (state.mode === "srs") {
    if (state.srsPos + 1 >= state.srsQueue.length) return;
    state.srsPos += 1;
    state.srsMaxPos = Math.max(state.srsMaxPos, state.srsPos);
  } else {
    if (state.cramPos + 1 >= state.cramQueue.length) return;
    state.cramPos += 1;
    state.cramMaxPos = Math.max(state.cramMaxPos, state.cramPos);
  }
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  saveState();
  render();
}

function switchMode(nextMode) {
  if (nextMode !== "srs" && nextMode !== "cram") return;
  state.mode = nextMode;
  state.view = "study";
  state.resetOpen = false;
  state.revealed = false;
  state.picked = {};
  state.lastHidden = null;
  if (nextMode === "srs") {
    rebuildSrsQueue();
  } else {
    const activeIds = CARDS.filter(matchesFilter).map(c => c.id);
    const activeSet = new Set(activeIds);
    const cramSet = new Set(state.cramQueue);
    const cramValid = state.cramQueue.length > 0 &&
      state.cramQueue.every(id => activeSet.has(id)) &&
      activeIds.every(id => cramSet.has(id));
    if (!cramValid) {
      rebuildCramQueue(true);
    } else {
      saveState();
      render();
    }
  }
}

function studyExtraNewToday(extraCount) {
  const daily = ensureTodayDaily();
  daily.extraNew += Math.max(1, Math.floor(extraCount || 20));
  rebuildSrsQueue();
}

function resetSrsProgress(filteredOnly) {
  if (filteredOnly) {
    const activeIds = CARDS.filter(matchesFilter).map(c => c.id);
    for (const id of activeIds) {
      delete state.srs[id];
    }
    state.srsEarly = false;
    state.sessionHistory.srs = [];
    state.resetOpen = false;
    if (state.mode === "srs") {
      rebuildSrsQueue();
    } else {
      state.srsQueue = [];
      state.srsPos = 0;
      state.srsMaxPos = 0;
      saveState();
      render();
    }
    showStatus(`Reset SRS progress for ${activeIds.length} filtered card(s). Free Cram unchanged.`, false);
    return;
  }
  state.srs = {};
  state.daily = defaultDaily();
  state.srsEarly = false;
  state.sessionHistory.srs = [];
  state.resetOpen = false;
  if (state.mode === "srs") {
    rebuildSrsQueue();
  } else {
    state.srsQueue = [];
    state.srsPos = 0;
    state.srsMaxPos = 0;
    saveState();
    render();
  }
  showStatus("Reset all SRS scheduling progress. Free Cram unchanged.", false);
}

function resetCramProgress(filteredOnly) {
  if (filteredOnly) {
    const activeIds = CARDS.filter(matchesFilter).map(c => c.id);
    const idSet = new Set(activeIds);
    state.cramDone = state.cramDone.filter(id => !idSet.has(id));
    state.cramDoneCount = 0;
    state.cramAgainCount = 0;
    state.sessionHistory.cram = [];
    state.resetOpen = false;
    if (state.mode === "cram") {
      rebuildCramQueue(true);
    } else {
      state.cramQueue = [];
      state.cramPos = 0;
      state.cramMaxPos = 0;
      saveState();
      render();
    }
    showStatus(`Reset Free Cram progress for ${activeIds.length} filtered card(s). SRS unchanged.`, false);
    return;
  }
  state.cramDone = [];
  state.cramDoneCount = 0;
  state.cramAgainCount = 0;
  state.sessionHistory.cram = [];
  state.resetOpen = false;
  if (state.mode === "cram") {
    rebuildCramQueue(true);
  } else {
    state.cramQueue = [];
    state.cramPos = 0;
    state.cramMaxPos = 0;
    saveState();
    render();
  }
  showStatus("Reset all Free Cram progress. SRS scheduling unchanged.", false);
}

function resetAllProgress() {
  state.srs = {};
  state.cramDone = [];
  state.stats = { reviews: 0, correct: 0 };
  state.daily = defaultDaily();
  state.cramDoneCount = 0;
  state.cramAgainCount = 0;
  state.srsEarly = false;
  state.sessionHistory = { srs: [], cram: [] };
  state.resetOpen = false;
  rebuildActiveMode(true);
  showStatus("Reset both SRS and Free Cram study progress.", false);
}

function renderConfirmBar() {
  if (!state.resetOpen) {
    elConfirmBar.classList.remove("visible");
    return;
  }
  const activeCount = CARDS.filter(matchesFilter).length;
  const filtered = hasActiveFilter();
  const inSrs = state.mode === "srs";
  const modeName = inSrs ? "SRS" : "Free Cram";
  const otherName = inSrs ? "Free Cram" : "SRS";

  if (filtered) {
    elConfirmDesc.textContent = `Reset ${modeName} progress only (${otherName} stays untouched), or clear both modes across the deck.`;
    elConfirmActions.innerHTML =
      `<button class="btn btn-again" id="btn-confirm-reset-mode-filter" type="button">Reset ${modeName} (filter: ${activeCount})</button>` +
      `<button class="btn btn-again" id="btn-confirm-reset-mode-all" type="button">Reset all ${modeName}</button>` +
      `<button class="btn btn-subtle" id="btn-confirm-reset-all" type="button">Reset SRS &amp; Cram</button>` +
      `<button class="btn" id="btn-confirm-cancel" type="button">Cancel</button>`;
    document.getElementById("btn-confirm-reset-mode-filter").onclick = () => (inSrs ? resetSrsProgress(true) : resetCramProgress(true));
    document.getElementById("btn-confirm-reset-mode-all").onclick = () => (inSrs ? resetSrsProgress(false) : resetCramProgress(false));
    document.getElementById("btn-confirm-reset-all").onclick = resetAllProgress;
    document.getElementById("btn-confirm-cancel").onclick = () => { state.resetOpen = false; renderConfirmBar(); };
  } else {
    elConfirmDesc.textContent = `Reset ${modeName} progress only (${otherName} stays untouched), or reset both modes.`;
    elConfirmActions.innerHTML =
      `<button class="btn btn-again" id="btn-confirm-reset-mode-all" type="button">Reset ${modeName} progress</button>` +
      `<button class="btn btn-subtle" id="btn-confirm-reset-all" type="button">Reset SRS &amp; Cram</button>` +
      `<button class="btn" id="btn-confirm-cancel" type="button">Cancel</button>`;
    document.getElementById("btn-confirm-reset-mode-all").onclick = () => (inSrs ? resetSrsProgress(false) : resetCramProgress(false));
    document.getElementById("btn-confirm-reset-all").onclick = resetAllProgress;
    document.getElementById("btn-confirm-cancel").onclick = () => { state.resetOpen = false; renderConfirmBar(); };
  }
  elConfirmNote.textContent = `Hidden cards (${state.hidden.length}) are not affected and remain manageable in Hidden (${state.hidden.length}).`;
  elConfirmBar.classList.add("visible");
}

function isWrongMcqReveal(c) {
  if (!state.revealed || !c || c.type !== "mcq") return false;
  const pickedLetters = Object.keys(state.picked).filter(k => state.picked[k]);
  if (pickedLetters.length === 0) return false;
  return !(pickedLetters.length === c.corr.length && pickedLetters.every(l => c.corr.includes(l)));
}

function renderKbdHint(c) {
  const toggleItem = (c && c.type === "mcq" && !state.revealed)
    ? `<span class="kbd-item"><span class="kbd-keys"><kbd>A</kbd><span class="kbd-dash">\u2013</span><kbd>E</kbd></span><span>Toggle</span></span>`
    : "";
  const spaceLabel = !state.revealed
    ? "Reveal"
    : (isWrongMcqReveal(c) ? "Again" : (state.mode === "srs" ? "Good" : "Good / Next"));
  elKbdHint.innerHTML =
    toggleItem +
    `<span class="kbd-item"><span class="kbd-keys"><kbd>Space</kbd></span><span>${spaceLabel}</span></span>` +
    `<span class="kbd-item"><span class="kbd-keys"><kbd>H</kbd></span><span>Hide</span></span>` +
    `<span class="kbd-item"><span class="kbd-keys"><kbd>&larr;</kbd><kbd>&rarr;</kbd></span><span>Nav</span></span>`;
}

function renderGoalBtn(nowMs) {
  if (!elGoalBtn) return;
  const cfg = state.srsConfig;
  const daily = ensureTodayDaily(nowMs);
  const inSettings = state.view === "settings";
  let text = "";
  let tip = "Daily goal & SRS settings";
  let done = false;

  if (cfg.dailyGoal > 0) {
    text = `${daily.reviews}/${cfg.dailyGoal}`;
    done = daily.reviews >= cfg.dailyGoal;
    tip = `Daily goal: ${daily.reviews} / ${cfg.dailyGoal} reviews today`;
  } else if (cfg.newPerDay > 0) {
    const target = cfg.newPerDay + daily.extraNew;
    text = `${daily.newStudied}/${target}`;
    done = daily.newStudied >= target;
    tip = `New cards today: ${daily.newStudied} / ${target}`;
  }

  elGoalCount.textContent = text;
  elGoalBtn.setAttribute("aria-label", tip);
  elGoalBtn.setAttribute("data-tip", tip);
  elGoalBtn.setAttribute("aria-pressed", String(inSettings));
  elGoalBtn.classList.toggle("active", inSettings);
  elGoalBtn.classList.toggle("is-empty", !text && !inSettings);
  elGoalBtn.classList.toggle("is-goal-done", done && !inSettings);
}

function getDailySuggestInfo(cfg, nowMs) {
  const hSet = hiddenSet();
  let unseen = 0;
  for (const c of CARDS) {
    if (hSet.has(c.id)) continue;
    const r = hasOwn(state.srs, c.id) ? state.srs[c.id] : null;
    if (!r || r.state === "new") unseen += 1;
  }
  const horizon = getExamHorizon(cfg, nowMs);
  if (!horizon.active || unseen === 0) return { unseen, suggested: 0, studyDays: 0 };
  const daysLeft = horizon.remainingMin / 1440;
  const studyDays = daysLeft >= 2 ? Math.max(1, Math.floor(daysLeft) - 1) : 1;
  const suggested = clamp(Math.ceil(unseen / studyDays), 1, 500);
  return { unseen, suggested, studyDays };
}

function renderExamPill(nowMs) {
  if (!elExamPill) return;
  const cfg = state.srsConfig;
  if (state.mode !== "srs" || !cfg.examDate) {
    elExamPill.hidden = true;
    return;
  }
  const horizon = getExamHorizon(cfg, nowMs);
  const shortDate = formatShortDate(cfg.examDate);
  let suffix = "";
  if (horizon.passed) {
    suffix = " (passed)";
  } else if (horizon.remainingMin < 1440) {
    suffix = ` (${formatInterval(horizon.remainingMin)})`;
  } else {
    suffix = ` (${Math.ceil(horizon.remainingMin / 1440)}d)`;
  }
  elExamPill.innerHTML = `${ICONS.calendar}<span>Exam ${escHtml(shortDate)}${escHtml(suffix)}</span>`;
  elExamPill.hidden = false;
}

function closeSettingsView() {
  state.view = "study";
  if (state.mode === "srs") {
    rebuildSrsQueue();
  } else {
    saveState();
    render();
  }
}

function renderSettingsPreview(cfg, nowMs) {
  const newRec = defaultSrsRecord(cfg);
  const learn2Rec = { state: "learning", reps: 0, intervalMin: cfg.goodStepMin, ease: cfg.startEase, due: nowMs, lapses: 0 };
  const rev1dRec = { state: "review", reps: 1, intervalMin: 1440, ease: cfg.startEase, due: nowMs, lapses: 0 };
  const rev3dRec = { state: "review", reps: 2, intervalMin: 3 * 1440, ease: cfg.startEase, due: nowMs, lapses: 0 };
  const rows = [
    ["New card", newRec],
    ["Learning (step 2)", learn2Rec],
    ["Review (1d)", rev1dRec],
    ["Review (3d)", rev3dRec]
  ];
  return rows.map(([label, rec]) => {
    const a = formatInterval(computeSrsTransition(rec, "again", nowMs, cfg).intervalMin);
    const h = formatInterval(computeSrsTransition(rec, "hard", nowMs, cfg).intervalMin);
    const g = formatInterval(computeSrsTransition(rec, "good", nowMs, cfg).intervalMin);
    const e = formatInterval(computeSrsTransition(rec, "easy", nowMs, cfg).intervalMin);
    return `<tr><td>${escHtml(label)}</td><td>${escHtml(a)}</td><td>${escHtml(h)}</td><td>${escHtml(g)}</td><td>${escHtml(e)}</td></tr>`;
  }).join("");
}

function getExamStatusHtml(cfg, nowMs) {
  if (!cfg.examDate) {
    return `<div class="exam-status is-muted">No exam date set. Standard SM-2 intervals apply with no deadline compression.</div>`;
  }
  const horizon = getExamHorizon(cfg, nowMs);
  const dateLabel = formatShortDate(cfg.examDate);
  if (horizon.passed) {
    return `<div class="exam-status is-muted">Exam date (${escHtml(dateLabel)}) has passed. Deadline scaling is inactive until you update or clear it.</div>`;
  }
  const leftLabel = formatTimeUntil(horizon.remainingMin * 60000);
  const hCap = formatInterval(horizon.hardCap);
  const gCap = formatInterval(horizon.goodCap);
  const eCap = formatInterval(horizon.easyCap);
  return `<div class="exam-status"><strong>${escHtml(leftLabel)}</strong> until ${escHtml(dateLabel)} (08:00). Review caps auto\u2010scale smoothly: Hard &le; ${escHtml(hCap)}, Good &le; ${escHtml(gCap)}, Easy &le; ${escHtml(eCap)}.</div>`;
}

function renderSettingsPanel(nowMs) {
  elUndoBar.classList.remove("visible");
  elKbdHint.style.display = "none";
  elStats.innerHTML = `<span>SRS Settings</span>`;
  elProgress.style.width = "0%";

  const cfg = state.srsConfig;
  const activePreset = detectSrsPreset(cfg);
  const presetBtns = Object.entries(SRS_PRESETS).map(([key, p]) => `
    <button class="preset-btn${activePreset === key ? " active" : ""}" data-preset="${key}" type="button" aria-pressed="${activePreset === key ? "true" : "false"}">
      <span class="preset-name">${escHtml(p.label)}</span>
      <span class="preset-sub">${escHtml(p.desc)}</span>
      <span class="preset-meta">Good ${p.goodStepMin}m &rarr; ${formatInterval(p.gradHours * 60)}, Easy ${formatInterval(p.easyHours * 60)}, ${p.intervalMod.toFixed(1)}&times;</span>
    </button>
  `).join("");

  elStage.innerHTML = `
    <div class="hidden-panel-head">
      <h2>SRS Settings</h2>
      <div class="btn-group">
        <button class="btn btn-subtle" id="btn-srs-defaults" type="button">Reset Defaults</button>
        <button class="btn btn-primary" id="btn-srs-done" type="button">Done</button>
      </div>
    </div>

    <section class="settings-section">
      <h3 class="settings-sec-title">Exam Date (Optional Horizon Scaling)</h3>
      <p class="settings-desc">Set your exam date to keep reviews inside your remaining window. Intervals stay normal when plenty of time remains, then compress smoothly (Hard &le; 35%, Good &le; 55%, Easy &le; 80% of remaining time) so cards return before exam morning without piling up all at once.</p>
      <div class="exam-row">
        <input class="settings-input" id="cfg-exam-date" type="date" value="${escHtml(cfg.examDate)}" aria-label="Exam date">
        <button class="btn btn-subtle" id="btn-exam-clear" type="button"${cfg.examDate ? "" : " disabled"}>Clear date</button>
      </div>
      <div id="cfg-exam-status">${getExamStatusHtml(cfg, nowMs)}</div>
    </section>

    <section class="settings-section">
      <h3 class="settings-sec-title">Daily Limits &amp; Goal</h3>
      <p class="settings-desc">Cap how many brand\u2010new cards enter SRS each day (0 = unlimited, like Anki&rsquo;s New/day setting) or set a daily review target. Learning and due reviews always remain available.</p>
      <div class="param-grid">
        <div class="param-field">
          <label for="cfg-new-per-day"><span>New cards / day</span><span class="param-unit">0 = unlimited</span></label>
          <input class="settings-input" id="cfg-new-per-day" type="number" min="0" max="500" step="5" value="${cfg.newPerDay}">
        </div>
        <div class="param-field">
          <label for="cfg-daily-goal"><span>Daily review goal</span><span class="param-unit">0 = off</span></label>
          <input class="settings-input" id="cfg-daily-goal" type="number" min="0" max="1000" step="10" value="${cfg.dailyGoal}">
        </div>
      </div>
      <div class="daily-suggest-row" id="cfg-daily-summary"></div>
    </section>

    <section class="settings-section">
      <h3 class="settings-sec-title">Study Pace Preset</h3>
      <div class="preset-grid">${presetBtns}</div>
    </section>

    <section class="settings-section">
      <h3 class="settings-sec-title">Fine\u2010Tune Schedule</h3>
      <div class="param-grid">
        <div class="param-field">
          <label for="cfg-interval-mod"><span>Interval multiplier</span><span class="param-unit">0.5&times; &ndash; 2.0&times;</span></label>
          <input class="settings-input" id="cfg-interval-mod" type="number" min="0.5" max="2.0" step="0.1" value="${cfg.intervalMod.toFixed(1)}">
        </div>
        <div class="param-field">
          <label for="cfg-max-days"><span>Max review interval</span><span class="param-unit">1 &ndash; 365 days</span></label>
          <input class="settings-input" id="cfg-max-days" type="number" min="1" max="365" step="1" value="${cfg.maxDays}">
        </div>
        <div class="param-field">
          <label for="cfg-grad-hours"><span>New card Good graduation</span><span class="param-unit">hours (1 &ndash; 168)</span></label>
          <input class="settings-input" id="cfg-grad-hours" type="number" min="1" max="168" step="1" value="${cfg.gradHours}">
        </div>
        <div class="param-field">
          <label for="cfg-easy-hours"><span>New card Easy interval</span><span class="param-unit">hours (2 &ndash; 336)</span></label>
          <input class="settings-input" id="cfg-easy-hours" type="number" min="2" max="336" step="1" value="${cfg.easyHours}">
        </div>
        <div class="param-field">
          <label for="cfg-again-min"><span>Again learning step</span><span class="param-unit">minutes (1 &ndash; 30)</span></label>
          <input class="settings-input" id="cfg-again-min" type="number" min="1" max="30" step="1" value="${cfg.againMin}">
        </div>
        <div class="param-field">
          <label for="cfg-good-step"><span>Good learning step</span><span class="param-unit">minutes (2 &ndash; 120)</span></label>
          <input class="settings-input" id="cfg-good-step" type="number" min="2" max="120" step="1" value="${cfg.goodStepMin}">
        </div>
        <div class="param-field">
          <label for="cfg-start-ease"><span>Starting ease factor</span><span class="param-unit">1.30 &ndash; 3.00</span></label>
          <input class="settings-input" id="cfg-start-ease" type="number" min="1.3" max="3.0" step="0.05" value="${cfg.startEase.toFixed(2)}">
        </div>
        <div class="param-field">
          <label for="cfg-learn-ahead"><span>Learn\u2010ahead window</span><span class="param-unit">minutes (0 &ndash; 60)</span></label>
          <input class="settings-input" id="cfg-learn-ahead" type="number" min="0" max="60" step="1" value="${cfg.learnAheadMin}">
        </div>
      </div>
    </section>

    <section class="settings-section">
      <h3 class="settings-sec-title">Live Interval Preview</h3>
      <div class="table-wrap">
        <table class="preview-table">
          <thead>
            <tr><th>Card State</th><th>1 Again</th><th>2 Hard</th><th>3 Good</th><th>4 Easy</th></tr>
          </thead>
          <tbody id="cfg-preview-body">${renderSettingsPreview(cfg, nowMs)}</tbody>
        </table>
      </div>
      <ul class="algo-notes">
        <li><strong>SM\u20102 Ease Growth:</strong> After graduation, each <strong>Good</strong> multiplies the interval by the card&rsquo;s ease (e.g. 1d &rarr; 2.3d &rarr; 5.3d). <strong>Easy</strong> boosts ease (+0.15) and adds a 1.3&times; bonus; <strong>Hard</strong> grows by 1.2&times; and lowers ease (&minus;0.15); <strong>Again</strong> resets to learning and lowers ease (&minus;0.20).</li>
        <li><strong>Early\u2010Review Protection:</strong> Reviewing ahead of schedule scales interval growth proportionally to elapsed time so studying early never inflates intervals artificially.</li>
        <li><strong>Non\u2010Destructive Exam Cap:</strong> Setting or changing an exam date pulls post\u2010exam cards smoothly into your remaining study window without overwriting stored review history.</li>
      </ul>
    </section>
  `;

  const elDate = document.getElementById("cfg-exam-date");
  const elClear = document.getElementById("btn-exam-clear");
  const elExamStatus = document.getElementById("cfg-exam-status");
  const elDailySummary = document.getElementById("cfg-daily-summary");
  const elPreviewBody = document.getElementById("cfg-preview-body");
  const inputs = {
    newPerDay: document.getElementById("cfg-new-per-day"),
    dailyGoal: document.getElementById("cfg-daily-goal"),
    intervalMod: document.getElementById("cfg-interval-mod"),
    maxDays: document.getElementById("cfg-max-days"),
    gradHours: document.getElementById("cfg-grad-hours"),
    easyHours: document.getElementById("cfg-easy-hours"),
    againMin: document.getElementById("cfg-again-min"),
    goodStepMin: document.getElementById("cfg-good-step"),
    startEase: document.getElementById("cfg-start-ease"),
    learnAheadMin: document.getElementById("cfg-learn-ahead")
  };

  function updateDailySummary(now) {
    const daily = ensureTodayDaily(now);
    const sug = getDailySuggestInfo(state.srsConfig, now);
    const leftText = `<span class="daily-today-meta">Today: <strong>${daily.reviews}</strong> reviews, <strong>${daily.newStudied}</strong> new learned (${sug.unseen} unseen left)</span>`;
    const sugBtn = sug.suggested > 0
      ? `<button class="btn btn-subtle btn-suggest" id="btn-auto-daily" type="button">Auto\u2010set: ${sug.suggested} new/day (${sug.studyDays}d pace)</button>`
      : "";
    elDailySummary.innerHTML = leftText + sugBtn;
    const elAuto = document.getElementById("btn-auto-daily");
    if (elAuto) {
      elAuto.onclick = () => {
        inputs.newPerDay.value = String(sug.suggested);
        inputs.dailyGoal.value = String(sug.suggested);
        syncSettingsLive(true);
      };
    }
  }

  function syncSettingsLive(normalizeInputs) {
    const raw = {
      examDate: elDate.value,
      newPerDay: inputs.newPerDay.value,
      dailyGoal: inputs.dailyGoal.value,
      againMin: inputs.againMin.value,
      goodStepMin: inputs.goodStepMin.value,
      gradHours: inputs.gradHours.value,
      easyHours: inputs.easyHours.value,
      startEase: inputs.startEase.value,
      intervalMod: inputs.intervalMod.value,
      maxDays: inputs.maxDays.value,
      learnAheadMin: inputs.learnAheadMin.value
    };
    state.srsConfig = sanitizeSrsConfig(raw);
    const now = Date.now();
    if (normalizeInputs) {
      elDate.value = state.srsConfig.examDate;
      inputs.newPerDay.value = String(state.srsConfig.newPerDay);
      inputs.dailyGoal.value = String(state.srsConfig.dailyGoal);
      inputs.intervalMod.value = state.srsConfig.intervalMod.toFixed(1);
      inputs.maxDays.value = String(state.srsConfig.maxDays);
      inputs.gradHours.value = String(state.srsConfig.gradHours);
      inputs.easyHours.value = String(state.srsConfig.easyHours);
      inputs.againMin.value = String(state.srsConfig.againMin);
      inputs.goodStepMin.value = String(state.srsConfig.goodStepMin);
      inputs.startEase.value = state.srsConfig.startEase.toFixed(2);
      inputs.learnAheadMin.value = String(state.srsConfig.learnAheadMin);
    }
    elClear.disabled = !state.srsConfig.examDate;
    elExamStatus.innerHTML = getExamStatusHtml(state.srsConfig, now);
    elPreviewBody.innerHTML = renderSettingsPreview(state.srsConfig, now);
    updateDailySummary(now);
    const curPreset = detectSrsPreset(state.srsConfig);
    elStage.querySelectorAll(".preset-btn").forEach(btn => {
      const on = btn.dataset.preset === curPreset;
      btn.classList.toggle("active", on);
      btn.setAttribute("aria-pressed", String(on));
    });
    renderExamPill(now);
    renderGoalBtn(now);
    saveState();
  }

  updateDailySummary(nowMs);

  elDate.oninput = () => syncSettingsLive(false);
  elDate.onchange = () => syncSettingsLive(true);
  elClear.onclick = () => {
    elDate.value = "";
    syncSettingsLive(true);
  };
  Object.values(inputs).forEach(inp => {
    inp.oninput = () => syncSettingsLive(false);
    inp.onchange = () => syncSettingsLive(true);
  });

  elStage.querySelectorAll(".preset-btn").forEach(btn => {
    btn.onclick = () => {
      const p = SRS_PRESETS[btn.dataset.preset];
      if (!p) return;
      state.srsConfig = sanitizeSrsConfig({
        ...p,
        examDate: state.srsConfig.examDate,
        newPerDay: state.srsConfig.newPerDay,
        dailyGoal: state.srsConfig.dailyGoal
      });
      saveState();
      renderSettingsPanel(Date.now());
      renderExamPill(Date.now());
      renderGoalBtn(Date.now());
    };
  });

  document.getElementById("btn-srs-defaults").onclick = () => {
    state.srsConfig = defaultSrsConfig();
    saveState();
    renderSettingsPanel(Date.now());
    renderExamPill(Date.now());
    renderGoalBtn(Date.now());
  };
  document.getElementById("btn-srs-done").onclick = closeSettingsView;
}

function renderHiddenPanel() {
  elUndoBar.classList.remove("visible");
  elKbdHint.style.display = "none";
  elStats.innerHTML = `<span>Hidden <strong>${state.hidden.length}</strong></span>`;
  elProgress.style.width = "0%";

  let html = `
    <div class="hidden-panel-head">
      <h2>Hidden Cards (${state.hidden.length})</h2>
      <div class="btn-group">
        ${state.hidden.length ? `<button class="btn btn-subtle" id="btn-restore-all" type="button">Restore All</button>` : ""}
        <button class="btn btn-primary" id="btn-back-study" type="button">Back to Study</button>
      </div>
    </div>
  `;

  if (state.hidden.length === 0) {
    html += `<div class="done-box"><h2>No hidden cards</h2><p>Cards you mark with "Never show again" will appear here so you can bring them back at any time.</p></div>`;
  } else {
    html += `<p class="hidden-panel-sub">These cards are excluded from both SRS Mode and Free Cram until restored. Restore individual cards below or bring all of them back.</p>`;
    html += `<div class="hidden-list">`;
    for (const id of state.hidden) {
      const c = byId[id];
      if (!c) continue;
      const preview = stripHtml(c.q);
      const clipped = preview.length > 165 ? preview.slice(0, 162) + "..." : preview;
      html += `
        <div class="hidden-item">
          <div class="hidden-item-body">
            <div class="hidden-item-meta">${escHtml(c.topic)} / ${escHtml(c.qtype)}${c.source ? " / " + escHtml(c.source) : ""}</div>
            <div class="hidden-item-q">${escHtml(clipped)}</div>
          </div>
          <button class="btn-restore" data-restore="${escHtml(id)}" type="button">Restore</button>
        </div>
      `;
    }
    html += `</div>`;
  }

  elStage.innerHTML = html;
  document.getElementById("btn-back-study").onclick = closeHiddenView;
  const btnRestoreAll = document.getElementById("btn-restore-all");
  if (btnRestoreAll) btnRestoreAll.onclick = restoreAllCards;
  elStage.querySelectorAll("[data-restore]").forEach(btn => {
    btn.onclick = () => restoreOneCard(btn.dataset.restore);
  });
}

function renderSrsStats(buckets) {
  elStats.innerHTML =
    `<span>New <strong>${buckets.counts.newCount}</strong></span>` +
    `<span>Learn <strong>${buckets.counts.learnCount}</strong></span>` +
    `<span>Due <strong>${buckets.counts.dueCount}</strong></span>` +
    `<span class="stat-sep st-opt" aria-hidden="true"></span>` +
    `<span class="st-opt">Reviewed <strong>${state.stats.reviews}</strong></span>`;
}

function renderCramStats(posLabel, doneCount) {
  elStats.innerHTML =
    `<span>Card <strong>${posLabel}</strong></span>` +
    `<span class="stat-sep" aria-hidden="true"></span>` +
    `<span>Done <strong>${doneCount}</strong></span>`;
}

function formatExamAnswerBlank(c) {
  const pickedLetters = Object.keys(state.picked).filter(k => state.picked[k]).sort();
  if (!state.revealed) {
    if (pickedLetters.length === 0) {
      return `<span class="exam-answer-line is-empty" aria-hidden="true">&nbsp;</span>`;
    }
    return `<span class="exam-answer-line">${escHtml(pickedLetters.map(l => l.toLowerCase()).join(", "))}</span>`;
  }
  const corrStr = c.corr.map(l => l.toLowerCase()).join(", ");
  const pickedStr = pickedLetters.map(l => l.toLowerCase()).join(", ");
  const exactMatch = pickedLetters.length === c.corr.length && pickedLetters.every(l => c.corr.includes(l));
  if (exactMatch) {
    return `<span class="exam-answer-line"><span class="ans-right">${escHtml(corrStr)} &#10003;</span></span>`;
  }
  if (pickedLetters.length > 0) {
    return `<span class="exam-answer-line"><span class="ans-wrong">${escHtml(pickedStr)}</span><span class="ans-right">${escHtml(corrStr)}</span></span>`;
  }
  return `<span class="exam-answer-line"><span class="ans-right">${escHtml(corrStr)}</span></span>`;
}

function renderCardStage(c, nowMs) {
  elKbdHint.style.display = "";
  renderKbdHint(c);

  const curQueue = state.mode === "srs" ? state.srsQueue : state.cramQueue;
  const curPos = state.mode === "srs" ? state.srsPos : state.cramPos;
  const curMaxPos = state.mode === "srs" ? state.srsMaxPos : state.cramMaxPos;
  const stepSnap = getStepSnapshot(state.mode, curPos);
  const canGoNext = (curPos + 1 < curQueue.length) && (curPos < curMaxPos || !!stepSnap);

  const rec = state.mode === "srs"
    ? (stepSnap ? (stepSnap.prevSrsRec ? { ...stepSnap.prevSrsRec } : defaultSrsRecord()) : getSrsRecord(c.id))
    : null;
  let srsTag = "";
  if (state.mode === "srs") {
    if (state.srsEarly) {
      srsTag = `<span class="meta-sep">/</span><span class="meta-srs">Early Review</span>`;
    } else if (rec.state === "new") {
      srsTag = `<span class="meta-sep">/</span><span class="meta-srs">New</span>`;
    } else if (rec.state === "learning") {
      srsTag = `<span class="meta-sep">/</span><span class="meta-srs">Learning</span>`;
    } else {
      srsTag = `<span class="meta-sep">/</span><span class="meta-srs">Review (${formatInterval(rec.intervalMin)})</span>`;
    }
  }
  const reviewedTag = stepSnap ? `<span class="meta-sep">/</span><span class="meta-reviewed">Reviewed</span>` : "";

  const multiCls = c.qtype === "Select ALL That Apply" ? " multi" : "";
  let bodyHtml = `
    <div class="card-shell ${state.revealed ? "revealed" : ""}">
      <div class="card-meta">
        <div class="meta-left">
          <span class="meta-topic">${escHtml(c.topic)}</span>
          <span class="meta-sep">/</span>
          <span class="meta-qtype${multiCls}">${escHtml(c.qtype)}</span>
          ${srsTag}
          ${reviewedTag}
        </div>
        ${c.source ? `<span class="source-tag">${escHtml(c.source)}</span>` : ""}
      </div>
      <div class="question-box">${c.q}</div>
  `;

  if (c.type === "mcq") {
    const isSingle = c.qtype === "Single Choice";
    const listRole = isSingle ? "radiogroup" : "group";
    const optRole = isSingle ? "radio" : "checkbox";
    bodyHtml += `<div class="options-list" role="${listRole}" aria-label="Answer options">`;
    for (const [letter, text] of Object.entries(c.opts)) {
      const isCorrect = c.corr.includes(letter);
      const isPicked = !!state.picked[letter];
      let cls = "opt-row";
      let badge = letter;
      let gutter = "";
      if (state.revealed) {
        if (isCorrect) { cls += " is-correct"; badge = "\u2713"; gutter = "\u2713"; }
        else if (isPicked) { cls += " is-wrong-pick"; badge = "\u00d7"; gutter = "\u00d7"; }
        else { cls += " is-dimmed"; }
      } else if (isPicked) {
        cls += " picked";
      }
      bodyHtml += `<div class="${cls}" data-opt="${letter}" role="${optRole}" tabindex="0" aria-checked="${isPicked ? "true" : "false"}" aria-disabled="${state.revealed ? "true" : "false"}"><span class="exam-gutter" aria-hidden="true">${gutter}</span><span class="opt-badge">${badge}</span><span class="opt-letter-exam" aria-hidden="true">(${letter.toLowerCase()})</span><div class="opt-text">${text}</div></div>`;
    }
    bodyHtml += `</div>`;
  } else if (!state.revealed && c.hint) {
    bodyHtml += `<details class="hint-box"><summary>Hint</summary><div class="hint-body">${c.hint}</div></details>`;
  }

  if (state.revealed) {
    bodyHtml += `<div class="answer-area">`;
    if (c.type === "free") {
      bodyHtml += `
        <div class="final-answer-box">
          <div class="section-head"><span class="section-label">Answer</span></div>
          <div class="final-answer-content">${c.ans}</div>
        </div>
      `;
      if (c.exp) {
        bodyHtml += `
          <div class="explanation-box">
            <div class="section-head"><span class="section-label">Solution</span></div>
            ${c.exp}
          </div>
        `;
      }
    } else {
      const keyLabel = state.examStyle
        ? c.corr.map(l => "(" + l.toLowerCase() + ")").join(", ")
        : c.corr.join(", ");
      bodyHtml += `
        <div class="explanation-box">
          <div class="section-head">
            <span class="section-label">Explanation</span>
            <span class="key-inline">Answer: ${escHtml(keyLabel)}</span>
          </div>
          ${c.exp}
        </div>
      `;
    }
    if (c.note) {
      bodyHtml += `<div class="note-box"><span class="note-title">Note</span>${c.note}</div>`;
    }
    bodyHtml += `</div>`;
  }

  bodyHtml += `<div class="action-bar">`;
  bodyHtml += `
    <div class="btn-group">
      <button class="btn btn-ghost" id="btn-prev" type="button" ${curPos === 0 ? "disabled" : ""}>${ICONS.chevLeft}<span>Previous</span></button>
      ${canGoNext ? `<button class="btn btn-ghost" id="btn-next" type="button"><span>Next</span>${ICONS.chevRight}</button>` : ""}
      <button class="btn btn-ghost btn-quiet" id="btn-hide" type="button" title="Remove from queue (restore anytime in Hidden)">${ICONS.eyeOff}<span>Never show again</span></button>
    </div>
  `;

  const wrongMcq = isWrongMcqReveal(c);
  const againCls = wrongMcq ? " is-default" : "";
  const goodCls = wrongMcq ? " is-secondary" : "";

  if (!state.revealed) {
    bodyHtml += `<div class="btn-group"><button class="btn btn-primary" id="btn-reveal" type="button">Show Answer</button></div>`;
  } else if (state.mode === "srs") {
    const ivlAgain = formatInterval(computeSrsTransition(rec, "again", nowMs).intervalMin);
    const ivlHard = formatInterval(computeSrsTransition(rec, "hard", nowMs).intervalMin);
    const ivlGood = formatInterval(computeSrsTransition(rec, "good", nowMs).intervalMin);
    const ivlEasy = formatInterval(computeSrsTransition(rec, "easy", nowMs).intervalMin);
    bodyHtml += `
      <div class="btn-group srs-grades">
        <button class="btn btn-grade btn-srs-grade btn-again${againCls}" id="btn-srs-again" type="button" aria-label="Again, next in ${ivlAgain}"><span class="grade-main"><kbd class="grade-key" aria-hidden="true">1</kbd><span>Again</span></span><span class="grade-ivl" aria-hidden="true">${ivlAgain}</span></button>
        <button class="btn btn-grade btn-srs-grade btn-hard" id="btn-srs-hard" type="button" aria-label="Hard, next in ${ivlHard}"><span class="grade-main"><kbd class="grade-key" aria-hidden="true">2</kbd><span>Hard</span></span><span class="grade-ivl" aria-hidden="true">${ivlHard}</span></button>
        <button class="btn btn-grade btn-srs-grade btn-good${goodCls}" id="btn-srs-good" type="button" aria-label="Good, next in ${ivlGood}"><span class="grade-main"><kbd class="grade-key" aria-hidden="true">3</kbd><span>Good</span></span><span class="grade-ivl" aria-hidden="true">${ivlGood}</span></button>
        <button class="btn btn-grade btn-srs-grade btn-easy" id="btn-srs-easy" type="button" aria-label="Easy, next in ${ivlEasy}"><span class="grade-main"><kbd class="grade-key" aria-hidden="true">4</kbd><span>Easy</span></span><span class="grade-ivl" aria-hidden="true">${ivlEasy}</span></button>
      </div>
    `;
  } else {
    bodyHtml += `
      <div class="btn-group">
        <button class="btn btn-grade btn-again${againCls}" id="btn-again" type="button" title="Requeue later in this session"><kbd class="grade-key" aria-hidden="true">1</kbd><span>Again</span></button>
        <button class="btn btn-grade btn-good${goodCls}" id="btn-good" type="button"><kbd class="grade-key" aria-hidden="true">2</kbd><span>Good / Next</span></button>
      </div>
    `;
  }

  bodyHtml += `</div></div>`;
  elStage.innerHTML = bodyHtml;

  // Append inline "Answer: ____" blank on MCQ cards in Exam Style
  if (state.examStyle && c.type === "mcq") {
    const qBox = elStage.querySelector(".question-box");
    if (qBox) {
      const blankHtml = `Answer: ${formatExamAnswerBlank(c)}`;
      const lastEl = qBox.lastElementChild;
      if (lastEl && lastEl.tagName === "P") {
        const span = document.createElement("span");
        span.className = "exam-answer-blank";
        span.innerHTML = blankHtml;
        lastEl.appendChild(span);
      } else {
        const p = document.createElement("p");
        p.className = "exam-answer-row";
        p.innerHTML = blankHtml;
        qBox.appendChild(p);
      }
    }
  }

  // Wrap tables so wide layouts scroll cleanly on mobile
  elStage.querySelectorAll("table").forEach(tbl => {
    if (tbl.parentElement && tbl.parentElement.classList && tbl.parentElement.classList.contains("table-wrap")) return;
    if (tbl.parentNode && tbl.parentNode.insertBefore) {
      const wrap = document.createElement("div");
      wrap.className = "table-wrap";
      tbl.parentNode.insertBefore(wrap, tbl);
      wrap.appendChild(tbl);
    }
  });

  if (!state.revealed && c.type === "mcq") {
    const isSingle = c.qtype === "Single Choice";
    elStage.querySelectorAll(".opt-row").forEach(row => {
      row.onclick = () => toggleOption(row.dataset.opt, isSingle, false);
      row.onkeydown = e => {
        if (e.key === " " || e.key === "Enter") {
          e.preventDefault();
          e.stopPropagation();
          toggleOption(row.dataset.opt, isSingle, true);
        }
      };
    });
  }

  document.getElementById("btn-prev").onclick = goPrev;
  const btnNext = document.getElementById("btn-next");
  if (btnNext) btnNext.onclick = goNextBrowse;
  document.getElementById("btn-hide").onclick = hideCurrentCard;
  const btnReveal = document.getElementById("btn-reveal");
  if (btnReveal) btnReveal.onclick = reveal;

  if (state.revealed && state.mode === "srs") {
    document.getElementById("btn-srs-again").onclick = () => gradeSrs("again");
    document.getElementById("btn-srs-hard").onclick = () => gradeSrs("hard");
    document.getElementById("btn-srs-good").onclick = () => gradeSrs("good");
    document.getElementById("btn-srs-easy").onclick = () => gradeSrs("easy");
  } else if (state.revealed && state.mode === "cram") {
    document.getElementById("btn-again").onclick = cramAgain;
    document.getElementById("btn-good").onclick = cramGood;
  }
}

function render() {
  const now = Date.now();
  applyTheme();
  applyExamStyle();
  elModeSrs.classList.toggle("active", state.mode === "srs");
  elModeSrs.setAttribute("aria-pressed", String(state.mode === "srs"));
  elModeCram.classList.toggle("active", state.mode === "cram");
  elModeCram.setAttribute("aria-pressed", String(state.mode === "cram"));

  elDeck.value = state.deck;
  elType.value = state.type;
  elOrigin.value = state.origin;
  elDeck.classList.toggle("is-set", state.deck !== "all");
  elType.classList.toggle("is-set", state.type !== "all");
  elOrigin.classList.toggle("is-set", state.origin !== "all");
  elShuffle.classList.toggle("active", state.shuffle);
  elShuffle.setAttribute("aria-pressed", String(state.shuffle));
  elShuffle.setAttribute("data-tip", state.shuffle ? "Shuffle: On" : "Shuffle: Off");
  const hiddenN = state.hidden.length;
  const hiddenLabel = `Hidden cards (${hiddenN})`;
  elHiddenCount.textContent = hiddenN > 0 ? String(hiddenN) : "";
  elHiddenBtn.setAttribute("aria-label", hiddenLabel);
  elHiddenBtn.setAttribute("data-tip", hiddenLabel);
  elHiddenBtn.setAttribute("aria-pressed", String(state.view === "hidden"));
  elHiddenBtn.classList.toggle("active", state.view === "hidden");
  elHiddenBtn.classList.toggle("is-empty", hiddenN === 0 && state.view !== "hidden");

  renderStorageNotice();
  renderStatusBar();
  renderConfirmBar();
  renderExamPill(now);
  renderGoalBtn(now);

  if (state.view === "hidden") {
    renderHiddenPanel();
    return;
  }

  if (state.view === "settings") {
    renderSettingsPanel(now);
    return;
  }

  if (state.lastHidden && hasOwn(byId, state.lastHidden.id)) {
    const sn = stripHtml(byId[state.lastHidden.id].q);
    elUndoText.textContent = "Hidden: " + (sn.length > 72 ? sn.slice(0, 69) + "..." : sn);
    elUndoBar.classList.add("visible");
  } else {
    elUndoBar.classList.remove("visible");
  }

  const activeCards = CARDS.filter(matchesFilter);

  if (activeCards.length === 0) {
    elKbdHint.style.display = "none";
    elStats.innerHTML = `<span>0 cards</span>`;
    elProgress.style.width = "0%";
    const hiddenHint = state.hidden.length
      ? `You have ${state.hidden.length} hidden card(s) that can be restored from Hidden (${state.hidden.length}).`
      : "Try broadening the chapter, type, or source selection above.";
    elStage.innerHTML = `
      <div class="done-box">
        <h2>No active cards in this filter</h2>
        <p>${escHtml(hiddenHint)}</p>
        ${state.hidden.length ? `<div class="done-actions"><button class="btn" id="btn-open-hidden" type="button">Manage Hidden Cards</button></div>` : ""}
      </div>`;
    const btnOpen = document.getElementById("btn-open-hidden");
    if (btnOpen) btnOpen.onclick = () => { state.view = "hidden"; render(); };
    return;
  }

  if (state.mode === "srs") {
    const buckets = buildSrsBuckets(activeCards, state.srs, now, false);
    renderSrsStats(buckets);

    if (state.srsPos >= state.srsQueue.length) {
      if (buckets.queue.length > 0 && !state.srsEarly) {
        const surfaced = state.shuffle ? buildSrsBuckets(activeCards, state.srs, now, true) : buckets;
        state.srsQueue = surfaced.queue;
        state.srsPos = 0;
        state.srsMaxPos = 0;
        state.sessionHistory.srs = [];
        state.revealed = false;
        state.picked = {};
        state.lastHidden = null;
      } else {
        elKbdHint.style.display = "none";
        elProgress.style.width = "100%";
        const future = buckets.futureCards;
        const soonestDue = future.length > 0 ? future[0].due : now;
        const due24h = future.filter(x => x.due <= now + 86400000).length;
        const cappedNew = buckets.counts.cappedNew || 0;
        const daily = ensureTodayDaily(now);
        const nextLabel = future.length > 0
          ? `Next card due in ${formatTimeUntil(soonestDue - now)}`
          : (cappedNew > 0 ? `${cappedNew} unseen cards waiting for tomorrow` : "All scheduled cards reviewed");
        const soonInfo = cappedNew > 0
          ? `${daily.newStudied} new learned today`
          : (due24h > 0 ? `${due24h} due within 24h` : `${future.length} scheduled later`);
        const earlyCount = Math.min(EARLY_STUDY_BATCH, future.length);
        const extraBatch = Math.min(20, cappedNew);
        const heading = cappedNew > 0 ? "Caught up for today" : "Caught up";
        const bodyMsg = cappedNew > 0
          ? `You reached today's new\u2010card limit (${daily.newStudied} new learned) and finished all due reviews in this filter.`
          : `All ${activeCards.length} active cards in this filter have been reviewed and none are due right now.`;
        elStage.innerHTML = `
          <div class="done-box">
            <h2>${heading}</h2>
            <p>${escHtml(bodyMsg)}</p>
            <div class="caught-up-meta">${escHtml(nextLabel)}  |  ${escHtml(soonInfo)}</div>
            <div class="done-actions">
              ${cappedNew > 0 ? `<button class="btn btn-primary" id="btn-extra-new" type="button">Study +${extraBatch} New Today</button>` : ""}
              ${earlyCount > 0 ? `<button class="btn${cappedNew > 0 ? "" : " btn-primary"}" id="btn-study-early" type="button">Study Next Due Early (${earlyCount})</button>` : ""}
              <button class="btn" id="btn-switch-cram" type="button">Switch to Free Cram</button>
            </div>
          </div>`;
        const btnExtra = document.getElementById("btn-extra-new");
        if (btnExtra) btnExtra.onclick = () => studyExtraNewToday(extraBatch);
        const btnEarly = document.getElementById("btn-study-early");
        if (btnEarly) btnEarly.onclick = () => studyNextDueEarly();
        document.getElementById("btn-switch-cram").onclick = () => switchMode("cram");
        return;
      }
    }

    if (state.srsEarly) {
      const earlyPct = state.srsQueue.length ? Math.min(100, (state.srsPos / state.srsQueue.length) * 100) : 0;
      elProgress.style.width = earlyPct + "%";
    } else {
      const remaining = buckets.counts.newCount + buckets.counts.learnCount + buckets.counts.dueCount;
      const doneRatio = activeCards.length ? Math.max(0, activeCards.length - remaining) / activeCards.length : 0;
      elProgress.style.width = Math.min(100, doneRatio * 100) + "%";
    }

    const curCard = byId[state.srsQueue[state.srsPos]];
    if (!curCard) {
      rebuildSrsQueue(now);
      return;
    }
    renderCardStage(curCard, now);
    return;
  }

  // Free Cram Mode
  const total = state.cramQueue.length;
  const doneSet = new Set(state.cramDone);
  const doneInFilter = activeCards.filter(c => doneSet.has(c.id)).length;
  const pct = total ? Math.min(100, (state.cramPos / total) * 100) : 0;
  elProgress.style.width = pct + "%";

  if (state.cramPos >= total) {
    elKbdHint.style.display = "none";
    renderCramStats(`${total} / ${total}`, doneInFilter);
    elStage.innerHTML = `
      <div class="done-box">
        <h2>Session complete</h2>
        <p>Finished ${state.cramDoneCount} card reviews (${state.cramAgainCount} marked Again${state.hidden.length ? `, ${state.hidden.length} hidden` : ""}).</p>
        <div class="done-actions">
          <button class="btn btn-primary" id="btn-restart" type="button">Study Again</button>
          <button class="btn" id="btn-switch-srs" type="button">Switch to SRS Mode</button>
        </div>
      </div>`;
    document.getElementById("btn-restart").onclick = () => rebuildCramQueue(true);
    document.getElementById("btn-switch-srs").onclick = () => switchMode("srs");
    return;
  }

  const c = byId[state.cramQueue[state.cramPos]];
  if (!c) {
    rebuildCramQueue(false);
    return;
  }
  renderCramStats(`${state.cramPos + 1} / ${total}`, doneInFilter);
  renderCardStage(c, now);
}

// Toolbar handlers (blur pointer clicks so Space does not re-trigger buttons)
function blurOnMouse(e) {
  if (e && e.detail > 0 && e.currentTarget && e.currentTarget.blur) e.currentTarget.blur();
}
elModeSrs.onclick = e => { blurOnMouse(e); switchMode("srs"); };
elModeCram.onclick = e => { blurOnMouse(e); switchMode("cram"); };
if (elThemeBtn) elThemeBtn.onclick = e => { blurOnMouse(e); toggleTheme(); };
elDeck.onchange = () => { state.deck = elDeck.value; state.view = "study"; state.resetOpen = false; rebuildActiveMode(true); };
elType.onchange = () => { state.type = elType.value; state.view = "study"; state.resetOpen = false; rebuildActiveMode(true); };
elOrigin.onchange = () => { state.origin = elOrigin.value; state.view = "study"; state.resetOpen = false; rebuildActiveMode(true); };
elShuffle.onclick = e => { blurOnMouse(e); state.shuffle = !state.shuffle; state.view = "study"; state.resetOpen = false; rebuildActiveMode(true); };
function isFormulasOpen() {
  return !!(elFormulaModal && !elFormulaModal.hidden);
}

function openFormulas() {
  if (!elFormulaModal) return;
  if (isHelpOpen()) closeHelpModal(false);
  closeMenu(false);
  elFormulaModal.hidden = false;
  elFormulasBtn.setAttribute("aria-expanded", "true");
  elFormulasBtn.classList.add("active");
  elFormulasBtn.classList.remove("is-empty");
  if (elFormulasClose) elFormulasClose.focus();
}

function closeFormulas(returnFocus) {
  if (!isFormulasOpen()) return;
  elFormulaModal.hidden = true;
  elFormulasBtn.setAttribute("aria-expanded", "false");
  elFormulasBtn.classList.remove("active");
  elFormulasBtn.classList.add("is-empty");
  if (returnFocus && elFormulasBtn) elFormulasBtn.focus();
}

if (elFormulasBtn) {
  elFormulasBtn.onclick = e => {
    blurOnMouse(e);
    if (isFormulasOpen()) closeFormulas(false);
    else openFormulas();
  };
}
if (elFormulasClose) {
  elFormulasClose.onclick = e => {
    closeFormulas(!e || e.detail === 0);
  };
}
if (elFormulaModal) {
  elFormulaModal.onclick = e => {
    if (e.target === elFormulaModal) closeFormulas(false);
  };
}

elGoalBtn.onclick = e => {
  blurOnMouse(e);
  state.resetOpen = false;
  if (state.view === "settings") {
    closeSettingsView();
  } else {
    state.view = "settings";
    render();
  }
};
elHiddenBtn.onclick = e => {
  blurOnMouse(e);
  state.resetOpen = false;
  if (state.view === "hidden") {
    closeHiddenView();
  } else {
    state.view = "hidden";
    render();
  }
};
const menuItems = Array.from(elMoreMenu.querySelectorAll('[role="menuitem"], [role="menuitemcheckbox"]'));

function isMenuOpen() {
  return !elMoreMenu.hidden;
}

function openMenu(focusIndex) {
  elMoreMenu.hidden = false;
  elMoreBtn.setAttribute("aria-expanded", "true");
  elMoreBtn.classList.add("active");
  const idx = focusIndex < 0 ? menuItems.length - 1 : focusIndex;
  if (menuItems[idx]) menuItems[idx].focus();
}

function closeMenu(returnFocus) {
  if (!isMenuOpen()) return;
  elMoreMenu.hidden = true;
  elMoreBtn.setAttribute("aria-expanded", "false");
  elMoreBtn.classList.remove("active");
  if (returnFocus) elMoreBtn.focus();
}

function isHelpOpen() {
  return !!(elHelpModal && !elHelpModal.hidden);
}

function openHelpModal() {
  if (!elHelpModal) return;
  if (isFormulasOpen()) closeFormulas(false);
  if (isSyncOpen()) closeSyncModal(false);
  closeMenu(false);
  elHelpModal.hidden = false;
  if (elHelpClose) elHelpClose.focus();
}

function closeHelpModal(returnFocus) {
  if (!isHelpOpen()) return;
  elHelpModal.hidden = true;
  if (returnFocus && elMoreBtn) elMoreBtn.focus();
}

if (elHelpBtn) {
  elHelpBtn.onclick = () => { openHelpModal(); };
}
if (elHelpClose) {
  elHelpClose.onclick = e => { closeHelpModal(!e || e.detail === 0); };
}
if (elHelpModal) {
  elHelpModal.onclick = e => {
    if (e.target === elHelpModal) closeHelpModal(false);
  };
}

let syncModalToken = 0;
let syncCopyTimer = null;
let pendingSyncResult = null;
let currentSyncCode = "";
let syncMetaDefault = "";

function isSyncOpen() {
  return !!elSyncModal && !elSyncModal.hidden;
}

function resetSyncCopyIcons() {
  if (elSyncCopyCode) {
    elSyncCopyCode.innerHTML = ICONS.copy;
    elSyncCopyCode.classList.remove("is-done");
  }
  if (elSyncCopyLink) {
    elSyncCopyLink.innerHTML = ICONS.link;
    elSyncCopyLink.classList.remove("is-done");
  }
}

function clearSyncPending() {
  pendingSyncResult = null;
  if (elSyncConfirm) elSyncConfirm.hidden = true;
}

function setSyncError(msg) {
  if (!elSyncErr) return;
  if (msg) {
    elSyncErr.textContent = msg;
    elSyncErr.hidden = false;
  } else {
    elSyncErr.textContent = "";
    elSyncErr.hidden = true;
  }
}

function flashSyncCopied(btn, msg) {
  if (syncCopyTimer) {
    clearTimeout(syncCopyTimer);
    syncCopyTimer = null;
  }
  resetSyncCopyIcons();
  if (btn) {
    btn.innerHTML = ICONS.check;
    btn.classList.add("is-done");
  }
  if (elSyncMeta) {
    elSyncMeta.textContent = msg;
    elSyncMeta.classList.add("is-copied");
  }
  syncCopyTimer = setTimeout(() => {
    resetSyncCopyIcons();
    if (elSyncMeta) {
      elSyncMeta.textContent = syncMetaDefault;
      elSyncMeta.classList.remove("is-copied");
    }
    syncCopyTimer = null;
  }, 2000);
}

function formatProgressCounts(srsCount, cramCount, hiddenCount) {
  if (srsCount === 0 && cramCount === 0 && hiddenCount === 0) return "no saved progress";
  return `${srsCount} SRS, ${cramCount} cram, ${hiddenCount} hidden`;
}

function showSyncConfirmation(res) {
  pendingSyncResult = res;
  setSyncError("");
  const curSrs = Object.values(state.srs).filter(r => r && r.state !== "new").length;
  const curSummary = formatProgressCounts(curSrs, state.cramDone.length, state.hidden.length);
  const incSummary = formatProgressCounts(res.summary.srsCount, res.summary.cramDoneCount, res.summary.hiddenCount);
  const age = formatSyncAge(res.exportedAtMs);
  const extras = [];
  if (age) extras.push(`saved ${age}`);
  if (res.payload.srsConfig && res.payload.srsConfig.examDate) {
    extras.push(`exam ${formatShortDate(res.payload.srsConfig.examDate)}`);
  }
  if (res.summary.ignoredCount > 0) {
    extras.push(`${res.summary.ignoredCount} skipped`);
  }
  const incSuffix = extras.length ? ` (${extras.join(", ")})` : "";
  elSyncConfirmBody.innerHTML =
    `<div><strong>Incoming:</strong> ${escHtml(incSummary)}${escHtml(incSuffix)}</div>` +
    `<div><strong>Current:</strong> ${escHtml(curSummary)}</div>`;
  elSyncConfirm.hidden = false;
  if (elSyncApplyBtn) elSyncApplyBtn.focus();
}

async function previewSyncInput() {
  clearSyncPending();
  setSyncError("");
  const res = await decodeSyncCode(elSyncIn ? elSyncIn.value : "", byId);
  if (!isSyncOpen()) return;
  if (!res.ok) {
    setSyncError(res.error);
    return;
  }
  showSyncConfirmation(res);
}

async function openSyncModal(prefillCode) {
  if (!elSyncModal) return;
  if (isFormulasOpen()) closeFormulas(false);
  if (isHelpOpen()) closeHelpModal(false);
  closeMenu(false);
  const token = ++syncModalToken;
  if (syncCopyTimer) { clearTimeout(syncCopyTimer); syncCopyTimer = null; }
  clearSyncPending();
  setSyncError("");
  resetSyncCopyIcons();
  currentSyncCode = "";
  syncMetaDefault = "";
  elSyncOut.textContent = "Generating...";
  elSyncMeta.textContent = "";
  elSyncMeta.classList.remove("is-copied");
  elSyncCopyCode.disabled = true;
  elSyncCopyLink.disabled = true;
  elSyncCopyLink.hidden = window.location.protocol === "file:";
  elSyncIn.value = prefillCode || "";
  elSyncModal.hidden = false;
  if (!prefillCode && elSyncClose) elSyncClose.focus();

  const enc = await encodeSyncCode(new Date());
  if (token !== syncModalToken || !isSyncOpen()) return;
  currentSyncCode = enc.code;
  elSyncOut.textContent = enc.code;
  const srsCount = Object.keys(enc.payload.srs).length;
  const parts = [];
  if (srsCount > 0) parts.push(`${srsCount} SRS`);
  if (enc.payload.cramDone.length > 0) parts.push(`${enc.payload.cramDone.length} cram`);
  if (enc.payload.hidden.length > 0) parts.push(`${enc.payload.hidden.length} hidden`);
  syncMetaDefault = parts.length ? parts.join(", ") : "No saved progress";
  elSyncMeta.textContent = syncMetaDefault;
  elSyncCopyCode.disabled = false;
  elSyncCopyLink.disabled = false;

  if (prefillCode) {
    await previewSyncInput();
  }
}

function closeSyncModal(returnFocus) {
  if (!isSyncOpen()) return;
  syncModalToken += 1;
  if (syncCopyTimer) { clearTimeout(syncCopyTimer); syncCopyTimer = null; }
  clearSyncPending();
  setSyncError("");
  resetSyncCopyIcons();
  elSyncModal.hidden = true;
  if (returnFocus && elMoreBtn) elMoreBtn.focus();
}

function checkSyncHash() {
  const hash = window.location.hash || "";
  if (!hash.startsWith("#sync=")) return;
  const raw = hash.slice(6).split("&")[0];
  try {
    history.replaceState(null, "", window.location.pathname + window.location.search);
  } catch (e) {}
  let code = raw;
  try { code = decodeURIComponent(raw); } catch (e) {}
  if (code && code.trim()) {
    openSyncModal(code.trim());
  }
}

resetSyncCopyIcons();

async function handleCopySyncCode() {
  if (!currentSyncCode) return;
  const ok = await copyTextToClipboard(currentSyncCode);
  flashSyncCopied(ok ? elSyncCopyCode : null, ok ? "Code copied" : "Copy failed");
}

if (elSyncBtn) {
  elSyncBtn.onclick = () => { openSyncModal(""); };
}
if (elSyncClose) {
  elSyncClose.onclick = e => { closeSyncModal(!e || e.detail === 0); };
}
if (elSyncModal) {
  elSyncModal.onclick = e => {
    if (e.target === elSyncModal) closeSyncModal(false);
  };
}
if (elSyncOut) {
  elSyncOut.onclick = () => { handleCopySyncCode(); };
  elSyncOut.onkeydown = e => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      handleCopySyncCode();
    }
  };
}
if (elSyncCopyCode) {
  elSyncCopyCode.onclick = e => { blurOnMouse(e); handleCopySyncCode(); };
}
if (elSyncCopyLink) {
  elSyncCopyLink.onclick = async e => {
    blurOnMouse(e);
    if (!currentSyncCode) return;
    const baseUrl = window.location.href.split("#")[0];
    const url = `${baseUrl}#sync=${currentSyncCode}`;
    const ok = await copyTextToClipboard(url);
    flashSyncCopied(ok ? elSyncCopyLink : null, ok ? "Link copied" : "Copy failed");
  };
}
if (elSyncIn) {
  elSyncIn.oninput = () => {
    clearSyncPending();
    setSyncError("");
  };
  elSyncIn.onkeydown = e => {
    if (e.key === "Enter") {
      e.preventDefault();
      previewSyncInput();
    }
  };
}
if (elSyncLoadBtn) {
  elSyncLoadBtn.onclick = () => { previewSyncInput(); };
}
if (elSyncCancelBtn) {
  elSyncCancelBtn.onclick = () => {
    clearSyncPending();
    if (elSyncIn) elSyncIn.focus();
  };
}
if (elSyncApplyBtn) {
  elSyncApplyBtn.onclick = () => {
    if (!pendingSyncResult) return;
    const toApply = pendingSyncResult;
    closeSyncModal(false);
    applyNormalizedProgress(toApply, "Loaded sync code");
  };
}
window.addEventListener("hashchange", checkSyncHash);

elMoreBtn.onclick = e => {
  if (isFormulasOpen() || isSyncOpen() || isHelpOpen()) return;

  if (isMenuOpen()) {
    closeMenu(false);
    blurOnMouse(e);
  } else {
    openMenu(0);
  }
};
elMoreBtn.onkeydown = e => {
  if (e.key === "ArrowDown" || e.key === "ArrowUp") {
    e.preventDefault();
    e.stopPropagation();
    openMenu(e.key === "ArrowDown" ? 0 : -1);
  }
};
elMoreMenu.onkeydown = e => {
  const cur = menuItems.indexOf(document.activeElement);
  let next = -2;
  if (e.key === "ArrowDown") next = (cur + 1) % menuItems.length;
  else if (e.key === "ArrowUp") next = (cur - 1 + menuItems.length) % menuItems.length;
  else if (e.key === "Home") next = 0;
  else if (e.key === "End") next = menuItems.length - 1;
  else if (e.key === "Escape") {
    e.preventDefault();
    e.stopPropagation();
    closeMenu(true);
    return;
  } else if (e.key === "Tab") {
    closeMenu(false);
    return;
  }
  if (next !== -2) {
    e.preventDefault();
    e.stopPropagation();
    menuItems[next].focus();
  }
};
document.addEventListener("pointerdown", e => {
  if (isMenuOpen() && !elMoreWrap.contains(e.target)) closeMenu(false);
});

if (elExamStyleBtn) {
  elExamStyleBtn.onclick = e => {
    closeMenu(!e || e.detail === 0);
    toggleExamStyle();
  };
}
elSrsSettingsBtn.onclick = e => {
  closeMenu(false);
  state.resetOpen = false;
  state.view = "settings";
  render();
};
if (elExamPill) {
  elExamPill.onclick = e => {
    blurOnMouse(e);
    state.resetOpen = false;
    state.view = state.view === "settings" ? "study" : "settings";
    if (state.view === "study") closeSettingsView();
    else render();
  };
}
elReset.onclick = e => {
  const viaKeyboard = !e || e.detail === 0;
  closeMenu(false);
  state.resetOpen = !state.resetOpen;
  render();
  if (state.resetOpen && viaKeyboard) {
    const btnCancel = document.getElementById("btn-confirm-cancel");
    if (btnCancel) btnCancel.focus();
  } else if (viaKeyboard) {
    elMoreBtn.focus();
  }
};
elUndoBtn.onclick = e => { blurOnMouse(e); undoLastHide(); };
elStatusDismiss.onclick = e => { blurOnMouse(e); clearStatus(); };
if (elStorageDismiss) elStorageDismiss.onclick = e => { blurOnMouse(e); state.storageNoticeVisible = false; renderStorageNotice(); };
elExportBtn.onclick = e => {
  closeMenu(!e || e.detail === 0);
  exportProgress();
};
elImportBtn.onclick = e => {
  closeMenu(!e || e.detail === 0);
  elFileImport.value = "";
  elFileImport.click();
};
elFileImport.onchange = e => {
  const file = e.target.files && e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    applyImportedProgress(String(reader.result || ""));
    elFileImport.value = "";
  };
  reader.onerror = () => {
    showStatus("Import failed: Could not read file.", true);
    elFileImport.value = "";
  };
  reader.readAsText(file);
};

document.addEventListener("keydown", e => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;

  if (isSyncOpen()) {
    if (e.key === "Escape") { e.preventDefault(); closeSyncModal(true); }
    return;
  }

  const tag = e.target && e.target.tagName ? e.target.tagName : "";
  if (tag === "SELECT" || tag === "INPUT" || tag === "TEXTAREA" || (e.target && e.target.isContentEditable)) return;

  if (isFormulasOpen()) {
    if (e.key === "Escape") { e.preventDefault(); closeFormulas(true); }
    return;
  }

  if (isHelpOpen()) {
    if (e.key === "Escape") { e.preventDefault(); closeHelpModal(true); }
    return;
  }

  if (isMenuOpen()) {
    if (e.key === "Escape") { e.preventDefault(); closeMenu(true); }
    return;
  }
  if (e.target && e.target.closest && e.target.closest("#more-wrap")) return;

  if (e.key === "Escape") {
    if (state.resetOpen) { state.resetOpen = false; render(); return; }
    if (state.view === "hidden") { closeHiddenView(); return; }
    if (state.view === "settings") { closeSettingsView(); return; }
    if (state.statusMsg) { clearStatus(); return; }
    return;
  }

  if (state.view === "hidden" || state.view === "settings" || state.resetOpen) return;

  const { queue, pos } = getCurrentQueueAndPos();
  if (pos >= queue.length) return;
  const c = byId[queue[pos]];
  if (!c) return;
  const k = e.key.toLowerCase();

  if (k === " " || k === "enter") {
    if (
      tag === "BUTTON" || tag === "SUMMARY" || tag === "A" ||
      (e.target && e.target.closest && e.target.closest("button, summary, a, .opt-row"))
    ) return;
    e.preventDefault();
    if (!state.revealed) {
      reveal();
    } else if (isWrongMcqReveal(c)) {
      if (state.mode === "srs") gradeSrs("again");
      else cramAgain();
    } else if (state.mode === "srs") {
      gradeSrs("good");
    } else {
      cramGood();
    }
  } else if (k === "h") {
    e.preventDefault();
    hideCurrentCard();
  } else if (k === "arrowright") {
    e.preventDefault();
    goNextBrowse();
  } else if (k === "arrowleft") {
    e.preventDefault();
    goPrev();
  } else if (state.revealed && state.mode === "srs") {
    if (k === "1") { e.preventDefault(); gradeSrs("again"); }
    else if (k === "2") { e.preventDefault(); gradeSrs("hard"); }
    else if (k === "3") { e.preventDefault(); gradeSrs("good"); }
    else if (k === "4") { e.preventDefault(); gradeSrs("easy"); }
  } else if (state.revealed && state.mode === "cram") {
    if (k === "1") { e.preventDefault(); cramAgain(); }
    else if (k === "2") { e.preventDefault(); cramGood(); }
  } else if (!state.revealed && c.type === "mcq" && ["a", "b", "c", "d", "e"].includes(k)) {
    const L = k.toUpperCase();
    if (c.opts[L]) {
      e.preventDefault();
      toggleOption(L, c.qtype === "Single Choice");
    }
  }
});

// Refresh Caught Up screen every 30s
function caughtUpTick() {
  if (state.view === "study" && state.mode === "srs" && !state.resetOpen && state.srsPos >= state.srsQueue.length) {
    const activeCards = CARDS.filter(matchesFilter);
    if (activeCards.length > 0 && !state.srsEarly) {
      const buckets = buildSrsBuckets(activeCards, state.srs, Date.now(), state.shuffle);
      if (buckets.queue.length > 0) {
        state.srsQueue = buckets.queue;
        state.srsPos = 0;
        state.srsMaxPos = 0;
        state.sessionHistory.srs = [];
        state.revealed = false;
        state.picked = {};
        state.lastHidden = null;
        saveState();
      }
    }
    render();
  }
}
setInterval(caughtUpTick, 30000);

// Initialize
const loaded = loadState();
applyTheme();
applyExamStyle();
if (!storageAvailable) {
  state.storageNoticeVisible = true;
}
updateFilterCounts();
if (!loaded) {
  rebuildActiveMode(true);
} else if (state.mode === "srs") {
  rebuildSrsQueue();
} else if (state.cramQueue.length === 0) {
  rebuildCramQueue(true);
} else {
  render();
}
checkSyncHash();
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Build standalone offline ID1200/ID1206 HTML flashcards.")
    parser.add_argument("--out", type=Path, default=OUT_HTML, help="Output HTML file path.")
    args = parser.parse_args()

    cards = []
    for cf in CARD_FILES:
        for c in json.loads(cf.read_text(encoding="utf-8")):
            subdeck = c["deck"].split("::", 1)[-1]
            opts = c.get("options") or {}
            clean_opts = {k: opts[k] for k in ("A", "B", "C", "D", "E") if str(opts.get(k, "")).strip()}
            corr = [x.strip().upper() for x in str(c.get("correct", "")).split(",") if x.strip()]
            cards.append({
                "id": c["id"],
                "deck": subdeck,
                "topic": subdeck,
                "type": c["card_type"],
                "qtype": c["qtype"],
                "source": (c.get("source", "") or "").replace(" \u00b7 ", ", ").replace("\u00b7", ","),
                "origin": classify_origin(c),
                "q": format_inline_math(tighten_prose_hyphens(c["question"])),
                "opts": {k: format_inline_math(tighten_prose_hyphens(v)) for k, v in clean_opts.items()},
                "corr": corr,
                "ans": format_inline_math(tighten_prose_hyphens(c.get("short_answer", ""))),
                "hint": format_inline_math(tighten_prose_hyphens(c.get("hint", ""))),
                "exp": format_inline_math(tighten_prose_hyphens(c.get("explanation", ""))),
                "note": format_inline_math(tighten_prose_hyphens(c.get("exam_trap", ""))),
            })

    extra_decks = sorted({c["deck"] for c in cards if c["deck"] not in DECK_ORDER})
    decks_out = DECK_ORDER + extra_decks
    deck_rank = {d: i for i, d in enumerate(decks_out)}
    cards.sort(key=lambda x: deck_rank.get(x["deck"], 999))

    data_json = json.dumps(cards, ensure_ascii=False).replace("</", "<\\/")
    decks_json = json.dumps(decks_out, ensure_ascii=False).replace("</", "<\\/")

    html_doc = (
        HTML_TEMPLATE
        .replace("/*__MATH_CSS__*/", MATH_CSS.strip(), 1)
        .replace("/*__DECKS_JSON__*/", decks_json, 1)
        .replace("/*__DATA_JSON__*/", data_json, 1)
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html_doc, encoding="utf-8")
    print(f"Wrote standalone HTML flashcards: {args.out} ({args.out.stat().st_size:,} bytes, {len(cards)} cards)")


if __name__ == "__main__":
    main()
