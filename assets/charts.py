#!/usr/bin/env python3
"""Draws the README's two small charts as light and dark SVGs.

refresh.py calls write() with the live numbers, so run that one:  python3 assets/refresh.py
WORK below holds the closed-source numbers, typed by hand. Colours are checked for contrast
and colour-blind separation on GitHub's light (#ffffff) and dark (#0d1117) backgrounds.
Keep the order of the series colours as it is (teal, blue, amber, plum).
"""
from pathlib import Path

HERE = Path(__file__).parent

# Work tiles: (value, label, context). The first tile (merged PRs) comes from refresh.py.
WORK = [
    ("12+", "subscription apps shipped", "Kaymatech, five platforms"),
    ("5–6%", "premium conversion", "across those apps"),
    ("5 → 1", "older apps replaced by SyncIT", "Halma India"),
    ("30–35%", "faster SyncIT", "after a schema & query rework"),
    ("~99%", "less manual production work", "from a settings tool I pitched"),
]
WORK_ALT = (
    "12+ subscription apps shipped at Kaymatech on five platforms, with 5 to 6% premium conversion. "
    "5 older apps replaced by SyncIT at Halma India. SyncIT 30 to 35% faster after a schema and query "
    "rework. About 99% less manual production work from a settings tool I pitched."
)

SPLIT_TITLE = "Merged upstream PRs, by language"
SERIES = 4  # colours per theme; refresh.py folds anything past this into "Other"

THEMES = {
    "light": dict(
        tile="#f6f8fa", border="#d1d9e0", ink="#1f2328", muted="#59636e",
        accent="#008A72",
        series=["#008A72", "#2D5BD0", "#B37A00", "#8E3B8A"],
        on_series=["#ffffff", "#ffffff", "#0b0b0b", "#ffffff"],
    ),
    "dark": dict(
        tile="#151b23", border="#3d444d", ink="#f0f6fc", muted="#9198a1",
        accent="#1FAE91",
        series=["#1FAE91", "#5B8DEF", "#C9902A", "#B76BB3"],
        on_series=["#0b0b0b", "#0b0b0b", "#0b0b0b", "#0b0b0b"],
    ),
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text_width(s, size):
    # Rough width for layout only; system sans averages ~0.56em per character.
    return len(s) * size * 0.56


def svg(w, h, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" font-family="{FONT}">\n'
        f"<title>{esc(label)}</title>\n{body}</svg>\n"
    )


def numbers(t, tiles):
    cols, gap, tw, th = 3, 14, 284, 116
    rows = -(-len(tiles) // cols)
    w, h = cols * tw + (cols - 1) * gap, rows * th + (rows - 1) * gap
    out = []
    for i, (value, label, context) in enumerate(tiles):
        x = (i % cols) * (tw + gap)
        y = (i // cols) * (th + gap)
        out.append(
            f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{tw - 1}" height="{th - 1}" rx="8" '
            f'fill="{t["tile"]}" stroke="{t["border"]}"/>\n'
            f'<rect x="{x + 20}" y="{y + 18}" width="20" height="3" rx="1.5" fill="{t["accent"]}"/>\n'
            f'<text x="{x + 20}" y="{y + 56}" font-size="30" font-weight="600" fill="{t["ink"]}">{esc(value)}</text>\n'
            f'<text x="{x + 20}" y="{y + 81}" font-size="14" font-weight="500" fill="{t["ink"]}">{esc(label)}</text>\n'
            f'<text x="{x + 20}" y="{y + 100}" font-size="12.5" fill="{t["muted"]}">{esc(context)}</text>\n'
        )
    alt = "; ".join(f"{v} {l} ({c})" for v, l, c in tiles)
    return svg(w, h, alt, "".join(out))


def split(t, parts):
    w, bar_y, bar_h, gap = 880, 34, 28, 2
    total = sum(n for _, n in parts)
    usable = w - gap * (len(parts) - 1)
    out = [
        f'<text x="0" y="18" font-size="14" font-weight="600" fill="{t["ink"]}">'
        f'{esc(SPLIT_TITLE)}</text>\n'
        f'<text x="{w}" y="18" font-size="13" text-anchor="end" fill="{t["muted"]}">{total} in total</text>\n'
    ]
    x = 0.0
    legend_bits = []
    for i, (name, n) in enumerate(parts):
        bw = usable * n / total
        out.append(
            f'<rect x="{x:.1f}" y="{bar_y}" width="{bw:.1f}" height="{bar_h}" rx="4" fill="{t["series"][i]}"/>\n'
        )
        label = str(n)
        lw = text_width(label, 13)
        if bw >= lw + 12:
            pad = min(10, (bw - lw) / 2)
            out.append(
                f'<text x="{x + pad:.1f}" y="{bar_y + 19}" font-size="13" font-weight="600" '
                f'fill="{t["on_series"][i]}">{label}</text>\n'
            )
            legend_bits.append((name, None))
        else:
            legend_bits.append((name, label))
        x += bw + gap
    lx, ly = 0.0, bar_y + bar_h + 26
    for i, (name, extra) in enumerate(legend_bits):
        text = name if extra is None else f"{name} ({extra})"
        out.append(
            f'<rect x="{lx:.1f}" y="{ly - 10}" width="10" height="10" rx="2" fill="{t["series"][i]}"/>\n'
            f'<text x="{lx + 16:.1f}" y="{ly}" font-size="13" fill="{t["muted"]}">{esc(text)}</text>\n'
        )
        lx += 16 + text_width(text, 13) * 0.92 + 22
    alt = f"{SPLIT_TITLE}: " + ", ".join(f"{name} {n}" for name, n in parts) + f" ({total} in total)"
    return svg(w, ly + 6, alt, "".join(out))


def write(tiles, parts):
    """Writes both charts in both themes. Returns True if any file changed."""
    changed = False
    for mode, t in THEMES.items():
        for name, content in ((f"numbers-{mode}.svg", numbers(t, tiles)), (f"oss-{mode}.svg", split(t, parts))):
            path = HERE / name
            if not path.exists() or path.read_text() != content:
                path.write_text(content)
                changed = True
    return changed
