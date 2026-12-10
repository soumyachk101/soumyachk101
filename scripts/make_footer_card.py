"""Draw the profile footer with its branching mark and collaboration details.

[INPUT]: Uses fixed profile name, location, and collaboration text.
[OUTPUT]: Writes footer-card.svg in the profile directory.
[POS]: The profile-art workflow runs this standalone generator.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from pathlib import Path


SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="860" height="46" viewBox="0 0 860 46"
     role="img" aria-label="Soumya Chakraborty: Kolkata, India · Open for systems &amp; devtools collaboration"
     text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Soumya Chakraborty: Kolkata, India · Open for systems &amp; devtools collaboration</title>
  <rect x=".5" y=".5" width="859" height="45" rx="6" fill="#101318" stroke="#373f52"/>
  <g transform="translate(19 23)" fill="none" stroke="#f2ce92" stroke-width="1.5">
    <path d="M0 0H7L12 -5H18M7 0L12 5H18"/>
    <path d="M16 -7H20V-3H16ZM16 3H20V7H16Z" fill="#f2ce92" stroke="none"/>
  </g>
  <g font-family="'SF Mono', Menlo, Consolas, monospace" font-size="11" letter-spacing=".45">
    <text x="50" y="27" fill="#f3f4f6" font-weight="600">SOUMYA CHAKRABORTY</text>
    <text x="840" y="27" fill="#b7beca" text-anchor="end">KOLKATA, IN · UTC+5:30</text>
  </g>
  <path d="M223 14L215 32M631 14L623 32" fill="none" stroke="#535c6a"/>
  <text x="424" y="28" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif"
        fill="#f2ce92" font-size="14">Open for systems &amp; devtools collaboration</text>
</svg>
"""


def main() -> None:
    output = Path(__file__).resolve().parent.parent / "footer-card.svg"
    output.write_text(SVG, encoding="utf-8")
    print(f"wrote {output.name} (860x46)")


if __name__ == "__main__":
    main()
