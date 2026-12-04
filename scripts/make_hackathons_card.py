"""Generate the 2-Tier Editorial Honors & Ship Log plate (hackathons-card.svg).

Replaces stacked bordered pill badges with an asymmetric podium for top
distinctions (FusioniX '26 Joint Winner + DeepMind x Cloud '26 Regional Finalist)
over a clean 2x2 architectural credentials ledger.

    python scripts/make_hackathons_card.py
"""

import os
from html import escape

from theme import P, MONO, SANS, open_svg, close_svg, chassis_rect, plate_header

W = 860


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)

    bar_h = 34
    height = 294

    parts = [open_svg(W, height, "Honors & Ship Log: 17x Hackathons in 2026")]
    parts.append(chassis_rect(W, height, rx=6))
    parts.append(plate_header(W, "HONORS & SHIP LOG", "17x SHIPPED IN 2026", h=bar_h))

    # Tier 1: Flagship Distinction Podium (two 398px bays side-by-side)
    podiums = [
        (
            22, P("champ_lo"), P("champ_bg"), P("champagne"),
            "JOINT WINNER  ·  FUSIONIX '26",
            "Credow",
            "On-chain corporate credit claimed via x402 payments; unspent balances earn yield in an Algorand vault.",
            "ALGORAND  ·  VERIFIED WIN",
        ),
        (
            440, P("garnet_lo"), P("garnet_bg"), P("garnet_hi"),
            "REGIONAL FINALIST  ·  DEEPMIND × CLOUD '26",
            "DrishtiNet",
            "Selected from 10 City Buildathons to pitch an attack-path graph security engine to VC showcases.",
            "NOV 28, 2026  ·  FINALS",
        ),
    ]
    py, pw, ph = 48, 398, 114
    for px, border_c, top_bg, acc_c, kicker, title, desc, foot in podiums:
        parts.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="4" fill="{P("surface")}" stroke="{border_c}" stroke-width="1"/>')
        # Subtle recessed top distinction header rule (horizontal plate accent, never left stripe)
        parts.append(
            f'<path d="M{px + 1} {py + 4} a3 3 0 0 1 3-3 h{pw - 8} a3 3 0 0 1 3 3 v22 h-{pw - 2} z" fill="{top_bg}"/>'
            f'<line x1="{px + 1}" y1="{py + 26}" x2="{px + pw - 1}" y2="{py + 26}" stroke="{border_c}" stroke-width="0.8"/>'
            f'<text x="{px + 14}" y="{py + 17.5}" font-family="{MONO}" font-size="9.2" font-weight="700" '
            f'letter-spacing="0.6" fill="{acc_c}">{escape(kicker)}</text>'
            f'<text x="{px + 14}" y="{py + 52}" font-family="{SANS}" font-size="18.5" font-weight="700" '
            f'fill="{P("ink")}">{escape(title)}</text>'
        )
        # Clean 2-line wrap
        words = desc.split()
        mid = len(words) // 2 + 1
        line1 = " ".join(words[:mid])
        line2 = " ".join(words[mid:])
        # Safe width check for crisp alignment (~54 chars per line)
        if len(line1) > 56:
            line1 = " ".join(words[:mid - 1])
            line2 = " ".join(words[mid - 1:])
        parts.append(
            f'<text x="{px + 14}" y="{py + 72}" font-family="{SANS}" font-size="12" fill="{P("muted")}">{escape(line1)}</text>'
            f'<text x="{px + 14}" y="{py + 88}" font-family="{SANS}" font-size="12" fill="{P("muted")}">{escape(line2)}</text>'
            f'<text x="{px + pw - 14}" y="{py + 104}" text-anchor="end" font-family="{MONO}" font-size="8.8" '
            f'letter-spacing="0.5" fill="{P("subtle")}">{escape(foot)}</text>'
        )

    # Tier 2: 2x2 Architectural Ledger (zero pill borders)
    ledger = [
        ("Innofusion 3.0", "CYBERSECURITY", P("garnet"), "DrishtiNet graphs network attack paths by dollar impact"),
        ("Bharatiya Antariksh '26", "ISRO SPACE TECH", P("steel_hi"), "National space technology hackathon submission & verified cert"),
        ("AKI HACKS × Hacktoberfest '26", "MLH · DEV", P("champagne"), "Diversion 2K27 community hackathon in Kolkata (Oct 31, 2026)"),
        ("SWOC S7 & 17x in 2026", "OPEN SOURCE + SHIP LOG", P("sage_hi"), "Social Winter of Code Season 7 · Citadel, HackTropica & more"),
    ]
    ly0 = 176
    lw = 398
    lh = 48
    for idx, (name, meta, pip_c, detail) in enumerate(ledger):
        col = idx % 2
        row = idx // 2
        lx = 22 if col == 0 else 440
        ly = ly0 + row * (lh + 8)
        parts.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
        parts.append(
            f'<rect x="{lx + 12}" y="{ly + 13}" width="5" height="5" rx="1" fill="{pip_c}"/>'
            f'<text x="{lx + 24}" y="{ly + 19}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{P("ink")}">{escape(name)}</text>'
            f'<text x="{lx + lw - 12}" y="{ly + 19}" text-anchor="end" font-family="{MONO}" font-size="8.8" '
            f'letter-spacing="0.5" fill="{P("subtle")}">{escape(meta)}</text>'
            f'<text x="{lx + 24}" y="{ly + 37}" font-family="{SANS}" font-size="11.5" fill="{P("muted")}">{escape(detail)}</text>'
        )

    parts.append(close_svg())
    out_path = os.path.join(root_dir, "hackathons-card.svg")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote hackathons-card.svg ({W}x{height})")


if __name__ == "__main__":
    main()
