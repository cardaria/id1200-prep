// ID1200 / ID1206 Operating Systems study guide
// Typst 0.15+, Libertinus Serif + Inter Frozen + IosevkaTerm NFM

#let serif-font = "Libertinus Serif"
#let sans-font = "Inter Frozen"
#let mono-font = "IosevkaTerm NFM"

#let ink = luma(20)
#let ink-soft = luma(68)
#let ink-muted = luma(118)
#let rule-strong = luma(35)
#let rule-mid = luma(175)
#let rule-light = luma(220)
#let paper-whisper = luma(249)

#let guide-doc(body) = {
  set document(
    title: "ID1200 / ID1206 Operating Systems — Study Guide",
    author: "ID1200 Operating Systems",
  )

  set page(
    paper: "a4",
    margin: (top: 2.8cm, bottom: 2.8cm, left: 2.9cm, right: 2.9cm),
    fill: white,
    header: context {
      if counter(page).get().first() > 3 [
        #set text(font: sans-font, size: 7.6pt, fill: ink-muted, tracking: 0.03em)
        #grid(
          columns: (1fr, auto),
          [ID1200 / ID1206 OPERATING SYSTEMS],
          [STUDY GUIDE],
        )
        #v(-0.45em)
        #line(length: 100%, stroke: 0.4pt + rule-light)
      ]
    },
    footer: context {
      if counter(page).get().first() > 1 [
        #set text(font: sans-font, size: 8pt, fill: ink-muted)
        #align(center)[#counter(page).display("1")]
      ]
    },
  )

  set text(
    font: (serif-font, "STIX Two Math"),
    size: 10.6pt,
    lang: "en",
    fill: ink,
  )
  set par(
    justify: false,
    leading: 0.80em,
    spacing: 1.12em,
  )
  set list(
    spacing: 0.86em,
    indent: 0.9em,
    body-indent: 0.55em,
    marker: text(fill: ink-muted)[–],
  )
  set enum(
    spacing: 0.86em,
    indent: 0.9em,
    body-indent: 0.55em,
  )
  // Loose list spacing
  show list: it => {
    if it.tight {
      list(tight: false, spacing: it.spacing, indent: it.indent, body-indent: it.body-indent, marker: it.marker, ..it.children)
    } else {
      it
    }
  }
  show enum: it => {
    if it.tight {
      enum(tight: false, spacing: it.spacing, indent: it.indent, body-indent: it.body-indent, numbering: it.numbering, start: it.start, full: it.full, ..it.children)
    } else {
      it
    }
  }

  show "I/O": box[I/O]
  show math.equation.where(block: true): set block(above: 1.1em, below: 1.1em)

  // Code blocks (disable ligatures for ASCII operators)
  set raw(theme: none)
  show raw.where(block: false): set text(font: mono-font, size: 1.08em, fill: ink, features: (calt: 0))

  show raw.where(block: true): set text(font: mono-font, size: 8.6pt, fill: ink, features: (calt: 0))
  show raw.where(block: true): set par(leading: 0.54em)
  show raw.where(block: true): set block(
    fill: none,
    stroke: (top: 0.55pt + rule-mid, bottom: 0.55pt + rule-mid),
    inset: (x: 6pt, y: 7.5pt),
    width: 100%,
    above: 1.0em,
    below: 1.1em,
    breakable: false,
  )

  // Headings
  show heading: set text(font: sans-font, weight: "semibold", fill: ink)

  show heading.where(level: 1): it => {
    pagebreak(weak: true)
    v(0.6cm)
    block(
      above: 0em,
      below: 1.35em,
      breakable: false,
      width: 100%,
      [
        #text(font: sans-font, size: 17.5pt, weight: "semibold", tracking: -0.015em, fill: ink)[#it.body]
        #v(-0.15em)
        #line(length: 100%, stroke: 0.75pt + rule-strong)
      ],
    )
  }

  show heading.where(level: 2): it => {
    block(
      above: 1.9em,
      below: 0.72em,
      breakable: false,
      sticky: true,
      text(font: sans-font, size: 11.8pt, weight: "semibold", tracking: -0.01em, fill: ink)[#it.body],
    )
  }

  show heading.where(level: 3): it => {
    block(
      above: 1.45em,
      below: 0.52em,
      breakable: false,
      sticky: true,
      text(font: sans-font, size: 10.2pt, weight: "semibold", fill: ink-soft)[#it.body],
    )
  }

  // Booktabs tables
  set table(
    inset: (x: 7.5pt, y: 5.5pt),
    stroke: (x, y) => (
      top: if y == 1 { 0.6pt + rule-mid } else { none },
      bottom: none,
    ),
    fill: none,
  )
  show table: it => block(
    above: 1.05em,
    below: 1.15em,
    breakable: false,
    width: 100%,
    stroke: (top: 1.0pt + rule-strong, bottom: 1.0pt + rule-strong),
    [
      #set text(size: 9.3pt)
      #set par(leading: 0.72em)
      #it
    ],
  )
  show table.cell.where(y: 0): set text(font: sans-font, size: 8.6pt, weight: "semibold", fill: ink)

  // Clean outline styling
  show outline.entry.where(level: 1): it => {
    v(0.55em, weak: true)
    text(font: sans-font, weight: "semibold", size: 9.8pt, fill: ink)[#it]
  }
  show outline.entry.where(level: 2): it => {
    text(font: serif-font, size: 9.6pt, fill: ink-soft)[#it]
  }

  body
}

// Layout helpers

// Chapter intro
#let chapter-intro(body) = block(
  above: -0.35em,
  below: 1.65em,
  width: 96%,
  text(size: 10.4pt, style: "italic", fill: ink-soft)[#set par(leading: 0.74em); #body],
)

// Formula block
#let formula(title, body) = block(
  width: 100%,
  stroke: (top: 0.5pt + rule-mid, bottom: 0.5pt + rule-mid),
  inset: (x: 4pt, y: 9pt),
  above: 1.15em,
  below: 1.25em,
  breakable: false,
)[
  #block(sticky: true, below: 0.50em)[
    #text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.07em, fill: ink-muted)[#upper(title)]
  ]
  #body
]

// Worked example
#let example(title, breakable: false, body) = block(
  width: 100%,
  stroke: (left: 1.0pt + rule-mid),
  inset: (left: 13pt, right: 4pt, top: 3pt, bottom: 4pt),
  above: 1.25em,
  below: 1.35em,
  breakable: breakable,
)[
  #block(sticky: true, below: 0.45em)[
    #text(font: sans-font, size: 8.6pt, weight: "semibold", fill: ink)[Example — #title]
  ]
  #set text(size: 9.9pt, fill: ink-soft)
  #set par(leading: 0.80em, spacing: 0.92em)
  #set list(spacing: 0.80em)
  #set enum(spacing: 0.80em)
  #body
]

// Note block
#let note(title: "Important Distinction", body) = block(
  width: 100%,
  fill: paper-whisper,
  stroke: (top: 0.45pt + rule-light, bottom: 0.45pt + rule-light),
  inset: (x: 11pt, y: 9pt),
  above: 1.15em,
  below: 1.25em,
  breakable: false,
)[
  #block(sticky: true, below: 0.45em)[
    #text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.07em, fill: ink-soft)[#upper(title)]
  ]
  #set text(size: 9.8pt, fill: ink-soft)
  #set par(leading: 0.76em, spacing: 0.88em)
  #set list(spacing: 0.76em)
  #set enum(spacing: 0.76em)
  #body
]

#show: guide-doc

// COVER PAGE
#v(0.8cm)
#align(left)[
  #text(font: sans-font, size: 8.4pt, weight: "semibold", tracking: 0.12em, fill: ink-muted)[
    AUTUMN 2026 (HT26)
  ]
  #v(0.35cm)
  #line(length: 100%, stroke: 0.9pt + rule-strong)
  #v(0.6cm)
  #text(font: sans-font, size: 28pt, weight: "semibold", tracking: -0.02em, fill: ink)[
    Operating Systems
  ]
  #v(0.18cm)
  #text(font: serif-font, size: 15pt, style: "italic", fill: ink-soft)[
    Study Guide for ID1200 / ID1206
  ]
  #v(0.6cm)
  #line(length: 100%, stroke: 0.5pt + rule-mid)
]

#v(0.9cm)

Concise lecture-aligned reference and worked examples for Operating Systems (Chapters 1–9). Pairs directly with subdecks `01`–`09` of the companion flashcards (`id1200-anki-deck.apkg` and browser app `index.html` at `cardaria.github.io/id1200-prep` — *366 cards*: 206 multiple-choice, 160 free-text).

#v(0.85cm)

#text(font: sans-font, size: 8.2pt, weight: "semibold", tracking: 0.08em, fill: ink-muted)[EXAM FORMAT & GRADING (BASED ON 2026 EXAMS)]
#v(0.25em)

Closed book, no calculators. Format and thresholds below follow the 2026-01 and 2026-04 exams and may change for future sittings — always check the official exam cover sheet. Four sections: *Sec 1* (10 single-choice, 1 pt), *Sec 2* (10 select-all, 1 pt), *Sec 3* (10 short/calc/code, 1 pt), and *Sec 4* (4–5 reasoning/algorithm, 2 pts).

#table(
  columns: (2.15fr, 0.9fr, 0.9fr, 0.9fr, 0.9fr, 0.9fr, 0.9fr, 0.95fr),
  align: (left, center, center, center, center, center, center, center),
  table.header([Grade], [A], [B], [C], [D], [E], [Fx], [F]),
  [Sections 1–3 (30 pts)], [$>= 27$], [$>= 24$], [$>= 21$], [$>= 18$], [$>= 18$], [$>= 16$], [Others],
  [Section 4 (8–10 pts)], [$>= 8$], [$>= 6$], [$>= 4$], [$>= 2$], [0 req.], [$>= 2$], [Others],
)

#v(0.7cm)
#block(
  width: 100%,
  stroke: (top: 0.45pt + rule-light),
  inset: (top: 8pt),
)[
  #text(font: sans-font, size: 7.4pt, weight: "semibold", tracking: 0.08em, fill: ink-muted)[DISCLAIMER]
  #v(0.2em)
  #set text(size: 8.5pt, fill: ink-muted)
  #set par(leading: 0.62em)
  Unofficial student-compiled study aid created using local OCR (Chandra OCR 2) and multi-model AI drafting and verification. Mistakes or omissions may still exist; always verify against the official lecture slides (see *Sources, Flashcards & Exam Overview*, pp. 4–7).
]

// TABLE OF CONTENTS
#outline(title: [Contents], depth: 2, indent: 1.4em)

// SOURCES, FLASHCARDS & EXAM OVERVIEW
= Sources, Flashcards & Exam Overview

== Sources & Verification

#table(
  columns: (1.35fr, 3.65fr),
  table.header([Source], [Material Covered]),
  [Lecture Slides\ (15 PDFs + 7 C demos)], [Full HT25/HT26 deck across Modules 1–4: Logistics; OS Intro, Processes & IPC, Threads, CPU Scheduling; Main Memory, Virtual Memory, Paging; Synchronization, Deadlocks, Deadlock Handling; I/O Subsystem, Mass Storage, File Systems & Implementation, plus all C course demos.],
  [Past Finals (6 PDFs)], [Ordinary exams (`2023-01-14`, `2024-01-10`, `2025-01-09`, `2026-01-10`) and re-exams (`2025-04-25`, `2026-04-10`).],
  [Mock & Midterm], [Official Mock Exam (questions and worked key), Sample Exam Sets A & B, Course Midterm (#box[Modules 1–2]), and Midterm Practice Sheet.],
  [Canvas Quizzes (10)], [Graded exports of Quizzes 1–9 plus the Canvas Practice Quiz. *(Canvas samples randomly from a larger bank, so individual students see partially different questions.)*],
  [Textbook], [Silberschatz, Galvin & Gagne, *Operating System Concepts* (secondary reference only; all conventions follow the lecture slides).],
)

#v(0.6em)
#text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[OCR & MULTI-PASS VERIFICATION]
#v(-0.4em)

#table(
  columns: (1.35fr, 3.65fr),
  table.header([Stage], [Process]),
  [Extraction & OCR], [Native text extraction (`pdftotext`) for digital PDFs; *Chandra OCR 2* (`datalab-to/chandra-ocr-2`) run locally on scanned past exams and 78 diagram/code-heavy slides.],
  [Visual Inspection], [Direct page-image checks of rendered PDFs for RAG arrows, page-table lookups, disk axes, SSD block grids, and C code snippets.],
  [Multi-Model Audit], [Drafted and checked across multiple independent verification passes (*Gemini Neon*, *Helium*, and *Hydrogen*) for arithmetic, C execution traces, lecture-slide scope, and cross-file parity.],
)

#pagebreak()

== Companion Flashcards

*366 unique cards* shared identically by `id1200-anki-deck.apkg` (Anki) and `index.html` (`cardaria.github.io/id1200-prep`, live & offline browser): *206 multiple-choice* (128 Single Choice, 78 Select ALL) and *160 free-text* (54 Formula & Concept, 44 Calculation, 28 Reasoning, 20 Code Output, 14 Short Answer).

#[
#set table(inset: (x: 5.5pt, y: 4.0pt))
#grid(
  columns: (1.28fr, 1fr),
  gutter: 16pt,
  [
    #text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[CARDS BY SUBDECK (CHAPTERS 1–9)]
    #v(-0.5em)
    #table(
      columns: (2.35fr, 0.65fr, 0.65fr, 0.7fr),
      align: (left, right, right, right),
      table.header([Subdeck], [MCQ], [Free], [Total]),
      [`01` OS Intro, Processes & IPC], [32], [16], [48],
      [`02` Threads & Concurrency], [15], [8], [23],
      [`03` CPU Scheduling], [23], [14], [37],
      [`04` Main Memory & NUMA], [22], [6], [28],
      [`05` Virtual Memory & Paging], [25], [35], [60],
      [`06` Synchronization], [21], [21], [42],
      [`07` Deadlocks], [14], [17], [31],
      [`08` I/O & Mass Storage], [23], [18], [41],
      [`09` File Systems], [31], [25], [56],
      [*Total*], [*206*], [*160*], [*366*],
    )
  ],
  [
    #text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[CARDS BY ORIGIN]
    #v(-0.5em)
    #table(
      columns: (2.35fr, 0.65fr),
      align: (left, right),
      table.header([Origin], [Cards]),
      [Past Exams, Samples & Mock], [120],
      [Canvas Quizzes (1–9 + Practice)], [76],
      [Course Midterm & Practice Sheet], [19],
      [_Subtotal (Existing Sources)_], [_215_],
      [New Lecture Practice Questions], [87],
      [New Concept & Formula Cards], [64],
      [_Subtotal (Newly Authored)_], [_151_],
      [*Total*], [*366*],
    )
  ],
)
]

#v(0.9em)
#text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[QUICK START]
#v(0.35em)

#block(
  width: 100%,
  stroke: (top: 0.75pt + rule-strong, bottom: 0.75pt + rule-strong),
  inset: (top: 10pt, bottom: 10pt),
  breakable: false,
)[
  #grid(
    columns: (1fr, 1fr),
    grid.vline(x: 1, stroke: 0.5pt + rule-light),
    pad(right: 13pt)[
      #text(font: sans-font, size: 8.8pt, weight: "semibold", fill: ink)[Browser]
      #h(4pt)
      #text(font: mono-font, size: 7.4pt, fill: ink-muted)[cardaria.github.io/id1200-prep]
      #v(0.35em)
      #set text(size: 8.9pt, fill: ink-soft)
      #set par(leading: 0.66em)
      #set list(spacing: 0.48em, indent: 0.25em, body-indent: 0.5em)
      - Open online or download `index.html` for 100% offline desktop/mobile use.
      - Switch between *SRS Mode* (configurable SM-2, optional exam date & daily goal) and *Free Cram*, plus *Light / Dark* theme.
      - Filter by chapter, MCQ / Free-Text, or source; press `H` to hide mastered cards.
      - Use *Sync code* or *Export / Import* (JSON) to back up or transfer progress across devices.
    ],
    pad(left: 13pt)[
      #text(font: sans-font, size: 8.8pt, weight: "semibold", fill: ink)[Anki]
      #h(4pt)
      #text(font: mono-font, size: 7.4pt, fill: ink-muted)[id1200-anki-deck.apkg]
      #v(0.35em)
      #set text(size: 8.9pt, fill: ink-soft)
      #set par(leading: 0.66em)
      #set list(spacing: 0.48em, indent: 0.25em, body-indent: 0.5em)
      - Double-click to import; auto-adapts to Anki's Light and Dark mode.
      - *Remove 20/day cap:* Gear → *Options* → *New & Reviews* = `9999` → *Save to All Subdecks*.
      - *Filter MCQs or Free-Text:* Press `F`, clear `is:due`, Limit `9999`, paste:
      #pad(left: 1.05em, top: 0.22em)[
        #set smartquote(enabled: false)
        #set par(leading: 0.54em)
        #text(font: mono-font, size: 6.7pt, fill: ink, features: (calt: 0))[deck:"ID1200 Operating Systems" card:"MCQ Card"\ deck:"ID1200 Operating Systems" card:"Free-Text Card"]
      ]
    ],
  )
]

#pagebreak()

== Exam Statistics & Module Breakdown

#[
#set table(inset: (x: 5.5pt, y: 3.6pt))

#text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[2026 EXAM FORMAT: QUESTIONS BY SECTION AND MODULE (2026-01 / 2026-04)]
#v(-0.45em)
#stack(
  spacing: 5pt,
  table(
    columns: (2.6fr, 0.68fr, 0.68fr, 0.68fr, 0.68fr, 1.28fr, 0.9fr),
    align: (left, center, center, center, center, center, center),
    table.header([Section (Points)], [Mod 1], [Mod 2], [Mod 3], [Mod 4], [M1–2 / M3–4], [Total]),
    [Sec 1 — Single Choice (1 pt)], [4 / 4], [1 / 1], [1 / 1], [4 / 4], [5 / 5], [10 / 10],
    [Sec 2 — Select ALL (1 pt)], [2 / 3], [3 / 2], [1 / 1], [4 / 4], [5 / 5], [10 / 10],
    [_Subtotal: Sec 1 + 2 (MCQs)_], [_6 / 7_], [_4 / 3_], [_2 / 2_], [_8 / 8_], [_10 / 10_], [_20 / 20_],
    [Sec 3 — Short / Calc / Code (1 pt)], [5 / 5], [3 / 3], [0 / 0#super[\*]], [2 / 2], [8 / 2], [10 / 10],
    [Sec 4 — Reasoning / Alg. (2 pts)], [0 / 0], [1 / 1], [3 / 3], [0 / 1], [1 / 3–4], [4 / 5],
    [*Total Questions*], [*11 / 12*], [*8 / 7*], [*5 / 5*], [*10 / 11*], [*19 / 15–16*], [*34 / 35*],
  ),
  text(size: 7.8pt, style: "italic", fill: ink-muted)[
    #super[\*]Sec 3 Q6 (unsynchronized `pthread` `count++`) spans Mod 1 (Threads) and Mod 3 (Data Races); counted under Mod 1 above.
  ],
)
]

#v(-0.15em)
#fig-exam-breakdown()

#[
#set table(inset: (x: 5.5pt, y: 3.6pt))
#text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[MODULE SHARE ACROSS RECENT EXAMS]
#v(-0.5em)
#table(
  columns: (1.8fr, 0.75fr, 0.75fr, 0.75fr, 0.75fr, 1.15fr, 1.15fr),
  align: (left, center, center, center, center, center, center),
  table.header([Exam], [Mod 1], [Mod 2], [Mod 3], [Mod 4], [Mod 1–2], [Mod 3–4]),
  [Course Midterm (18 Qs)], [9], [9], [0], [0], [18 (100%)], [0 (0%)],
  [2025-01 Final (25 Qs)], [4], [8], [2], [11], [12 (48%)], [13 (52%)],
  [2025-04 Re-exam (25 Qs)], [6], [8], [1], [10], [14 (56%)], [11 (44%)],
  [2026-01 Final (34 Qs)], [11], [8], [5], [10], [19 (56%)], [15 (44%)],
  [2026-04 Re-exam (35 Qs)], [12], [7], [5], [11], [19 (54%)], [16 (46%)],
)
]

#[
#v(0.15em)
#set text(size: 9.3pt)
#set par(leading: 0.70em)
#set list(spacing: 0.52em)
- *MCQs (Sec 1–2):* Split 10/10 across Mod 1–2 and Mod 3–4; Mod 4 alone gives 8 of 20 MCQs (40%).
- *Sec 3 (10 pts):* Repeats a predictable 10-slot template (FS tables, 2-level TLB, `fork()`, heap vs. stack, LRU, `pthread` race, CPU Gantt, dangling pointer, page lookup, HDD SCAN).
- *Sec 4 (8–10 pts, needed for D–A):* Concentrated in Mod 3 (Banker's, Multi-Instance RAG, Priority Inversion = 6 pts), plus Clock (Mod 2) and NAND FTL (Mod 4).
]

#pagebreak()

== No-Calculator Powers of Two & Shortcuts

#table(
  columns: (1fr, 1.2fr, 1fr, 1.2fr, 1fr, 1.2fr),
  align: center,
  table.header([Power], [Value], [Power], [Value], [Power], [Value]),
  [$2^4$], [16 B], [$2^(12)$], [4 KB (4,096)], [$2^(20)$], [1 MB],
  [$2^8$], [256 B], [$2^(13)$], [8 KB (8,192)], [$2^(30)$], [1 GB],
  [$2^9$], [512 B], [$2^(14)$], [16 KB], [$2^(32)$], [4 GB],
  [$2^(10)$], [1 KB (1,024)], [$2^(15)$], [32 KB], [$2^(40)$], [1 TB],
  [$2^(11)$], [2 KB (2,048)], [$2^(16)$], [64 KB], [$2^(42)$], [4 TB],
)

#v(0.4em)
#text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[COMMON PAGING, INODE & TIME-UNIT SHORTCUTS]
#v(-0.4em)

#table(
  columns: (1.35fr, 1.85fr, 2.0fr),
  table.header([Quantity], [Exact Power / Conversion], [Where It Appears]),
  [Latency units], [$1 "s" = 10^3 "ms" = 10^6 "μs" = 10^9 "ns"$], [Demand-paging EAT (#box[$8 "ms" = 8 times 10^6 "ns"$])],
  [4 KB page + 4 B PTE], [$2^(12) slash 2^2 = 2^(10)$ entries ($10$ bits/level)], [32-bit 2-level paging (#box[`10 | 10 | 12`])],
  [4 KB page + 8 B PTE], [$2^(12) slash 2^3 = 2^9$ entries ($9$ bits/level)], [ARMv8 48-bit 4-level (#box[`9 | 9 | 9 | 9 | 12`])],
  [4 KB block + 4 B ptr], [$k = 2^(10) = 1,024$ pointers/block], [Unix inode (#box[$48 "KB" + 4 "MB" + 4 "GB" + 4 "TB"$])],
  [Hex-to-binary width], [1 hex digit $= 4$ bits (3 hex $= 12$ bits)], [Fast 4 KB page-offset split (`0x0040301A`)],
)

#v(0.4em)
#text(font: sans-font, size: 7.8pt, weight: "semibold", tracking: 0.06em, fill: ink-muted)[MENTAL CHECKS WITHOUT A CALCULATOR]
#v(0.25em)

- *Exponent arithmetic:* Convert sizes to powers of two and add or subtract exponents directly:
  $ 1024^3 times 4 "KB" = 2^(30) times 2^(12) "B" = 2^(42) "B" = 4 "TB" $
- *Two-level TLB check (translation only, excluding data access):* Write the full cumulative equation, then cross-check via the algebraically equivalent shortcut:
  $ "EAT" = t_1 + (1 - h_1) t_2 + (1 - h_1)(1 - h_2) t_"mem" $
- *Hexadecimal offset extraction:* For a $4 "KB"$ ($2^(12) "B"$) page, the bottom 3 hex digits are always the unchanged page offset $d$; only the upper digits form the virtual page number $p$.
