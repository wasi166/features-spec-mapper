#!/usr/bin/env python3
"""Token model behind the README's figures.

This is a model, not a measurement. It answers one question: if an agent would
otherwise re-read the requirement documents for every ticket, when does
building a spec map once pay for itself?

    python3 docs/token_model.py            print the scenario table
    python3 docs/token_model.py --svg      also regenerate docs/img/*.svg

Change the constants below to match your own project and rerun.
"""

import sys
from pathlib import Path

# ---- constants measured on the example in examples/parcelo ---------------
INDEX_HEADER = 365        # tokens: title and routing instructions in INDEX.md
INDEX_ROW = 78            # tokens per feature row in an index table
AREA_HEADING = 40         # tokens per area heading and table header (one-level index)
SHARED_TABLE = 140        # tokens: the shared-references table
TOP_HEADER = 395          # tokens: header of a two-level INDEX.md
AREA_ROW_BASE = 20        # tokens per area row in a two-level INDEX.md ...
AREA_ROW_PER_FEATURE = 4.5  # ... plus this much per feature listed in the row
AREA_INDEX_OVERHEAD = 75  # tokens: header of one features/<area>/_index.md
TWO_LEVEL_ABOVE = 60      # features; specmap.py switches to a two-level index

# ---- assumptions (not measured) ------------------------------------------
FEATURE_DOC = 1000        # tokens in an average feature document
FEATURES_PER_AREA = 10
BUILD_MULTIPLIER = 4      # build cost = this many full reads of the sources
                          # (read twice, write the map, validate)


def per_ticket(features):
    """Tokens of spec an agent reads for one ticket with a spec map."""
    areas = max(1, round(features / FEATURES_PER_AREA))
    if features <= TWO_LEVEL_ABOVE:
        index = INDEX_HEADER + features * INDEX_ROW + areas * AREA_HEADING + SHARED_TABLE
    else:
        top = TOP_HEADER + areas * (AREA_ROW_BASE + AREA_ROW_PER_FEATURE * FEATURES_PER_AREA) + SHARED_TABLE
        area_index = AREA_INDEX_OVERHEAD + FEATURES_PER_AREA * INDEX_ROW
        index = top + area_index
    return int(round(index + FEATURE_DOC, -1))


def scenario(source_tokens, features):
    t = per_ticket(features)
    build = BUILD_MULTIPLIER * source_tokens
    saved = source_tokens - t
    breakeven = build / saved if saved > 0 else float("inf")
    return {"sources": source_tokens, "features": features, "per_ticket": t,
            "build": build, "breakeven": breakeven,
            "reduction": 1 - t / source_tokens}


SCENARIOS = [(20_000, 20), (60_000, 50), (150_000, 120), (400_000, 300)]
CHART = (150_000, 120)
TICKETS = 50

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
THEMES = {
    "light": {"surface": "#ffffff", "text": "#191919", "muted": "#666666",
              "grid": "#e6e6e6", "map": "#257de0", "full": "#f47230"},
    "dark": {"surface": "#0d1117", "text": "#efefef", "muted": "#9c9c9c",
             "grid": "#2a2f37", "map": "#338ced", "full": "#e76624"},
}


def fmt_m(v):
    return ("%.2f" % (v / 1e6)).rstrip("0").rstrip(".") + "M"


def cumulative_svg(c):
    s = scenario(*CHART)
    W, H = 800, 440
    L, R, T, B = 64, 236, 92, 52
    pw, ph = W - L - R, H - T - B
    ymax = 8_000_000

    def X(n):
        return L + pw * n / TICKETS

    def Y(v):
        return T + ph * (1 - v / ymax)

    full_end = s["sources"] * TICKETS
    map_end = s["build"] + s["per_ticket"] * TICKETS
    be = s["breakeven"]
    be_y = s["sources"] * be
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
         'font-family="%s" role="img" aria-labelledby="t d">' % (W, H, W, H, FONT),
         '<title id="t">Cumulative tokens read over %d tickets</title>' % TICKETS,
         '<desc id="d">Modelled example. Re-reading %s tokens of requirements for every ticket reaches %s '
         'after %d tickets. A spec map costs %s to build once and then about %s tokens per ticket, '
         'reaching %s. The lines cross before ticket %d.</desc>'
         % (f"{s['sources']:,}", fmt_m(full_end), TICKETS, fmt_m(s["build"]),
            f"{s['per_ticket']:,}", fmt_m(map_end), int(be) + 1),
         '<rect width="%d" height="%d" rx="8" fill="%s"/>' % (W, H, c["surface"]),
         '<text x="%d" y="34" font-size="17" font-weight="600" fill="%s">Cumulative tokens of spec read over %d tickets</text>'
         % (L - 40, c["text"], TICKETS),
         '<text x="%d" y="56" font-size="12.5" fill="%s">Modelled example, not a measurement: %s-token requirements, %d features,</text>'
         % (L - 40, c["muted"], f"{s['sources']:,}", s["features"]),
         '<text x="%d" y="73" font-size="12.5" fill="%s">build cost assumed to be %d full reads of the requirements.</text>'
         % (L - 40, c["muted"], BUILD_MULTIPLIER)]
    for v in range(0, ymax + 1, 2_000_000):
        o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1"/>'
                 % (L, Y(v), L + pw, Y(v), c["grid"]))
        o.append('<text x="%d" y="%.1f" font-size="12" text-anchor="end" fill="%s">%s</text>'
                 % (L - 8, Y(v) + 4, c["muted"], "0" if v == 0 else "%dM" % (v // 1_000_000)))
    for n in range(0, TICKETS + 1, 10):
        o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">%d</text>'
                 % (X(n), T + ph + 18, c["muted"], n))
    o.append('<text x="%.1f" y="%d" font-size="12" text-anchor="middle" fill="%s">Tickets worked</text>'
             % (L + pw / 2, H - 12, c["muted"]))
    # series
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
             % (X(0), Y(0), X(TICKETS), Y(full_end), c["full"]))
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
             % (X(0), Y(s["build"]), X(TICKETS), Y(map_end), c["map"]))
    # end markers and direct labels (text in text ink, identity from the dot)
    for end, key, name, val in ((full_end, "full", "Re-read all requirements", fmt_m(full_end)),
                                (map_end, "map", "Spec map", fmt_m(map_end))):
        o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="%s" stroke-width="2"/>'
                 % (X(TICKETS), Y(end), c[key], c["surface"]))
        o.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="600" fill="%s">%s</text>'
                 % (X(TICKETS) + 12, Y(end) - 2, c["text"], name))
        o.append('<text x="%.1f" y="%.1f" font-size="12.5" fill="%s">%s tokens after %d tickets</text>'
                 % (X(TICKETS) + 12, Y(end) + 15, c["muted"], val, TICKETS))
    # break-even annotation
    bx, by = X(be), Y(be_y)
    ax, ay = X(13), Y(1_500_000)
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>'
             % (bx + 7, by - 4, ax - 8, ay + 2, c["muted"]))
    o.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" stroke="%s" stroke-width="2"/>'
             % (bx, by, c["surface"], c["text"]))
    o.append('<text x="%.1f" y="%.1f" font-size="13" font-weight="600" fill="%s">Pays for itself by ticket %d</text>'
             % (ax, ay, c["text"], int(be) + 1))
    o.append('<text x="%.1f" y="%.1f" font-size="12.5" fill="%s">one-off build: %s tokens</text>'
             % (ax, ay + 17, c["muted"], fmt_m(s["build"])))
    o.append("</svg>")
    return "\n".join(o)


def per_ticket_svg(c):
    s = scenario(*CHART)
    W, H = 800, 214
    L, R = 24, 150
    pw = W - L - R
    rows = (("Re-read all requirements", s["sources"], "full"),
            ("Spec map: index + one feature document", s["per_ticket"], "map"))
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
         'font-family="%s" role="img" aria-labelledby="t d">' % (W, H, W, H, FONT),
         '<title id="t">Spec tokens loaded into context for one ticket</title>',
         '<desc id="d">Modelled example. Re-reading all requirements loads %s tokens. '
         'With a spec map the agent loads about %s tokens, %.0f percent less.</desc>'
         % (f"{s['sources']:,}", f"{s['per_ticket']:,}", 100 * s["reduction"]),
         '<rect width="%d" height="%d" rx="8" fill="%s"/>' % (W, H, c["surface"]),
         '<text x="%d" y="34" font-size="17" font-weight="600" fill="%s">Spec tokens loaded into context for one ticket</text>'
         % (L, c["text"]),
         '<text x="%d" y="56" font-size="12.5" fill="%s">Same modelled example: %s-token requirements split into %d feature documents.</text>'
         % (L, c["muted"], f"{s['sources']:,}", s["features"])]
    y = 92
    for name, val, key in rows:
        w = max(3.0, pw * val / s["sources"])
        o.append('<text x="%d" y="%d" font-size="13" fill="%s">%s</text>' % (L, y, c["text"], name))
        r = min(4.0, w / 2)
        o.append('<path d="M%d %d h%.1f a%.1f %.1f 0 0 1 %.1f %.1f v%.1f a%.1f %.1f 0 0 1 -%.1f %.1f h-%.1f z" fill="%s"/>'
                 % (L, y + 9, w - r, r, r, r, r, 20 - 2 * r, r, r, r, r, w - r, c[key]))
        o.append('<text x="%.1f" y="%d" font-size="13" font-weight="600" fill="%s">%s</text>'
                 % (L + w + 10, y + 24, c["text"], f"{val:,}"))
        y += 58
    o.append("</svg>")
    return "\n".join(o)


def main():
    print("%-12s %-9s %-11s %-11s %-10s %s" % ("sources", "features", "per ticket", "reduction", "build", "break-even"))
    for src, feats in SCENARIOS:
        s = scenario(src, feats)
        print("%-12s %-9d %-11s %-11s %-10s ticket %d" % (
            f"{s['sources']:,}", feats, f"{s['per_ticket']:,}", "%.0f%%" % (100 * s["reduction"]),
            fmt_m(s["build"]), int(s["breakeven"]) + 1))
    if "--svg" in sys.argv:
        out = Path(__file__).parent / "img"
        out.mkdir(exist_ok=True)
        for theme, c in THEMES.items():
            (out / ("cumulative-tokens-%s.svg" % theme)).write_text(cumulative_svg(c) + "\n", encoding="utf-8")
            (out / ("per-ticket-tokens-%s.svg" % theme)).write_text(per_ticket_svg(c) + "\n", encoding="utf-8")
        print("wrote", out)


if __name__ == "__main__":
    main()
