"""Draw the medal distinctions and the four-entry 2026 ship log.

[INPUT]: Uses editorial award descriptions and hackathon entries.
[OUTPUT]: Writes hackathons-card.svg in the profile directory.
[POS]: The profile-art workflow runs this standalone generator.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from pathlib import Path


SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="860" height="294" viewBox="0 0 860 294" role="img" aria-label="Honors &amp; Ship Log: 2026 highlights" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Honors &amp; Ship Log: 2026 highlights</title>
  <desc>Two project distinctions and four entries from the 2026 ship log.</desc>
  <style>
    text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; fill: #f3f4f6; }
    .heading { font-size: 22px; font-weight: 650; }
    .mono { font-family: 'SF Mono', Consolas, 'Liberation Mono', monospace; }
    .rank { fill: #f2ce92; font-size: 10px; font-weight: bold; letter-spacing: .65px; }
    .award { font-size: 27px; font-weight: 650; letter-spacing: -.7px; }
    .body { fill: #c9ced6; font-size: 13px; }
    .meta { fill: #abb3c0; font-size: 9px; letter-spacing: .45px; }
    .event { font-size: 14px; font-weight: 650; }
    .detail { fill: #c9ced6; font-size: 12px; }
  </style>
  <rect x=".5" y=".5" width="859" height="293" rx="8" fill="#101318" stroke="#363d49"/>
  <path d="M24 46.5H836 M24 173.5H836 M24 232.5H414 M446 232.5H836 M430 62V159 M430 187V276" fill="none" stroke="#343b46"/>
  <text class="heading" x="24" y="33">Honors &amp; Ship Log</text>
  <text class="mono" x="836" y="29" text-anchor="end" fill="#f3f4f6" font-size="11">SELECTED HONORS · 2026</text>
  <g transform="translate(26 60)" aria-hidden="true">
    <path d="m2 0 5 8 5-8m-1 0 5 8 5-8" fill="none" stroke="#a6afbb" stroke-width="1.4"/>
    <path d="m11.5 6 6 4.5-2.3 7.1H7.8l-2.3-7.1z" fill="#f2ce92"/>
    <path d="m11.5 9 2.7 2-.9 3.2H9.7l-.9-3.2z" fill="#504539"/>
  </g>
  <text class="rank mono" x="56" y="73">JOINT WINNER · FUSIONIX '26</text>
  <text class="award" x="24" y="106">Credow</text>
  <text class="body" x="24" y="127">On-chain corporate credit claimed via x402 payments;</text>
  <text class="body" x="24" y="145">unspent balances earn yield in an Algorand vault.</text>
  <text class="meta mono" x="24" y="163">ALGORAND · VERIFIED WIN</text>
  <g transform="translate(446 60)" aria-hidden="true">
    <path d="m2 0 5 8 5-8m-1 0 5 8 5-8" fill="none" stroke="#a6afbb" stroke-width="1.4"/>
    <path d="m11.5 6 6 4.5-2.3 7.1H7.8l-2.3-7.1z" fill="none" stroke="#f2ce92" stroke-width="1.6"/>
  </g>
  <text class="rank mono" x="477" y="73">REGIONAL FINALIST · DEEPMIND × CLOUD '26</text>
  <text class="award" x="446" y="106">DrishtiNet</text>
  <text class="body" x="446" y="127">Selected from 10 City Buildathons to pitch an</text>
  <text class="body" x="446" y="145">attack-path graph security engine to VC showcases.</text>
  <text class="meta mono" x="446" y="163">NOV 28, 2026 · FINALS</text>
  <text class="event" x="24" y="198">Innofusion 3.0</text>
  <text class="meta mono" x="414" y="198" text-anchor="end">CYBERSECURITY</text>
  <text class="detail" x="24" y="218">DrishtiNet graphs network attack paths by dollar impact</text>
  <text class="event" x="446" y="198">Bharatiya Antariksh '26</text>
  <text class="meta mono" x="836" y="198" text-anchor="end">ISRO SPACE TECH</text>
  <text class="detail" x="446" y="218">National space technology hackathon submission &amp; verified cert</text>
  <text class="event" x="24" y="257">AKI HACKS × Hacktoberfest '26</text>
  <text class="meta mono" x="414" y="257" text-anchor="end">MLH · DEV</text>
  <text class="detail" x="24" y="277">Diversion 2K27 community hackathon in Kolkata (Oct 31, 2026)</text>
  <text class="event" x="446" y="257">Social Winter of Code</text>
  <text class="meta mono" x="836" y="257" text-anchor="end">OPEN SOURCE + SHIP LOG</text>
  <text class="detail" x="446" y="277">Social Winter of Code Season 7 · Citadel, HackTropica &amp; more</text>
</svg>
"""


def main() -> None:
    output = Path(__file__).resolve().parent.parent / "hackathons-card.svg"
    output.write_text(SVG, encoding="utf-8")
    print(f"wrote {output.name} (860x294)")


if __name__ == "__main__":
    main()
