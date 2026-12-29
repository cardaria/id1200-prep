// Native Typst vector figures

#let fig-fill-soft = luma(245)
#let fig-fill-mid  = luma(230)
#let fig-fill-dark = luma(42)

#let fig-wrap(caption, body) = block(
  width: 100%,
  above: 1.25em,
  below: 1.35em,
  breakable: false,
)[
  #align(center)[#body]
  #if caption == none {} else [
    #v(0.45em)
    #align(center)[
      #box(width: 92%)[
        #text(font: sans-font, size: 8.1pt, fill: ink-muted)[#caption]
      ]
    ]
  ]
]

// Helper: draw a crisp straight arrow from (x1, y1) to (x2, y2) with triangular tip
#let vec-arrow(x1, y1, x2, y2, stroke: 0.85pt + ink, head: 4.5pt, dashed: false) = {
  let dx = (x2 - x1) / 1pt
  let dy = (y2 - y1) / 1pt
  let len = calc.sqrt(dx * dx + dy * dy)
  if len > 0.001 {
    let ux = dx / len
    let uy = dy / len
    let px = -uy
    let py = ux
    let h = head / 1pt
    let w = h * 0.48
    let bx = x2 - (ux * h) * 1pt
    let by = y2 - (uy * h) * 1pt
    let p1 = (x2, y2)
    let p2 = (bx + (px * w) * 1pt, by + (py * w) * 1pt)
    let p3 = (bx - (px * w) * 1pt, by - (py * w) * 1pt)
    let st = if dashed { (paint: stroke.paint, thickness: stroke.thickness, dash: "dashed") } else { stroke }
    place(top + left, line(start: (x1, y1), end: (bx, by), stroke: st))
    place(top + left, polygon(fill: stroke.paint, stroke: none, p1, p2, p3))
  }
}

// Helper: centered label at (cx, cy) inside a canvas box
#let vec-label(cx, cy, body, width: 120pt) = {
  place(
    top + left,
    dx: cx - width / 2,
    dy: cy - 6pt,
    box(width: width, align(center)[#body]),
  )
}

// Helper: draw a crisp vector right curly brace `}` from y1 to y2 at x, with middle tip at (x + w, (y1+y2)/2)
#let vec-rbrace(x, y1, y2, w: 7pt, stroke: 0.75pt + ink-muted) = {
  let ym = (y1 + y2) / 2
  let r = calc.min(4.2pt, (y2 - y1) / 4.2)
  let mx = w * 0.48
  place(top + left, curve(
    stroke: stroke,
    curve.move((x, y1)),
    curve.cubic((x + mx, y1), (x + mx, y1 + r * 0.35), (x + mx, y1 + r)),
    curve.line((x + mx, ym - r)),
    curve.cubic((x + mx, ym - r * 0.35), (x + mx, ym), (x + w, ym)),
    curve.cubic((x + mx, ym), (x + mx, ym + r * 0.35), (x + mx, ym + r)),
    curve.line((x + mx, y2 - r)),
    curve.cubic((x + mx, y2 - r * 0.35), (x + mx, y2), (x, y2)),
  ))
}

// FIGURE 0: 2026-04 Exam Question Breakdown by Module (Horizontal Stacked Bar)
// Exact data (2026-04 Final, 35 Qs):
//   Mod 1: 7 MCQ + 5 Free = 12
//   Mod 2: 3 MCQ + 4 Free = 7
//   Mod 3: 2 MCQ + 3 Free = 5
//   Mod 4: 8 MCQ + 3 Free = 11
#let fig-exam-breakdown() = fig-wrap(
  [2026-04 exam questions by module (35 total): Sections 1–2 MCQs vs. Sections 3–4 Free-Text.],
  box(width: 410pt, height: 100pt)[
    #let rows = (
      ("Mod 1 — Processes, Threads, Sched.", 7, 5),
      ("Mod 2 — Memory & Virtual Memory", 3, 4),
      ("Mod 3 — Sync & Deadlocks", 2, 3),
      ("Mod 4 — I/O, Storage, File Systems", 8, 3),
    )
    #let x0 = 158pt
    #let bar-max = 196pt
    #let max-val = 12
    #let bar-h = 11pt
    #let row-step = 19pt
    #let y-top = 18pt
    #let y-bot = y-top + 4 * row-step - 5pt

    // Compact legend aligned above the plot area (Tufte-style direct header)
    #place(top + left, dx: x0, dy: 2pt, stack(
      dir: ltr,
      spacing: 14pt,
      box[
        #box(width: 7.5pt, height: 7.5pt, baseline: 1pt, radius: 1pt, fill: luma(36))
        #h(4pt)
        #text(font: sans-font, size: 7.3pt, fill: ink-soft)[MCQs (Sec 1–2, 20)]
      ],
      box[
        #box(width: 7.5pt, height: 7.5pt, baseline: 1pt, radius: 1pt, fill: luma(200))
        #h(4pt)
        #text(font: sans-font, size: 7.3pt, fill: ink-soft)[Free-Text (Sec 3–4, 15)]
      ],
    ))

    // Subtle vertical reference gridlines & numeric ticks (0, 4, 8, 12)
    #for tick in (0, 4, 8, 12) {
      let tx = x0 + bar-max * (tick / max-val)
      let st = if tick == 0 { 0.65pt + rule-mid } else { 0.45pt + luma(236) }
      place(top + left, line(start: (tx, y-top - 2pt), end: (tx, y-bot), stroke: st))
      place(top + left, dx: tx - 10pt, dy: y-bot + 3pt, box(width: 20pt, align(center)[
        #text(font: sans-font, size: 6.8pt, fill: ink-muted)[#tick]
      ]))
    }

    // Horizontal stacked bars (borderless flat monochrome + crisp 1pt white divider)
    #for (idx, (label, mcq, free)) in rows.enumerate() {
      let y = y-top + idx * row-step
      let tot = mcq + free
      let w-mcq = bar-max * (mcq / max-val)
      let w-free = bar-max * (free / max-val)
      let pct = calc.round(tot / 35 * 100)

      // Module label (right-aligned cleanly to baseline)
      place(top + left, dx: 0pt, dy: y + 1.2pt, box(width: x0 - 10pt, align(right)[
        #text(font: sans-font, size: 7.8pt, fill: ink-soft)[#label]
      ]))

      // MCQ segment
      place(top + left, dx: x0, dy: y, rect(width: w-mcq, height: bar-h, fill: luma(36), stroke: none)[
        #align(center + horizon)[#text(font: sans-font, size: 7.0pt, weight: "semibold", fill: white)[#mcq]]
      ])
      // 1pt crisp white separator + Free-Text segment
      place(top + left, dx: x0 + w-mcq + 1pt, dy: y, rect(width: w-free - 1pt, height: bar-h, fill: luma(204), stroke: none)[
        #align(center + horizon)[#text(font: sans-font, size: 7.0pt, weight: "semibold", fill: ink)[#free]]
      ])

      // Clean sans-serif total & share aligned right
      place(top + left, dx: x0 + bar-max + 8pt, dy: y + 1.2pt, box(width: 48pt, align(left)[
        #text(font: sans-font, size: 7.6pt, weight: "semibold", fill: ink)[#tot]
        #text(font: sans-font, size: 7.3pt, fill: ink-muted)[ (#pct%)]
      ]))
    }
  ],
)

// FIGURE 1: Process Virtual Memory Layout (Ch. 1.4)
#let fig-process-memory() = fig-wrap(
  [Virtual address space of a process from low addresses (Text) to high addresses (Stack and `argv`).],
  box(width: 378pt, height: 186pt)[
    // Address axis on left
    #vec-arrow(42pt, 174pt, 42pt, 14pt, stroke: 0.75pt + ink-muted, head: 4pt)
    #place(top + left, dx: 0pt, dy: 8pt, box(width: 36pt, align(right)[#text(font: sans-font, size: 7.2pt, fill: ink-muted)[High\ addr]]))
    #place(top + left, dx: 0pt, dy: 159pt, box(width: 36pt, align(right)[#text(font: sans-font, size: 7.2pt, fill: ink-muted)[Low\ addr]]))

    // Main stack frame box: x=54pt..208pt (width 154pt), y=10pt..176pt
    #let x0 = 54pt
    #let bw = 154pt
    #let bx = x0 + bw + 5pt
    #let ax = bx + 12pt

    // argc, argv (y: 10..28, h: 18)
    #place(top + left, dx: x0, dy: 10pt, rect(width: bw, height: 18pt, fill: fig-fill-soft, stroke: 0.75pt + rule-strong)[
      #align(center + horizon)[#text(font: mono-font, size: 7.8pt, fill: ink)[argc, argv]]
    ])
    // Stack (y: 28..58, h: 30)
    #place(top + left, dx: x0, dy: 28pt, rect(width: bw, height: 30pt, fill: fig-fill-mid, stroke: 0.75pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 8.4pt, weight: "semibold", fill: ink)[Stack]]
    ])
    // Free gap (y: 58..96, h: 38)
    #place(top + left, dx: x0, dy: 58pt, rect(width: bw, height: 38pt, fill: white, stroke: (left: 0.75pt + rule-strong, right: 0.75pt + rule-strong)))
    #vec-arrow(x0 + bw / 2, 60pt, x0 + bw / 2, 74pt, stroke: 0.8pt + ink, head: 4pt)
    #vec-arrow(x0 + bw / 2, 94pt, x0 + bw / 2, 80pt, stroke: 0.8pt + ink, head: 4pt)
    #place(top + left, dx: x0 + 6pt, dy: 72pt, text(font: sans-font, size: 7.0pt, style: "italic", fill: ink-muted)[unmapped / free])

    // Heap (y: 96..123, h: 27)
    #place(top + left, dx: x0, dy: 96pt, rect(width: bw, height: 27pt, fill: fig-fill-mid, stroke: 0.75pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 8.4pt, weight: "semibold", fill: ink)[Heap]]
    ])
    // Uninitialized Data (y: 123..141, h: 18)
    #place(top + left, dx: x0, dy: 123pt, rect(width: bw, height: 18pt, fill: fig-fill-soft, stroke: 0.75pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 7.8pt, fill: ink)[Uninitialized Data]]
    ])
    // Initialized Data (y: 141..159, h: 18)
    #place(top + left, dx: x0, dy: 141pt, rect(width: bw, height: 18pt, fill: fig-fill-soft, stroke: 0.75pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 7.8pt, fill: ink)[Initialized Data]]
    ])
    // Text (y: 159..176, h: 17)
    #place(top + left, dx: x0, dy: 159pt, rect(width: bw, height: 17pt, fill: white, stroke: 0.75pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 8.0pt, weight: "semibold", fill: ink)[Text (Code)]]
    ])

    // Crisp Bezier curly braces `}` mapping every box unambiguously to its vertically centered annotation
    #let rannot(y1, y2, body) = {
      vec-rbrace(bx, y1 + 1.5pt, y2 - 1.5pt)
      place(top + left, dx: ax, dy: y1, box(width: 152pt, height: y2 - y1, align(left + horizon)[
        #set par(leading: 0.48em)
        #text(font: sans-font, size: 7.4pt, fill: ink-soft)[#body]
      ]))
    }

    #rannot(10pt, 28pt)[Command-line arguments & env]
    #rannot(28pt, 58pt)[Locals, params, return addr\ (\~8 MB Linux default; grows down)]
    #rannot(96pt, 123pt)[Dynamic `malloc()` / `free()`\ (grows upward at runtime)]
    #rannot(123pt, 159pt)[Globals (`int x;` / `int y = 15;`)]
    #rannot(159pt, 176pt)[Read-only machine instructions]
  ],
)

// FIGURE 2: Five-State Process Lifecycle (Ch. 1.4)
#let fig-process-states() = fig-wrap(
  [Five-state process lifecycle and kernel transitions.],
  box(width: 400pt, height: 122pt)[
    #let sbox(x, y, w, h, lbl, fill: white) = place(
      top + left, dx: x, dy: y,
      rect(width: w, height: h, radius: 4pt, fill: fill, stroke: 0.9pt + rule-strong)[
        #align(center + horizon)[#text(font: sans-font, size: 8.3pt, weight: "semibold", fill: ink)[#lbl]]
      ]
    )
    // Nodes
    #sbox(6pt,   28pt, 54pt, 24pt, "New",        fill: fig-fill-soft)
    #sbox(106pt, 28pt, 62pt, 24pt, "Ready",      fill: fig-fill-mid)
    #sbox(228pt, 28pt, 68pt, 24pt, "Running",    fill: white)
    #sbox(334pt, 28pt, 62pt, 24pt, "Terminated", fill: fig-fill-soft)
    #sbox(168pt, 90pt, 68pt, 24pt, "Waiting",    fill: fig-fill-soft)

    // New -> Ready
    #vec-arrow(60pt, 40pt, 106pt, 40pt)
    #vec-label(83pt, 31pt, text(font: sans-font, size: 7.1pt, fill: ink-muted)[admitted], width: 52pt)

    // Ready -> Running (lower straight arrow, symmetric around y=40)
    #vec-arrow(168pt, 45pt, 228pt, 45pt)
    #vec-label(198pt, 54pt, text(font: sans-font, size: 7.1pt, fill: ink-muted)[dispatch], width: 56pt)

    // Running -> Ready (upper preempt/interrupt arrow, symmetric around y=40)
    #vec-arrow(228pt, 35pt, 168pt, 35pt)
    #vec-label(198pt, 23pt, text(font: sans-font, size: 7.1pt, fill: ink-muted)[timer interrupt], width: 72pt)

    // Running -> Terminated
    #vec-arrow(296pt, 40pt, 334pt, 40pt)
    #vec-label(315pt, 31pt, text(font: sans-font, size: 7.1pt, fill: ink-muted)[exit], width: 34pt)

    // Running -> Waiting
    #vec-arrow(256pt, 52pt, 222pt, 90pt)
    #vec-label(280pt, 73pt, text(font: sans-font, size: 7.1pt, fill: ink-muted)[I/O or event wait], width: 84pt)

    // Waiting -> Ready
    #vec-arrow(182pt, 90pt, 146pt, 52pt)
    #vec-label(122pt, 73pt, text(font: sans-font, size: 7.1pt, fill: ink-muted)[I/O or event complete], width: 92pt)
  ],
)

// FIGURE 3: Proportional Vector Gantt Chart Helper (Ch. 3.3)
// segments: array of (label, t0, t1, shaded-bool)
#let vec-gantt(segments, total: 26, width: 380pt) = {
  let h = 22pt
  let scale = width / total
  box(width: width + 12pt, height: h + 18pt)[
    #for (lbl, t0, t1, shaded) in segments {
      let x = 6pt + t0 * scale
      let w = (t1 - t0) * scale
      let fl = if shaded { fig-fill-mid } else { white }
      place(top + left, dx: x, dy: 2pt, rect(width: w, height: h, fill: fl, stroke: 0.75pt + rule-strong)[
        #align(center + horizon)[#text(font: sans-font, size: if w < 18pt { 6.8pt } else { 8.0pt }, weight: "semibold", fill: ink)[#lbl]]
      ])
    }
    // Tick marks & numbers at every unique boundary
    #let ticks = (segments.at(0).at(1),) + segments.map(s => s.at(2))
    #for t in ticks {
      let x = 6pt + t * scale
      place(top + left, line(start: (x, h + 2pt), end: (x, h + 5.5pt), stroke: 0.6pt + ink-muted))
      place(top + left, dx: x - 10pt, dy: h + 7pt, box(width: 20pt, align(center)[
        #text(font: mono-font, size: 6.6pt, fill: ink-muted)[#t]
      ]))
    }
  ]
}

// FIGURE 4: Paging Hardware with TLB (Ch. 4.4)
#let fig-tlb-paging() = fig-wrap(
  [Virtual-to-physical address translation with a TLB: fast hit path (top) vs. main-memory page-table walk on miss (bottom).],
  box(width: 404pt, height: 158pt)[
    // CPU box
    #place(top + left, dx: 4pt, dy: 44pt, rect(width: 44pt, height: 28pt, radius: 3pt, fill: fig-fill-soft, stroke: 0.9pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 8.5pt, weight: "semibold")[CPU]]
    ])
    // Logical address [p | d] (x: 72..128, center 100; p center 86, d center 114)
    #vec-arrow(48pt, 58pt, 72pt, 58pt)
    #place(top + left, dx: 72pt, dy: 46pt, rect(width: 28pt, height: 24pt, fill: fig-fill-mid, stroke: 0.8pt + rule-strong)[
      #align(center + horizon)[#text(font: mono-font, size: 8.5pt, weight: "semibold")[p]]
    ])
    #place(top + left, dx: 100pt, dy: 46pt, rect(width: 28pt, height: 24pt, fill: white, stroke: 0.8pt + rule-strong)[
      #align(center + horizon)[#text(font: mono-font, size: 8.5pt)[d]]
    ])
    #place(top + left, dx: 92pt, dy: 30pt, text(font: sans-font, size: 7.0pt, fill: ink-muted)[Logical])

    // p -> TLB (centered on p x=86 and TLB y=24)
    #place(top + left, line(start: (86pt, 46pt), end: (86pt, 24pt), stroke: 0.8pt + ink))
    #vec-arrow(86pt, 24pt, 154pt, 24pt)

    // TLB box (y: 8..40, center y=24)
    #place(top + left, dx: 154pt, dy: 8pt, rect(width: 78pt, height: 32pt, radius: 2pt, fill: fig-fill-soft, stroke: 0.9pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 8.0pt, weight: "semibold")[TLB]\ #text(font: sans-font, size: 6.9pt, fill: ink-muted)[(fast cache)]]
    ])

    // TLB Hit -> Physical [f] (centered on TLB y=24 and f x=292)
    #place(top + left, line(start: (232pt, 24pt), end: (292pt, 24pt), stroke: 0.85pt + ink))
    #vec-arrow(292pt, 24pt, 292pt, 46pt)
    #vec-label(262pt, 14pt, text(font: sans-font, size: 7.1pt, weight: "semibold", fill: ink)[TLB hit (f)], width: 62pt)

    // TLB Miss -> Page Table in RAM (x=193)
    #vec-arrow(193pt, 40pt, 193pt, 88pt, dashed: true)
    #vec-label(163pt, 62pt, text(font: sans-font, size: 7.0pt, fill: ink-muted)[TLB miss], width: 48pt)

    // Page Table box (y: 88..122, center y=105)
    #place(top + left, dx: 150pt, dy: 88pt, rect(width: 86pt, height: 34pt, radius: 2pt, fill: white, stroke: 0.85pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 8.0pt, weight: "semibold")[Page Table]\ #text(font: sans-font, size: 6.9pt, fill: ink-muted)[(in main memory)]]
    ])

    // Page Table -> f (up to Physical [f], centered at x=292)
    #place(top + left, line(start: (236pt, 105pt), end: (292pt, 105pt), stroke: (paint: ink, thickness: 0.8pt, dash: "dashed")))
    #vec-arrow(292pt, 105pt, 292pt, 70pt, dashed: true)
    #vec-label(264pt, 115pt, text(font: sans-font, size: 7.0pt, fill: ink-muted)[walk RAM (f)], width: 64pt)

    // Offset d routed cleanly underneath Page Table (zero crossings) to Physical [d] (x=320)
    #place(top + left, line(start: (114pt, 70pt), end: (114pt, 140pt), stroke: 0.8pt + ink-muted))
    #place(top + left, line(start: (114pt, 140pt), end: (320pt, 140pt), stroke: 0.8pt + ink-muted))
    #vec-arrow(320pt, 140pt, 320pt, 70pt, stroke: 0.8pt + ink-muted)
    #vec-label(217pt, 149pt, text(font: sans-font, size: 6.9pt, fill: ink-muted)[offset unchanged], width: 84pt)

    // Physical address [f | d] (x: 278..334, center 306; f center 292, d center 320)
    #place(top + left, dx: 278pt, dy: 46pt, rect(width: 28pt, height: 24pt, fill: fig-fill-mid, stroke: 0.8pt + rule-strong)[
      #align(center + horizon)[#text(font: mono-font, size: 8.5pt, weight: "semibold")[f]]
    ])
    #place(top + left, dx: 306pt, dy: 46pt, rect(width: 28pt, height: 24pt, fill: white, stroke: 0.8pt + rule-strong)[
      #align(center + horizon)[#text(font: mono-font, size: 8.5pt)[d]]
    ])
    #place(top + left, dx: 298pt, dy: 30pt, text(font: sans-font, size: 7.0pt, fill: ink-muted)[Physical])

    // Physical address -> Physical Memory
    #vec-arrow(334pt, 58pt, 354pt, 58pt)
    #place(top + left, dx: 354pt, dy: 34pt, rect(width: 46pt, height: 48pt, radius: 2pt, fill: fig-fill-soft, stroke: 0.9pt + rule-strong)[
      #align(center + horizon)[#text(font: sans-font, size: 7.6pt, weight: "semibold")[Physical\ Memory]]
    ])
  ],
)

// FIGURE 5: Thrashing Curve (Ch. 5.3)
#let fig-thrashing() = fig-wrap(
  [CPU utilization rises with the degree of multiprogramming until combined working sets exceed physical frames, triggering thrashing.],
  box(width: 326pt, height: 122pt)[
    // Plot area: x=54..298, y=14..98
    // Thrashing shaded zone (x=196..294, below peak y=23)
    #place(top + left, dx: 196pt, dy: 23pt, rect(width: 98pt, height: 75pt, fill: fig-fill-soft, stroke: none))
    #place(top + left, line(start: (196pt, 23pt), end: (196pt, 98pt), stroke: (paint: rule-mid, thickness: 0.7pt, dash: "dashed")))

    // Axes
    #vec-arrow(54pt, 98pt, 54pt, 10pt, stroke: 0.9pt + rule-strong, head: 4.5pt)
    #vec-arrow(54pt, 98pt, 302pt, 98pt, stroke: 0.9pt + rule-strong, head: 4.5pt)

    // Smooth curve anchored directly at axes origin (54, 98), peaking at (196, 23)
    #place(top + left, curve(
      stroke: 1.4pt + ink,
      curve.move((54pt, 98pt)),
      curve.cubic((84pt, 46pt), (140pt, 22pt), (196pt, 23pt)),
      curve.cubic((210pt, 24pt), (220pt, 72pt), (288pt, 92pt)),
    ))

    // Peak marker right on thrashing threshold (x=196pt, y=23pt)
    #place(top + left, dx: 193.5pt, dy: 20.5pt, circle(radius: 2.5pt, fill: ink))
    #vec-label(144pt, 17pt, text(font: sans-font, size: 7.3pt, fill: ink-soft)[$sum "WSS"_i <= m$], width: 70pt)
    #vec-label(256pt, 33pt, text(font: sans-font, size: 7.8pt, weight: "semibold", fill: ink)[Thrashing], width: 64pt)
    #vec-label(256pt, 46pt, text(font: sans-font, size: 7.3pt, fill: ink-soft)[$sum "WSS"_i > m$], width: 70pt)

    // Axis titles
    #place(top + left, dx: 2pt, dy: 40pt, box(width: 48pt, align(right)[#text(font: sans-font, size: 7.5pt, fill: ink-soft)[CPU\ utilization]]))
    #vec-label(178pt, 110pt, text(font: sans-font, size: 7.6pt, fill: ink-soft)[Degree of multiprogramming], width: 150pt)
  ],
)

// FIGURE 6: Multi-Instance RAG: Cycle Without Deadlock (Ch. 7.3)
// Exact assignments: R1->T2, R1->T3, R2->T1, R2->T4
// Exact requests:    T1->R1, T3->R2
#let fig-rag-cycle() = fig-wrap(
  [Multi-instance RAG with a cycle ($T_1 arrow.r R_1 arrow.r T_3 arrow.r R_2 arrow.r T_1$) that is *not* deadlocked: $T_2$ and $T_4$ have no outgoing requests and can release instances to break the cycle.],
  box(width: 260pt, height: 148pt)[
    // Resource R1 (top center, 2 dots) at x=106..142, y=10..42
    #place(top + left, dx: 106pt, dy: 12pt, rect(width: 36pt, height: 30pt, fill: fig-fill-soft, stroke: 0.9pt + rule-strong))
    #vec-label(124pt, 5pt, text(font: sans-font, size: 8.0pt, weight: "semibold")[$R_1$], width: 24pt)
    #place(top + left, dx: 121.5pt, dy: 19pt, circle(radius: 2.5pt, fill: ink))
    #place(top + left, dx: 121.5pt, dy: 31pt, circle(radius: 2.5pt, fill: ink))

    // Resource R2 (bottom center, 2 dots) at x=106..142, y=100..132
    #place(top + left, dx: 106pt, dy: 102pt, rect(width: 36pt, height: 30pt, fill: fig-fill-soft, stroke: 0.9pt + rule-strong))
    #vec-label(124pt, 141pt, text(font: sans-font, size: 8.0pt, weight: "semibold")[$R_2$], width: 24pt)
    #place(top + left, dx: 121.5pt, dy: 109pt, circle(radius: 2.5pt, fill: ink))
    #place(top + left, dx: 121.5pt, dy: 121pt, circle(radius: 2.5pt, fill: ink))

    // Thread nodes (circles radius 13pt)
    #let tnode(cx, cy, lbl, fill: white) = place(
      top + left, dx: cx - 13pt, dy: cy - 13pt,
      circle(radius: 13pt, fill: fill, stroke: 0.9pt + rule-strong)[
        #align(center + horizon)[#text(font: sans-font, size: 8.2pt, weight: "semibold")[#lbl]]
      ]
    )
    #tnode(44pt,  72pt, [$T_1$])
    #tnode(206pt, 22pt, [$T_2$], fill: fig-fill-mid)
    #tnode(206pt, 72pt, [$T_3$])
    #tnode(206pt, 124pt, [$T_4$], fill: fig-fill-mid)

    // Request edges (T -> R)
    #vec-arrow(54pt, 63pt, 105pt, 30pt)   // T1 -> R1
    #vec-arrow(195pt, 80pt, 143pt, 111pt) // T3 -> R2

    // Assignment edges (dot inside R -> T)
    #vec-arrow(126pt, 21.5pt, 193pt, 22pt)  // R1 top dot -> T2
    #vec-arrow(126pt, 34pt, 194pt, 66pt)    // R1 bot dot -> T3
    #vec-arrow(121.5pt, 111pt, 55pt, 79pt)  // R2 top dot -> T1
    #vec-arrow(126pt, 123.5pt, 193pt, 124pt) // R2 bot dot -> T4

    // Quiet callouts for unblocked threads
    #place(top + left, dx: 224pt, dy: 16pt, text(font: sans-font, size: 6.9pt, style: "italic", fill: ink-muted)[unblocked])
    #place(top + left, dx: 224pt, dy: 118pt, text(font: sans-font, size: 6.9pt, style: "italic", fill: ink-muted)[unblocked])
  ],
)

// FIGURE 7: Safe vs. Unsafe vs. Deadlocked State Space (Ch. 7.5)
#let fig-safe-unsafe() = fig-wrap(
  [State-space relationship: every deadlocked state is unsafe ($"Deadlocked" subset "Unsafe"$), while every safe state guarantees deadlock avoidance.],
  box(width: 340pt, height: 102pt)[
    // Outer frame split cleanly: Safe (left) vs Unsafe (right)
    #place(top + left, dx: 10pt, dy: 8pt, rect(width: 152pt, height: 86pt, radius: 5pt, fill: white, stroke: 0.9pt + rule-strong)[
      #align(center + horizon)[
        #text(font: sans-font, size: 9.0pt, weight: "semibold", fill: ink)[Safe States]\
        #v(2pt)
        #text(font: sans-font, size: 7.5pt, fill: ink-muted)[Safe sequence exists\ Deadlock impossible]
      ]
    ])
    #place(top + left, dx: 174pt, dy: 8pt, rect(width: 156pt, height: 86pt, radius: 5pt, fill: fig-fill-soft, stroke: 0.9pt + rule-mid))
    #vec-label(252pt, 22pt, text(font: sans-font, size: 9.0pt, weight: "semibold", fill: ink)[Unsafe States], width: 120pt)
    #vec-label(252pt, 35pt, text(font: sans-font, size: 7.3pt, fill: ink-muted)[Deadlock possible (not certain)], width: 140pt)
    #place(top + left, dx: 196pt, dy: 48pt, rect(width: 112pt, height: 36pt, radius: 4pt, fill: fig-fill-mid, stroke: 0.9pt + rule-strong)[
      #align(center + horizon)[
        #text(font: sans-font, size: 8.4pt, weight: "semibold", fill: ink)[Deadlocked]\
        #text(font: sans-font, size: 7.0pt, fill: ink-soft)[$"Deadlocked" subset "Unsafe"$]
      ]
    ])
  ],
)

// FIGURE 8: Disk Scheduling Trajectory: SCAN vs. LOOK (Ch. 8.3)
// Exact worked trace from §8.3:
//   Cylinders 0..2999, start = 1200, moving toward 2999
//   SCAN: 1200 -> 1300 -> 1850 -> 2100 -> 2600 -> 2999 -> 950 -> 400 (4,398)
//   LOOK: 1200 -> 1300 -> 1850 -> 2100 -> 2600 -> 950 -> 400         (3,600)
#let fig-disk-scan-look() = fig-wrap(
  [Head trajectory on cylinders 0–2999 (start 1200, moving toward 2999): SCAN sweeps to boundary 2999 (4,398 cyl), whereas LOOK reverses at 2600 (3,600 cyl), saving 798 cylinders.],
  box(width: 390pt, height: 140pt)[
    #let x0 = 24pt
    #let xw = 344pt
    #let cx(c) = x0 + xw * (c / 2999)
    // Constant-speed vertical time axis: y proportional to cumulative cylinder travel (4,398 cyl -> 82pt)
    #let cy(cum) = 30pt + 82pt * (cum / 4398)

    // Top cylinder axis (y = 20pt): every visited cylinder cleanly labeled (1200 right-aligned, 1300 left-aligned)
    #place(top + left, line(start: (x0, 20pt), end: (x0 + xw, 20pt), stroke: 0.9pt + rule-strong))
    #for c in (0, 400, 950, 1850, 2100, 2600, 2999) {
      let px = cx(c)
      place(top + left, line(start: (px, 17pt), end: (px, 23pt), stroke: 0.7pt + ink-muted))
      place(top + left, dx: px - 14pt, dy: 4pt, box(width: 28pt, align(center)[
        #text(font: mono-font, size: 6.7pt, fill: ink-muted)[#c]
      ]))
    }
    #place(top + left, line(start: (cx(1200), 17pt), end: (cx(1200), 23pt), stroke: 0.7pt + ink-muted))
    #place(top + left, dx: cx(1200) - 21pt, dy: 4pt, box(width: 22pt, align(right)[
      #text(font: mono-font, size: 6.7pt, fill: ink-muted)[1200]
    ]))
    #place(top + left, line(start: (cx(1300), 17pt), end: (cx(1300), 23pt), stroke: 0.7pt + ink-muted))
    #place(top + left, dx: cx(1300) - 1pt, dy: 4pt, box(width: 22pt, align(left)[
      #text(font: mono-font, size: 6.7pt, fill: ink-muted)[1300]
    ]))

    // Subtle vertical guides at 2600 and 2999
    #place(top + left, line(start: (cx(2600), 23pt), end: (cx(2600), 116pt), stroke: (paint: rule-light, thickness: 0.6pt, dash: "dotted")))
    #place(top + left, line(start: (cx(2999), 23pt), end: (cx(2999), 116pt), stroke: (paint: rule-light, thickness: 0.6pt, dash: "dotted")))

    // Shared upward path (constant speed -> single straight diagonal): 1200 -> 1300 -> 1850 -> 2100 -> 2600
    #let shared = ((1200, 0), (1300, 100), (1850, 650), (2100, 900), (2600, 1400))
    #place(top + left, line(start: (cx(1200), cy(0)), end: (cx(2600), cy(1400)), stroke: 1.2pt + ink))
    #for (c, cum) in shared {
      place(top + left, dx: cx(c) - 2.3pt, dy: cy(cum) - 2.3pt, circle(radius: 2.3pt, fill: ink))
    }

    // SCAN branch (solid): 2600(1400) -> 2999(1799) -> 950(3848) -> 400(4398)
    #place(top + left, line(start: (cx(2600), cy(1400)), end: (cx(2999), cy(1799)), stroke: 1.2pt + ink))
    #place(top + left, line(start: (cx(2999), cy(1799)), end: (cx(950), cy(3848)), stroke: 1.2pt + ink))
    #vec-arrow(cx(950), cy(3848), cx(400), cy(4398), stroke: 1.2pt + ink, head: 4.5pt)
    #for (c, cum) in ((2999, 1799), (950, 3848)) {
      place(top + left, dx: cx(c) - 2.3pt, dy: cy(cum) - 2.3pt, circle(radius: 2.3pt, fill: ink))
    }

    // LOOK branch (dashed): 2600(1400) -> 950(3050) -> 400(3600)
    #place(top + left, line(start: (cx(2600), cy(1400)), end: (cx(950), cy(3050)), stroke: (paint: ink-muted, thickness: 1.1pt, dash: "dashed")))
    #vec-arrow(cx(950), cy(3050), cx(400), cy(3600), stroke: 1.1pt + ink-muted, head: 4.5pt, dashed: true)
    #place(top + left, dx: cx(950) - 2.2pt, dy: cy(3050) - 2.2pt, circle(radius: 2.2pt, fill: white, stroke: 0.9pt + ink-muted))

    // Inline annotations
    #vec-label(cx(1200) - 18pt, cy(0), text(font: sans-font, size: 7.0pt, fill: ink-muted)[start], width: 30pt)
    #vec-label(cx(2815), cy(1400) - 6pt, text(font: sans-font, size: 6.8pt, fill: ink-muted)[+399], width: 34pt)
    #vec-label(cx(2815), cy(1799) + 14pt, text(font: sans-font, size: 6.8pt, fill: ink-muted)[+399], width: 34pt)

    // Legend at bottom
    #place(top + left, dx: 92pt, dy: 125pt, stack(
      dir: ltr, spacing: 18pt,
      box[
        #box(baseline: -2pt, line(length: 16pt, stroke: 1.2pt + ink))
        #h(4pt)
        #text(font: sans-font, size: 7.5pt, fill: ink)[SCAN (4,398 cyl)]
      ],
      box[
        #box(baseline: -2pt, line(length: 16pt, stroke: (paint: ink-muted, thickness: 1.1pt, dash: "dashed")))
        #h(4pt)
        #text(font: sans-font, size: 7.5pt, fill: ink-muted)[LOOK (3,600 cyl, saves 798)]
      ],
    ))
  ],
)

// FIGURE 9: Unix Combined Indexed Allocation / Inode Structure (Ch. 9.5)
#let fig-unix-inode() = fig-wrap(
  [Unix combined inode block pointers ($k = "BlockSize" "/" "PtrSize"$ pointers per index block; total $= 12 + k + k^2 + k^3$ data blocks).],
  box(width: 400pt, height: 140pt)[
    // Inode box on left: x=6..94, y=8..132
    #place(top + left, dx: 6pt, dy: 8pt, rect(width: 88pt, height: 124pt, fill: fig-fill-soft, stroke: 0.9pt + rule-strong))
    #vec-label(50pt, 18pt, text(font: sans-font, size: 8.2pt, weight: "semibold")[Inode (FCB)], width: 84pt)
    #place(top + left, line(start: (6pt, 27pt), end: (94pt, 27pt), stroke: 0.7pt + rule-strong))

    // Inode slots
    #let slot(y, h, lbl, fill: white) = place(
      top + left, dx: 12pt, dy: y,
      rect(width: 76pt, height: h, fill: fill, stroke: 0.65pt + rule-mid)[
        #align(center + horizon)[#text(font: sans-font, size: 7.3pt, fill: ink)[#lbl]]
      ]
    )
    #slot(32pt, 22pt, "12 Direct ptrs", fill: white)
    #slot(58pt, 20pt, "Single indirect", fill: fig-fill-mid)
    #slot(82pt, 20pt, "Double indirect", fill: fig-fill-mid)
    #slot(106pt, 20pt, "Triple indirect", fill: fig-fill-mid)

    // Helper for index / data block
    #let iblk(x, y, lbl) = place(
      top + left, dx: x, dy: y,
      rect(width: 48pt, height: 20pt, fill: fig-fill-soft, stroke: 0.75pt + rule-strong)[
        #align(center + horizon)[#text(font: sans-font, size: 7.0pt, fill: ink)[#lbl]]
      ]
    )
    #let dblk(x, y, lbl) = place(
      top + left, dx: x, dy: y,
      rect(width: 66pt, height: 20pt, fill: white, stroke: 0.8pt + rule-strong)[
        #align(center + horizon)[#text(font: sans-font, size: 7.2pt, weight: "semibold", fill: ink)[#lbl]]
      ]
    )

    // Row 1: Direct -> Data (12 blocks)
    #vec-arrow(88pt, 43pt, 328pt, 43pt)
    #dblk(328pt, 33pt, "12 data blks")

    // Row 2: Single -> L1 -> Data (k)
    #vec-arrow(88pt, 68pt, 122pt, 68pt)
    #iblk(122pt, 58pt, [L1 ($k$ ptrs)])
    #vec-arrow(170pt, 68pt, 328pt, 68pt)
    #dblk(328pt, 58pt, [$k$ data blks])

    // Row 3: Double -> L1 -> L2 -> Data (k^2)
    #vec-arrow(88pt, 92pt, 122pt, 92pt)
    #iblk(122pt, 82pt, [L1 ($k$ ptrs)])
    #vec-arrow(170pt, 92pt, 192pt, 92pt)
    #iblk(192pt, 82pt, [L2 ($k$ ptrs)])
    #vec-arrow(240pt, 92pt, 328pt, 92pt)
    #dblk(328pt, 82pt, [$k^2$ data blks])

    // Row 4: Triple -> L1 -> L2 -> L3 -> Data (k^3)
    #vec-arrow(88pt, 116pt, 122pt, 116pt)
    #iblk(122pt, 106pt, [L1 ($k$ ptrs)])
    #vec-arrow(170pt, 116pt, 192pt, 116pt)
    #iblk(192pt, 106pt, [L2 ($k$ ptrs)])
    #vec-arrow(240pt, 116pt, 262pt, 116pt)
    #iblk(262pt, 106pt, [L3 ($k$ ptrs)])
    #vec-arrow(310pt, 116pt, 328pt, 116pt)
    #dblk(328pt, 106pt, [$k^3$ data blks])
  ],
)
