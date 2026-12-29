#!/usr/bin/env python3
"""Inline serif math and prose-hyphen formatting for HTML flashcards and Anki."""
import re

_SKIP_BLOCK_RE = re.compile(
    r"<(pre|svg|script|style|math)\b[^>]*>.*?</\1\s*>|<code>(.*?)</code>",
    re.S | re.I,
)

# Reject C code, shell commands, paths, hex, and state traces
_CODE_REJECT_RE = re.compile(
    r"(->|::|&&|\|\||!=|==|\+\+|--|\+=|-=|\*=|/=|%=|<<|>>|&amp;|/\*|\*/|//|"
    r"0[xXbB][0-9a-fA-F]+|^[/-]|[a-z]+\[|"
    r"\b(?:struct|void|int|char|bool|pid_t|pthread_|sem_|shm_|mq_|mmap|munmap|"
    r"mprotect|msync|fork|exec|wait|waitpid|open|read|write|close|pipe|mkfifo|"
    r"chmod|ls|gcc|ps|top|free|numactl|mount|mkfs|strace|vmstat|iostat|df|du|"
    r"stat|getconf|getpagesize|sigaction|mincore|madvise|signal|acquire|release|"
    r"wakeup|sleep|enqueue|dequeue|pickup|putdown|test|Finish|Need|Allocation|"
    r"Available|Avail|Work|Request|Req|state|buffer|counter|flags|turn|lock|"
    r"count|value|next_|read_|rw_|st_|register[0-9]*|reg[0-9]+|loop|lag|need|"
    r"allocation|MAP_|PROT_|O_|SIG|PTHREAD_|F[0-9]|D[0-9]|S[0-9]|M[0-9]|L[0-9]|"
    r"ext[234]|stdin|stdout|stderr)\b|"
    r"\bMax\b(?!\s+(?:size|blocks))|\bmax\b(?=\[|\s*[−\-]))"
)

_TRACE_REJECT_RE = re.compile(
    r"(?:\[[0-9]+[–-][0-9]+\]|"
    r"^[a-z]+\s*→\s*[a-z]+$|"
    r"^[−-]?[0-9]+(?:\s*→\s*[−-]?[0-9]+)+$|"
    r"^→\s*[−-]?[0-9]+$|"
    r"^[−-]?[0-9]+$|"
    r"^[−-]?[0-9]+\s*[≤≥<>]\s*[−-]?[0-9]+$|"
    r"^\|[−-]?[0-9]+\|\s*=\s*[0-9]+$|"
    r"^\(\s*[0-9]+(?:\s*,\s*[0-9]+)+\s*\)\s*[≤≥]|"
    r"^R[0-9]+\s*→|^T[0-9]+\s*→|^P[0-9]+\s*→\s*P[0-9]+$|"
    r"^[A-Za-z_][A-Za-z0-9_]*\(\)$|"
    r"^0/1$|^≤$|^≥$|=.*-[rwx-]{2}|[rwx-]{3}$)"
)

_MATH_SYM_RE = re.compile(r"[×÷≈≤≥≠∞Σ·−±√⊕⇢ατ⌊⌋⌈⌉₀₁₂₃₄₅₆₇₈₉ᵢⱼₙ]")

_UNICODE_SUB_MAP = str.maketrans({
    "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
    "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9",
    "ᵢ": "i", "ⱼ": "j", "ₙ": "n",
})
_UNICODE_SUB_RUN_RE = re.compile(r"[₀₁₂₃₄₅₆₇₈₉ᵢⱼₙ]+")

# Math subscripts (e.g. T_mem -> T<sub>mem</sub>)
_NAMED_SUB_RE = re.compile(
    r"\b(T|t|S|EAT|MTTF)_(mem|fault|total|max|array|copy|erase|write|seek|rot|xfer|access)\b"
)

# Prose identifiers inside math expressions
_MATH_WORD_UNDERSCORE = {
    "PTE_size": "PTE size",
    "page_size": "page size",
    "block_size": "block size",
    "num_blocks": "num blocks",
    "copy_latency": "t<sub>copy</sub>",
    "erasure_latency": "t<sub>erase</sub>",
    "write_latency": "t<sub>write</sub>",
}

# Single-letter math variables to italicize (B stays upright for Bytes)
_MATH_VARS = set("acdefhijkmnopqrstxyzACDHMNPRSTUWατ")
_TAG_SPLIT_RE = re.compile(r"(<[^>]+>)")
_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9])([A-Za-zατ])(?![A-Za-z0-9])")


def is_inline_math(inner: str) -> bool:
    plain = re.sub(r"<[^>]+>", "", inner).strip()
    if not plain:
        return False
    # 1. Anything with <sup> or <sub> (excluding C code with == or ->)
    if "<sup>" in inner or "<sub>" in inner:
        if "==" in plain or "->" in plain:
            return False
        return True
    # 2. Reject code / commands / tuples / traces / bare numbers
    if _CODE_REJECT_RE.search(plain) or _TRACE_REJECT_RE.search(plain):
        return False
    if ";" in plain and not _MATH_SYM_RE.search(plain):
        return False
    if "→" in plain and not _MATH_SYM_RE.search(plain):
        return False
    # Reject underscores unless it's a known math quantity
    if "_" in plain and not any(k in plain for k in ("_mem", "_fault", "_total", "_max", "_size", "_latency", "num_blocks")):
        return False
    # 3. Math symbols, Greek vars, floor/ceil, or subscripts
    if _MATH_SYM_RE.search(plain):
        return True
    if _NAMED_SUB_RE.search(plain) or any(k in plain for k in _MATH_WORD_UNDERSCORE):
        return True
    # 4. Big-O notation
    if re.fullmatch(r"O\([A-Za-z0-9\s\+\-\^²³\*log]+\)", plain):
        return True
    # 5. Arithmetic sums, mod, single-variable assignments, or ratios
    if re.search(r"\bmod\b", plain):
        return True
    if re.fullmatch(r"(?:[pdNk]\s*=\s*[0-9.,%]+(?:\s*=\s*[0-9.,%]+)?|S\s*=\s*[1-9][0-9]*)", plain):
        return True
    if "=" in plain and re.search(r"[0-9][0-9,.]*\s*[+/]\s*[0-9]", plain):
        if not re.search(r"[a-z]{3,}_", plain):
            return True
    if re.fullmatch(r"[A-Za-z0-9().,%\s]+\s*/\s*[A-Za-z0-9().,%\s]+(?:\s*=\s*[A-Za-z0-9().,%\s]+)?", plain):
        if "," not in plain and re.search(r"(?:^[0-9]+/[0-9]+|^[A-Z]\s*/\s*[A-Z0-9]|^MTTF\s*/|^1\s*/)", plain):
            return True
    return False


# Inter Frozen's ASCII hyphen is 0.648em wide; U+2010 is 0.358em.
_PROSE_SKIP_RE = re.compile(
    r"<(code|pre|svg|kbd|samp|script|style|math)\b[^>]*>.*?</\1\s*>|<!--.*?-->|<[^>]*>",
    re.S | re.I,
)
_WORD_HYPHEN_RE = re.compile(r"(?<=[A-Za-z0-9])-(?=[A-Za-z0-9])")


def tighten_prose_hyphens(html: str) -> str:
    """Swap word-internal ASCII hyphens for U+2010 in visible prose only."""
    if not html or "-" not in html:
        return html
    out = []
    pos = 0
    for m in _PROSE_SKIP_RE.finditer(html):
        out.append(_WORD_HYPHEN_RE.sub("\u2010", html[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(_WORD_HYPHEN_RE.sub("\u2010", html[pos:]))
    return "".join(out)


def _italicize_vars_in_text(txt: str, inside_sub_or_sup: bool = False) -> str:
    def repl(m: re.Match) -> str:
        word = m.group(1)
        if word not in _MATH_VARS:
            return word
        # Keep 's' upright when used as seconds unit (e.g. "1 s")
        if word == "s":
            before = txt[:m.start()]
            if re.search(r"[0-9]\s+$", before):
                return word
        # Keep 'a' upright unless immediately before a subscript or operator
        if word == "a" and not inside_sub_or_sup:
            after = txt[m.end():]
            if not re.match(r"^(?:\s*[=<>≤≥+\-×/]|$)", after):
                return word
        return f"<var>{word}</var>"
    return _TOKEN_RE.sub(repl, txt)


def _render_math_inner(inner: str) -> str:
    s = inner
    # Replace named underscores with clean math notation
    for k, v in _MATH_WORD_UNDERSCORE.items():
        s = s.replace(k, v)
    s = _NAMED_SUB_RE.sub(r"\1<sub>\2</sub>", s)
    # Convert Unicode subscripts (₁, ₂, ᵢ, ...) into crisp HTML <sub>
    s = _UNICODE_SUB_RUN_RE.sub(lambda m: f"<sub>{m.group(0).translate(_UNICODE_SUB_MAP)}</sub>", s)
    # Replace middot multiplication with multiplication sign
    s = re.sub(r"\s*·\s*", " × ", s)
    # Normalize spacing around multiplication sign
    s = re.sub(r"(?<=[^\s(])×(?=[^\s)])", " × ", s)
    # Italicize single-letter math variables outside tags
    parts = _TAG_SPLIT_RE.split(s)
    out = []
    sub_depth = 0
    for part in parts:
        if not part:
            continue
        if part.startswith("<"):
            low = part.lower()
            if low.startswith("<sub") or low.startswith("<sup"):
                sub_depth += 1
            elif low.startswith("</sub") or low.startswith("</sup"):
                sub_depth = max(0, sub_depth - 1)
            out.append(part)
        else:
            out.append(_italicize_vars_in_text(part, inside_sub_or_sup=(sub_depth > 0)))
    return "".join(out)


def format_inline_math(html: str) -> str:
    """Convert pure inline math <code>...</code> spans into <span class="math">...</span>."""
    if not html or "<code>" not in html:
        return html

    def repl(m: re.Match) -> str:
        if m.group(1) is not None:
            # Protected <pre>, <svg>, <script>, <style>, <math> block
            return m.group(0)
        inner = m.group(2)
        if not is_inline_math(inner):
            return m.group(0)
        plain = re.sub(r"<[^>]+>", "", inner).strip()
        rendered = _render_math_inner(inner)
        cls = "math math-nowrap" if len(plain) <= 20 else "math"
        return f'<span class="{cls}">{rendered}</span>'

    return _SKIP_BLOCK_RE.sub(repl, html)


MATH_CSS = r"""
.math {
  font-family: "Libertinus Serif", "STIX Two Text", "Liberation Serif", "Times New Roman", Cambria, Georgia, serif;
  font-size: 1.09em;
  font-style: normal;
  font-variant-numeric: lining-nums proportional-nums;
  color: inherit;
  background: transparent;
  padding: 0 0.04em;
}
.math.math-nowrap {
  white-space: nowrap;
}
.math var {
  font-style: italic;
  font-family: inherit;
}
.math sup, .math sub {
  font-size: 0.72em;
  line-height: 0;
  position: relative;
  vertical-align: baseline;
}
.math sup { top: -0.42em; }
.math sub { bottom: -0.24em; }
"""
