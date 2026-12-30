"""Convert PyMuPDF character runs from the source PDF into Markdown + LaTeX.

Adapted from QuadriviumPress/energyAndHumanAmbitions/scripts/mathtext.py.
Dynamics adds Latin Modern font classification and a math-renderer hook so
ambiguous glyph arrangements can retain their original vector artwork.

The source PDF is pdfTeX output using the ``newpx``/``TeX Gyre Pagella`` font
set.  Mathematics is encoded with Unicode Mathematical Alphanumeric Symbols
(U+1D400..U+1D7FF) drawn from the ``NewPXMI`` family, while operators come from
``pxsys``/``pxmiaX``.  Superscripts and subscripts carry no structural markup at
all: they are ordinary characters set at a smaller size and a shifted baseline.

This module rebuilds that structure from character geometry.
"""

from __future__ import annotations

from functools import partial
import collections
import dataclasses
import re
from math_glyphs import math_alnum_to_latex
from pdf_math import LineRenderer, MATH_WORDS, _modal, char_to_latex as _char_to_latex

# --------------------------------------------------------------------------
# font classification
# --------------------------------------------------------------------------

#: fonts used by the book's body text
TEXT_FONTS = {
    "TeXGyrePagellaX-Regular",
    "TeXGyrePagellaX-Bold",
    "TeXGyrePagellaX-Italic",
    "TeXGyrePagellaX-BoldItal",
    "TeXGyrePagella-Regular",
    "TeXGyrePagella-Italic",
    "TeXGyreHeros-Regular",
    "TeXGyreHeros-Bold",
}

#: fonts that only ever carry mathematics
MATH_FONTS = {
    "NewPXMI",
    "NewPXMI_gnu",
    "pxmiaX",
    "pxsys",
    "txexs",
    "Cmmi10",
    "Cmr10",
    "wasy9",
    "Symbol",
}

#: typewriter font, used for URLs and file paths; never mathematics
MONO_FONTS = {"BeraSansMono-Roman"}

#: glyph fonts used only to draw the margin's information/caution symbols
ICON_FONTS = {"CalistoMT-BoldItalic", "MSAM10", "txsya"}

#: fonts that only appear *inside* figures (matplotlib, screenshots, logos)
FIGURE_FONTS = {
    "BitstreamVeraSans-Roman",
    "MyriadPro-Regular",
    "MyriadPro-Bold",
    "MyriadPro-Semibold",
    "MyriadPro-It",
    "ArialMT",
    "Arial-BoldMT",
    "Arial-ItalicMT",
    "Arial-Black,Bold",
    "ArialNarrow-Bold",
    "ArialNarrow-Italic",
    "ACaslonPro-Semibold",
    "NewsGothicMT",
    "NewsGothicMT-Bold",
    "CalistoMT-BoldItalic",
    "CopperplateGothic-Light",
}


def font_class(font: str) -> str:
    if font.startswith("LMMath"):
        return "math"
    if font.startswith(("LMRoman", "LMSans")):
        return "text"
    if font in ICON_FONTS:
        return "icon"
    if font in MONO_FONTS:
        return "mono"
    if font in MATH_FONTS:
        return "math"
    if font in FIGURE_FONTS:
        return "figure"
    if font in TEXT_FONTS:
        return "text"
    # unknown fonts default to text so nothing is silently dropped
    return "text"


# --------------------------------------------------------------------------
# Unicode math alphanumerics -> LaTeX
# --------------------------------------------------------------------------

SYMBOL_MAP = {
    "∆": r"\Delta",
    "ϕ": r"\varphi", "ϑ": r"\vartheta", "ϵ": r"\varepsilon",
    "ı": r"\imath", "ȷ": r"\jmath",
    "×": r"\times", "·": r"\cdot", "−": "-", "–": "-", "—": "---",
    "∼": r"\sim", "≈": r"\approx", "≡": r"\equiv", "≠": r"\neq",
    "≤": r"\le", "≥": r"\ge", "≪": r"\ll", "≫": r"\gg",
    "→": r"\rightarrow", "←": r"\leftarrow", "⇒": r"\Rightarrow",
    "↔": r"\leftrightarrow", "∝": r"\propto", "∞": r"\infty",
    "±": r"\pm", "∓": r"\mp", "÷": r"\div", "√": r"\sqrt",
    "∫": r"\int", "∑": r"\sum", "∏": r"\prod", "∂": r"\partial",
    "∇": r"\nabla", "∈": r"\in", "∘": r"\circ", "◦": r"\circ",
    "°": r"\circ", "⊕": r"\oplus", "⊙": r"\odot", "♂": r"\mars",
    "ℎ": "h", "ℓ": r"\ell", "ℏ": r"\hbar", "µ": r"\mu", "μ": r"\mu",
    "Δ": r"\Delta", "Σ": r"\Sigma", "Ξ": r"\Xi", "Γ": r"\Gamma",
    "Π": r"\Pi", "Θ": r"\Theta", "Υ": r"\Upsilon", "Φ": r"\Phi",
    "Λ": r"\Lambda", "Ψ": r"\Psi", "Ω": r"\Omega",
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta",
    "ε": r"\epsilon", "ζ": r"\zeta", "η": r"\eta", "θ": r"\theta",
    "λ": r"\lambda", "ν": r"\nu", "ξ": r"\xi", "π": r"\pi", "ρ": r"\rho",
    "σ": r"\sigma", "τ": r"\tau", "φ": r"\phi", "χ": r"\chi",
    "ψ": r"\psi", "ω": r"\omega",
    "⟨": r"\langle", "⟩": r"\rangle", "‖": r"\|",
    "⊥": r"\perp", "∥": r"\parallel", "∠": r"\angle",
    "′": "'", "″": "''",
    "’": r"\text{’}", "‘": r"\text{‘}",
    "▶": r"\blacktriangleright", "✓": r"\checkmark",
    "\u0010": "(", "\u0011": ")", "\u0012": "[", "\u0013": "]",
    "\u0000": "(", "\u0001": ")",
}

char_to_latex = partial(_char_to_latex, symbols=SYMBOL_MAP)


# --------------------------------------------------------------------------
# multi-letter operator names that should be typeset upright
# --------------------------------------------------------------------------

_OPNAMES = ["ln", "log", "exp", "sin", "cos", "tan", "max", "min", "arctan"]


def _tidy_math(s: str) -> str:
    """Cosmetic clean-up of a generated math fragment."""
    s = s.replace("\u2009", r"\,").replace("\u2005", r"\,").replace("\u200a", "")
    s = re.sub(r"\s+", " ", s).strip()
    # upright operator names
    for op in _OPNAMES:
        s = re.sub(rf"(?<![\\A-Za-z]){op}(?![A-Za-z])", "\\\\" + op + " ", s)
    s = re.sub(r"\\(ln|log|exp|sin|cos|tan|max|min|arctan)\s+", r"\\\1 ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace(" }", "}")
    s = re.sub(r"\\dot\{\}\s*(\\?[A-Za-z]+)", r"\\dot{\1}", s)
    for _ in range(6):
        merged = re.sub(r"\\mathrm\{([^{}]*)\}([./,-]?)\\mathrm\{",
                        lambda m: "\\mathrm{" + m.group(1) + m.group(2), s)
        if merged == s:
            break
        s = merged
    s = re.sub(r"\\sqrt\s*(\d+(?:\.\d+)?|[A-Za-z]+(?:\^\{[^}]*\})?|\\[A-Za-z]+(?!\s*\{))", r"\\sqrt{\1}", s)
    s = re.sub(r"\s+([)\]}.,;])", r"\1", s)
    s = re.sub(r"([([{])\s+", r"\1", s)
    # pdfTeX orders scripts by position, so one script can be interrupted by
    # the other kind; rejoin the halves rather than emit a double subscript
    for _ in range(4):
        joined = re.sub(r"_\{([^{}]*)\}(\s*\^\{[^{}]*\})_\{([^{}]*)\}",
                        r"_{\1\3}\2", s)
        joined = re.sub(r"\^\{([^{}]*)\}(\s*_\{[^{}]*\})\^\{([^{}]*)\}",
                        r"^{\1\3}\2", joined)
        if joined == s:
            break
        s = joined
    for _ in range(3):
        primed = re.sub(r"([\^_])\{([^{}]*)'([^{}]*)\}", r"\1{\2\\prime \3}", s)
        if primed == s:
            break
        s = primed
    s = re.sub(r"\s*\^\{\s*\\circ\s*\}", "^{\\\\circ}", s)
    s = re.sub(r"(?<![{^])\\circ", "^{\\\\circ}", s)
    return s


# --------------------------------------------------------------------------
# line rendering: characters -> Markdown with embedded LaTeX
# --------------------------------------------------------------------------

DELIM_FONTS = {"txexs", "Symbol"}
FLAT_FONTS = DELIM_FONTS | MONO_FONTS


def is_flat(font: str) -> bool:
    """True for glyphs whose drawn size carries no script meaning.

    An extension-font delimiter is set smaller than the expression it
    encloses, so reading its size as a script level would nest the whole
    bracketed term into a superscript.
    """
    return font in FLAT_FONTS or "Extension" in font


def reference_baseline(chars):
    """The baseline and body size a run of mathematics is written on."""
    vis = [c for c in chars if c.c.strip() and not is_flat(c.font)]
    if not vis:
        return None
    base_y = _modal([round(c.y, 1) for c in vis])
    on_line = [round(c.size, 1) for c in vis if abs(round(c.y, 1) - base_y) <= 0.7]
    return base_y, max(on_line) if on_line else max(round(c.size, 1) for c in vis)


def _script_levels(chars, reference=None):
    """Assign a script-nesting path to every character from its geometry.

    ``reference`` supplies the enclosing baseline, so that a lone exponent
    left beside a fraction still reads as a script rather than a digit.
    """
    vis = [c for c in chars if c.c.strip() and not is_flat(c.font)]
    if not vis:
        vis = [c for c in chars if c.c.strip()]
    if not vis:
        return [(c, ()) for c in chars]
    if reference is not None:
        base_y, base_size = reference
    else:
        base_y = _modal([round(c.y, 1) for c in vis])
        base_size = max(round(c.size, 1) for c in vis
                        if abs(round(c.y, 1) - base_y) <= 0.7) if any(
            abs(round(c.y, 1) - base_y) <= 0.7 for c in vis) else max(
            round(c.size, 1) for c in vis)
    stack = [(base_y, base_size, None)]
    out = []
    for ch in chars:
        if is_flat(ch.font) and ch.c.strip():
            # an extensible delimiter closes any script it encloses
            del stack[1:]
            out.append((ch, ()))
            continue
        if not ch.c.strip():
            out.append((ch, tuple(s[2] for s in stack[1:])))
            continue
        y, sz = round(ch.y, 1), round(ch.size, 1)
        while len(stack) > 1:
            top = stack[-1]
            if abs(y - top[0]) <= 0.8 and abs(sz - top[1]) <= 0.6:
                break
            if sz <= top[1] - 0.45 and abs(y - top[0]) > 0.55:
                break                       # a deeper script; keep the stack
            stack.pop()
        top = stack[-1]
        if abs(y - top[0]) <= 0.8 and abs(sz - top[1]) <= 0.6:
            pass
        elif sz <= top[1] - 0.45 and abs(y - top[0]) > 0.55:
            stack.append((y, sz, "^" if y < top[0] - 0.4 else "_"))
        else:
            # a plain change of size on the same baseline is a font change
            stack = [(y, sz, None)]
        out.append((ch, tuple(s[2] for s in stack[1:])))
    return out


def _is_mathchar(ch):
    if ch.c in "⃗ˆ˙¨¯ˇ˘˜∆̸":
        return True
    if font_class(ch.font) == "math":
        return True
    cp = ord(ch.c[0])
    return 0x1D400 <= cp <= 0x1D7FF or (0xD400 <= cp <= 0xD7FF and font_class(ch.font) != "figure")


def _style_of(ch):
    bold = "Bold" in ch.font
    italic = "Ital" in ch.font
    return ("**" if bold and not italic else
            "***" if bold and italic else
            "*" if italic else "")


def _emit_math(atoms):
    out = []
    open_paths = []
    upright = []

    def flush_upright():
        if upright:
            word = "".join(upright)
            out.append("\\" + word + " " if word in MATH_WORDS
                       else "\\mathrm{" + word + "}")
            upright.clear()

    for ch, path, _ in atoms:
        path = list(path)
        if path != open_paths[:len(path)] or len(path) != len(open_paths):
            flush_upright()
        while len(open_paths) > len(path) or (open_paths and path[:len(open_paths)] != open_paths):
            out.append("}")
            open_paths.pop()
        while len(open_paths) < len(path):
            kind = path[len(open_paths)]
            out.append(kind + "{")
            open_paths.append(kind)
        c = ch.c
        if not c.strip():
            flush_upright()
            out.append(" ")
            continue
        if len(c) != 1:
            flush_upright()
            # a pre-rendered command must not run into the next glyph
            out.append(c + " " if re.search(r"\\[a-zA-Z]+$", c) else c)
            continue
        if c == "\u00a4":
            flush_upright()
            out.append("\\dot{}")
            continue
        if font_class(ch.font) == "text" and c.isalpha() and c.isascii():
            upright.append(c)
            continue
        flush_upright()
        piece = char_to_latex(c)
        out.append(piece + " " if re.fullmatch(r"\\[a-zA-Z]+", piece) else piece)
    flush_upright()
    out.extend("}" * len(open_paths))
    return _tidy_math("".join(out))


_renderer = LineRenderer(
    font_class, _is_mathchar, _script_levels, _style_of, _emit_math,
)
render_line = _renderer.render_line


# --------------------------------------------------------------------------
# structured reconstruction: accents, equation lines, fractions, radicals
# --------------------------------------------------------------------------

#: combining marks pdfTeX draws as separate glyphs sitting over their base
ACCENT_KEY = "accent"

ACCENT_MACROS = {
    "\u20d7": "\\vec", "\u02c6": "\\hat", "\u02d9": "\\dot",
    "\u00a8": "\\ddot", "\u00af": "\\bar", "\u02c7": "\\check",
    "\u02d8": "\\breve", "\u02dc": "\\tilde",
}

#: a slash drawn over a relation negates it rather than decorating a letter
NEGATION = "\u0338"

RADICAL = "\u221a"


#: the delimiter, operator or radical each extension glyph family stands for
_EXTENSION_BASES = {
    "parenleft": "(", "parenright": ")",
    "bracketleft": "[", "bracketright": "]",
    "braceleft": "\\{", "braceright": "\\}",
    "angbracketleft": "\\langle", "angbracketright": "\\rangle",
    "floorleft": "\\lfloor", "floorright": "\\rfloor",
    "ceilingleft": "\\lceil", "ceilingright": "\\rceil",
    "vextendsingle": "|", "vextenddouble": "\\|",
    "slash": "/", "backslash": "\\backslash",
    "integral": "\\int", "contintegral": "\\oint",
    "summation": "\\sum", "product": "\\prod",
}

#: how tall pdfTeX drew the delimiter, as an unpaired LaTeX size command
_EXTENSION_SIZES = {"big": "\\big", "Big": "\\Big",
                    "bigg": "\\bigg", "Bigg": "\\Bigg"}

#: pieces that continue a delimiter already emitted by its top piece
_EXTENSION_PIECES = ("bt", "ex", "vertex", "mid")


def extension_latex(name):
    """LaTeX for one extension-font glyph, or ``None`` to drop the piece.

    Tall delimiters are drawn either as a single sized glyph or as top,
    extension and bottom pieces; only the first of a stack is emitted, and the
    size commands are the unpaired ``\\big`` family so that a delimiter split
    across a fraction can never leave ``\\left`` without ``\\right``.
    """
    if not name:
        return None
    if name.startswith("radical"):
        return None if name[7:] in _EXTENSION_PIECES else "\\sqrt"
    if name.startswith("braceh"):
        return None                          # horizontal brace pieces
    base, size = name, ""
    for suffix, command in _EXTENSION_SIZES.items():
        if base.endswith(suffix) and base[:-len(suffix)] in _EXTENSION_BASES:
            base, size = base[:-len(suffix)], command
            break
    else:
        for suffix in ("display", "text"):
            if base.endswith(suffix) and base[:-len(suffix)] in _EXTENSION_BASES:
                base = base[:-len(suffix)]
                break
        else:
            for suffix in _EXTENSION_PIECES:
                if base.endswith(suffix) and base[:-len(suffix)] in _EXTENSION_BASES:
                    return None              # continues the top piece
            if base.endswith("tp") and base[:-2] in _EXTENSION_BASES:
                base, size = base[:-2], "\\Bigg"
    symbol = _EXTENSION_BASES.get(base)
    if symbol is None:
        return None
    if not size or symbol.startswith("\\") and symbol[1:].isalpha() \
            and base in ("integral", "contintegral", "summation", "product"):
        return symbol
    return size + symbol


def _mid(ch):
    return ch.x + (ch.w or 0.0) / 2.0


def _replace_char(ch, text):
    """A copy of ``ch`` carrying pre-rendered LaTeX instead of one glyph."""
    try:
        return dataclasses.replace(ch, c=text)
    except TypeError:                       # not a dataclass; fall back
        clone = type(ch)(text, ch.x, ch.y, ch.size, ch.font)
        clone.w = ch.w
        return clone


def _base_latex(ch):
    """LaTeX for a single glyph that is about to be wrapped in an accent."""
    if len(ch.c) != 1:
        return ch.c
    piece = char_to_latex(ch.c)
    if font_class(ch.font) == "text" and ch.c.isalpha():
        return "\\mathrm{" + piece + "}"
    return piece


def attach_accents(chars):
    """Fold combining accents onto the glyph each one decorates.

    pdfTeX emits ``r`` and its arrow as two glyphs at the same baseline, in
    font order rather than reading order, so an accent is matched to the
    nearest unclaimed base glyph on its own line.
    """
    marks = [c for c in chars if c.c in ACCENT_MACROS or c.c == NEGATION]
    if not marks:
        return chars
    bases = [c for c in chars
             if c.c.strip() and c.c not in ACCENT_MACROS and c.c != NEGATION]
    claimed = collections.defaultdict(list)
    consumed = set()
    for mark in marks:
        candidates = []
        for base in bases:
            # pdfTeX raises an accent over an ascender such as ``k``, so the
            # base sits at or below the mark's own origin, never above it
            lift = base.y - mark.y
            if not -1.2 <= lift <= 0.45 * max(base.size, 6.0):
                continue
            # accents carry no advance width, so their recorded origin is the
            # only stable anchor: compare left edges, not centres
            gap = mark.x - base.x
            # an accent is centred over its base, so it reaches further right
            # on a wide glyph such as ``m``; leftward slack stays small
            usual = 0.25 * max(base.size, 8.0)
            if -usual <= gap <= max((base.w or 0.0) + 1.0, usual):
                candidates.append((abs(gap), base))
        if len(candidates) > 1:
            # a wide glyph's accent can also sit over its neighbour's box, so
            # an ambiguous mark is resolved by the much tighter usual offset
            tight = [c for c in candidates
                     if c[0] <= 0.25 * max(c[1].size, 8.0)]
            candidates = tight or []
        best = min(candidates, key=lambda c: c[0])[1] if candidates else None
        if best is not None:
            claimed[id(best)].append(mark)
            consumed.add(id(mark))
    if not claimed:
        return chars
    out = []
    for ch in chars:
        if id(ch) in consumed:
            continue                        # folded into the glyph it decorates
        marks_here = claimed.get(id(ch))
        if not marks_here:
            out.append(ch)
            continue
        # the mark drawn lowest sits closest to the glyph, so it binds first
        text = _base_latex(ch)
        for mark in sorted(marks_here, key=lambda m: -m.y):
            if mark.c == NEGATION:
                text = "\\not " + text
            else:
                text = ACCENT_MACROS[mark.c] + "{" + text + "}"
        out.append(_replace_char(ch, text))
    return out


def _cluster(values, tolerance):
    """Group sorted scalars into runs separated by more than ``tolerance``."""
    groups = []
    for value in sorted(values):
        if groups and value - groups[-1][-1] <= tolerance:
            groups[-1].append(value)
        else:
            groups.append([value])
    return [sum(g) / len(g) for g in groups]


def equation_lines(chars, bars):
    """Split a display cluster into its logical equation lines.

    Numerators and denominators share a line with the rule between them, so
    baselines are taken from the glyphs that no fraction rule spans, and every
    remaining glyph joins whichever baseline it is closest to.
    """
    body = [c for c in chars if c.c.strip()]
    if not body:
        return []

    def spanned(ch):
        return any(b[0] - 1 <= _mid(ch) <= b[2] + 1 for b in bars)

    free = [c for c in body if not spanned(c)] or body
    full = max(c.size for c in free)
    anchors = _cluster([c.y for c in free if c.size >= full - 0.6], 4.0)
    if len(anchors) <= 1:
        return split_columns(body, list(bars))
    lines = [([], []) for _ in anchors]

    def nearest(y):
        return min(range(len(anchors)), key=lambda i: abs(anchors[i] - y))

    grown = []
    for ch in body:
        if getattr(ch, "glyph", "") and len(ch.bbox) == 4:
            grown.append(ch)
        else:
            lines[nearest(ch.y)][0].append(ch)
    for bar in bars:
        lines[nearest(bar[1])][1].append(bar)
    # A grown delimiter is drawn tall and centred on what it encloses, so its
    # origin can sit marginally nearer the line above than its own baseline.
    # Place it on the line whose glyphs its artwork actually spans.
    extents = []
    for chars_here, _ in lines:
        boxes = [c.bbox for c in chars_here if len(c.bbox) == 4]
        extents.append((min(b[1] for b in boxes), max(b[3] for b in boxes))
                       if boxes else None)
    for ch in grown:
        best, covered = nearest(ch.y), None
        for index, span in enumerate(extents):
            if span is None:
                continue
            overlap = min(ch.bbox[3], span[1]) - max(ch.bbox[1], span[0])
            if covered is None or overlap > covered:
                best, covered = index, overlap
        lines[best][0].append(ch)
    out = []
    for cs, bs in lines:
        if cs:
            out.extend(split_columns(cs, bs))
    return out


#: symbols that make a run of glyphs a statement in its own right
RELATIONS = set("=<>≈≡≤≥≠∝→⇒≪≫")

#: a column break is several quads wide; ordinary display spacing is not
_COLUMN_GAP = 2.8


def split_columns(chars, bars):
    """Separate equations the source set side by side on one line.

    Two independent equations share a baseline whenever they fit, parted by a
    gap several times wider than any spacing inside an expression.
    """
    ordered = sorted(chars, key=lambda c: c.x)
    size = _modal([round(c.size, 1) for c in ordered]) or 10.0
    groups = [[ordered[0]]]
    for previous, ch in zip(ordered, ordered[1:]):
        edge = max(p.x + (p.w or 0.0) for p in groups[-1])
        if ch.x - edge > _COLUMN_GAP * size:
            groups.append([ch])
        else:
            groups[-1].append(ch)
    # a run carrying no relation is a continuation, not an equation of its own
    merged = [groups[0]]
    for group in groups[1:]:
        if any(c.c in RELATIONS for c in group):
            merged.append(group)
        else:
            merged[-1].extend(group)
    if len(merged) == 1:
        return [(chars, bars)]
    out = []
    for group in merged:
        lo = min(c.x for c in group)
        hi = max(c.x + (c.w or 0.0) for c in group)
        out.append((group, [b for b in bars if lo - 2 <= b[0] and b[2] <= hi + 2]))
    return out


def resolve_extensions(chars):
    """Replace extension-font glyphs with the delimiter or operator they draw."""
    out = []
    stacked = {}
    for ch in sorted(chars, key=lambda c: (c.x, c.y)):
        name = getattr(ch, "glyph", "")
        if not name:
            out.append(ch)
            continue
        piece = extension_latex(name)
        if piece is None:
            continue                        # a continuation of a tall delimiter
        # An extensible rule is drawn as one glyph repeated down the column;
        # every repeat draws the same delimiter, so only the first counts.
        previous = stacked.get(name)
        if previous is not None and abs(ch.x - previous.x) < 1.5:
            if len(previous.bbox) == 4 and len(ch.bbox) == 4:
                previous.bbox = (previous.bbox[0], min(previous.bbox[1], ch.bbox[1]),
                                 previous.bbox[2], max(previous.bbox[3], ch.bbox[3]))
            continue
        kept = _replace_char(ch, piece)
        stacked[name] = kept
        out.append(kept)
    return out


#: operators that carry their limits stacked above and below rather than beside
BIG_OPERATORS = {"\\int", "\\oint", "\\sum", "\\prod", "∫", "∑",
                 "∏", "∮"}


def attach_limits(chars, reference):
    """Fold the limits stacked over and under a big operator into scripts.

    An integral's bounds are drawn above and below the sign at nearly the same
    horizontal position, so reading the row left to right interleaves them.
    """
    if reference is None:
        return chars
    base_y, base_size = reference
    ordered = sorted(chars, key=lambda c: (c.x, c.y))
    displaced = lambda c: abs(c.y - base_y) > 0.35 * base_size
    out = []
    index = 0
    while index < len(ordered):
        ch = ordered[index]
        if ch.c not in BIG_OPERATORS \
                and getattr(ch, "glyph", "") != "vextendsingle":
            out.append(ch)
            index += 1
            continue
        end = index + 1
        while end < len(ordered) and displaced(ordered[end]) \
                and not getattr(ordered[end], "glyph", ""):
            end += 1
        limits = ordered[index + 1:end]
        if not limits:
            out.append(ch)
            index += 1
            continue
        upper = [c for c in limits if c.y < base_y]
        lower = [c for c in limits if c.y >= base_y]
        text = char_to_latex(ch.c) if len(ch.c) == 1 else ch.c
        if lower:
            text += "_{" + render_math_only(lower) + "}"
        if upper:
            text += "^{" + render_math_only(upper) + "}"
        out.append(_replace_char(ch, text))
        index = end
    return out


def render_math_only(chars, reference=None):
    """LaTeX for a run of characters that is known to be mathematics."""
    chars, _ = _renderer.strip_icons(chars)
    chars = [c for c in chars if c.c.strip()]
    if not chars:
        return ""
    chars = resolve_extensions(chars)
    chars = attach_accents(chars)
    chars = attach_limits(chars, reference)
    chars = sorted(chars, key=lambda c: (c.x, c.y))
    chars = _renderer.insert_spaces(chars)
    levelled = _script_levels(chars, reference)
    atoms = [[ch, path, ""] for ch, path in levelled]
    return _emit_math(atoms)


def render_fraction_region(chars, bars, reference=None):
    """Rebuild ``\\frac`` and ``\\sqrt`` structures drawn as rows and a rule.

    ``bars`` are the drawn rules as ``(x0, y, x1, kind)``; the widest one is
    the outermost structure, and everything to its left and right, and above
    and below it, is laid out recursively.
    """
    chars = [c for c in chars if c.c.strip()]
    if not chars:
        return ""
    bars = sorted(bars, key=lambda b: -(b[2] - b[0]))
    if not bars:
        return render_math_only(chars, reference)
    bar, rest = bars[0], bars[1:]
    lo, hi = bar[0] - 1.0, bar[2] + 1.0
    kind = bar[3] if len(bar) > 3 and isinstance(bar[3], str) else "frac"

    left = [c for c in chars if _mid(c) < lo]
    right = [c for c in chars if _mid(c) > hi]
    over = [c for c in chars if lo <= _mid(c) <= hi and c.y < bar[1]]
    under = [c for c in chars if lo <= _mid(c) <= hi and c.y > bar[1]]

    def pick(predicate):
        return [b for b in rest if predicate(b)]

    out = []
    if kind == "sqrt":
        # the radical sign itself sits just left of the rule it carries
        left = [c for c in left
                if not (c.c == RADICAL and abs(c.x + (c.w or 0.0) - bar[0]) < 6)]
        under = sorted(under + over, key=lambda c: c.x)
    if left:
        out.append(render_fraction_region(left, pick(lambda b: b[2] <= lo), reference))
    if kind == "sqrt":
        out.append("\\sqrt{" + render_fraction_region(
            under, pick(lambda b: b[0] >= lo and b[2] <= hi)) + "}")
    else:
        num = render_fraction_region(
            over, pick(lambda b: b[0] >= lo and b[2] <= hi and b[1] < bar[1]))
        den = render_fraction_region(
            under, pick(lambda b: b[0] >= lo and b[2] <= hi and b[1] > bar[1]))
        out.append("\\frac{" + num + "}{" + den + "}")
    if right:
        out.append(render_fraction_region(right, pick(lambda b: b[0] >= hi), reference))
    return _tidy_math(" ".join(p for p in out if p))


def classify_bars(chars, bars):
    """Label each drawn rule as a fraction rule or the vinculum of a radical."""
    out = []
    for x0, y, x1, _width in bars:
        kind = "frac"
        for ch in chars:
            if ch.c == RADICAL and abs(ch.x + (ch.w or 0.0) - x0) < 6 \
                    and abs(ch.y - y) < 14:
                kind = "sqrt"
                break
        out.append((x0, y, x1, kind))
    return out


#: LaTeX spelling -> the source glyph it stands for, for the coverage check
_REVERSE_SYMBOLS = {}
for _glyph, _latex in SYMBOL_MAP.items():
    _REVERSE_SYMBOLS.setdefault(_latex.strip(), _glyph)
#: a prime is spelled out when it lands inside a script group
_REVERSE_SYMBOLS.setdefault("\\prime", "'")

#: structural markup that corresponds to drawn rules or layout, not to glyphs
_STRUCTURAL = {
    "\\frac", "\\left", "\\right", "\\mathrm", "\\begin", "\\end", "\\aligned",
    "\\big", "\\Big", "\\bigg", "\\Bigg", "\\bigl", "\\bigr", "\\Bigl",
    "\\Bigr", "\\biggl", "\\biggr", "\\Biggl", "\\Biggr", "\\quad", "\\qquad",
    "\\,", "\\;", "\\:", "\\!", "\\ ", "\\\\", "\\text",
}


#: glyph pairs the source and the LaTeX spell differently but mean identically
_EQUIVALENT = {"\u2212": "-", "\u2013": "-", "\u2010": "-", "\u25e6": "\u2218",
               "\u00b0": "\u2218",
               "\u0010": "(", "\u0011": ")", "\u0012": "[", "\u0013": "]",
               "\u0000": "(", "\u0001": ")", "\u210e": "h",
               "\u00b5": "\u03bc", "\u2032": "'"}


def _normalise(glyph):
    return _EQUIVALENT.get(glyph, glyph)


def _delatex(latex):
    """Reduce LaTeX back to the multiset of source glyphs it represents."""
    counts = collections.Counter()
    latex = re.sub(r"\\(?:begin|end)\{[a-zA-Z*]+\}", " ", latex)
    for token in re.finditer(r"\\[a-zA-Z]+|\\.|[^\s{}&^_]", latex):
        text = token.group(0)
        if text in _STRUCTURAL:
            continue
        if text == "\\sqrt":
            counts[RADICAL] += 1
            continue
        if text in ACCENT_MACROS.values():
            counts[ACCENT_KEY] += 1
            continue
        if text == "\\not":
            counts[NEGATION] += 1
            continue
        if text in _REVERSE_SYMBOLS:
            counts[_normalise(_REVERSE_SYMBOLS[text])] += 1
            continue
        if len(text) == 2 and text[0] == "\\":
            counts[_normalise(text[1])] += 1
            continue
        if text.startswith("\\"):
            counts[text] += 1
            continue
        counts[_normalise(text)] += 1
    return counts


def _source_glyphs(chars):
    """The multiset of glyphs the PDF actually drew for these characters.

    Extension glyphs are resolved first, so that the pieces of one grown
    delimiter count once, exactly as the renderer emits them once.
    """
    counts = collections.Counter()
    for ch in resolve_extensions([c for c in chars if c.c.strip()]):
        if not ch.c.strip() or font_class(ch.font) == "icon":
            continue
        if ch.c in ACCENT_MACROS:
            counts[ACCENT_KEY] += 1
            continue
        if ch.c == NEGATION:
            counts[NEGATION] += 1
            continue
        if getattr(ch, "glyph", ""):
            counts.update(_delatex(ch.c))
            continue
        glyph = math_alnum_to_latex(ch.c)
        if glyph is None:
            counts[_normalise(ch.c)] += 1
        elif glyph in _REVERSE_SYMBOLS:
            counts[_normalise(_REVERSE_SYMBOLS[glyph])] += 1
        elif len(glyph) == 1:
            counts[_normalise(glyph)] += 1
        else:
            counts[glyph.strip()] += 1
    return counts


#: commands that must be followed by an argument to typeset at all
_NEEDS_ARGUMENT = {"\\frac", "\\sqrt", "\\vec", "\\hat", "\\dot", "\\ddot",
                   "\\bar", "\\tilde", "\\check", "\\breve", "\\mathrm",
                   "\\overline", "\\underline"}


def latex_is_well_formed(latex):
    """Whether a fragment can be typeset at all.

    Glyph coverage cannot see a structural fault: a base carrying two
    subscripts, or a rule whose argument fell outside the region, keeps every
    glyph and still fails to render. Anything rejected here keeps its artwork.
    """
    depth, position, length = 0, 0, len(latex)
    scripts = {0: set()}
    while position < length:
        ch = latex[position]
        if ch == "\\":
            token = re.match(r"\\[a-zA-Z]+|\\.", latex[position:])
            if not token:
                return False
            name = token.group(0)
            position += len(name)
            if name in _NEEDS_ARGUMENT:
                rest = latex[position:].lstrip()
                if not rest or rest[0] in "}]),^_&":
                    return False
            scripts[depth] = set()
            continue
        if ch == "{":
            depth += 1
            scripts[depth] = set()
            position += 1
            continue
        if ch == "}":
            depth -= 1
            if depth < 0:
                return False
            position += 1
            continue
        if ch in "^_":
            marks = scripts.setdefault(depth, set())
            if ch in marks:
                return False                # a second script on one base
            marks.add(ch)
            position += 1
            rest = latex[position:].lstrip()
            if not rest or rest[0] in "}^_":
                return False                # a script with nothing to raise
            continue
        if not ch.isspace():
            scripts[depth] = set()          # a new base clears its scripts
        position += 1
    return depth == 0


def coverage_gap(chars, latex):
    """Glyphs the LaTeX dropped or invented, as ``(missing, added)``.

    A reconstruction is only trustworthy when it accounts for every glyph the
    PDF drew, so this is the gate that decides whether the SVG is replaced.
    """
    if not latex:
        return _source_glyphs(chars), collections.Counter()
    if latex.count("{") != latex.count("}"):
        return collections.Counter({"braces": 1}), collections.Counter()
    want = _source_glyphs(chars)
    got = _delatex(latex)
    # ``\mathrm{...}`` letters and operator names round-trip as plain letters
    for name in MATH_WORDS:
        while got.get("\\" + name, 0):
            got["\\" + name] -= 1
            if not got["\\" + name]:
                del got["\\" + name]
            for letter in name:
                got[letter] += 1
    missing = want - got
    added = got - want
    return missing, added


def render_display(chars, bars):
    """LaTeX for a whole display cluster, aligned when it spans several lines.

    Accents and tall delimiters are resolved before any geometric splitting,
    because a fraction rule drawn across an accent would otherwise separate
    the mark from the glyph it belongs to.
    """
    chars = resolve_extensions([c for c in chars if c.c.strip()])
    chars = attach_accents(chars)
    lines = equation_lines(chars, bars)
    if not lines:
        return ""
    rendered = [render_fraction_region(cs, bs, reference_baseline(cs))
                for cs, bs in lines]
    rendered = [r for r in rendered if r]
    if not rendered:
        return ""
    if len(rendered) == 1:
        return rendered[0]
    aligned = []
    for line in rendered:
        # align the lines on their first relation, as the source does
        aligned.append(re.sub(r"^(.*?)(?<![<>=!\\])(=|\\le|\\ge|\\approx|\\equiv|\\propto|\\neq)(?!=)",
                              r"\1&\2", line, count=1))
    return "\\begin{aligned}\n" + " \\\\\n".join(aligned) + "\n\\end{aligned}"
