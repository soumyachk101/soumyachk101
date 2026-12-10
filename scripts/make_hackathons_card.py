"""Draw the medal distinctions and the four-entry 2026 ship log.

[INPUT]: Uses editorial award descriptions and hackathon entries.
[OUTPUT]: Writes hackathons-card.svg in the profile directory.
[POS]: The profile-art workflow runs this standalone generator.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from pathlib import Path


SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="860" height="294" viewBox="0 0 860 294" role="img" aria-label="Honors &amp; Ship Log: 2026 highlights" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Honors &amp; Ship Log: 2026 highlights</title>
  <desc>Credow was a FusioniX joint winner. At the Google DeepMind × Google Cloud Startup Buildathon ’26, DrishtiNet was one of 10 teams shortlisted from 22,000+ teams across eastern India.</desc>
  <style>
    text { font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: #f3f4f6; }
    .heading { font-size: 22px; font-weight: 650; }
    .mono { font-family: 'SF Mono', ui-monospace, 'Cascadia Mono', Menlo, Consolas, monospace; }
    .issuer { fill: #e0cfb4; font-size: 10px; font-weight: 600; letter-spacing: .6px; }
    .award { font-family: Georgia, 'Times New Roman', serif; fill: #efe3cf; font-size: 26px; }
    .body { font-size: 13px; }
    .meta { fill: #a1a9b8; font-size: 10px; letter-spacing: .3px; }
    .event { font-size: 14px; font-weight: 650; }
    .detail { fill: #a1a9b8; font-size: 12.5px; }
  </style>
  <rect x=".5" y=".5" width="859" height="293" rx="6" fill="#0c0e12" stroke="#373f52"/>
  <path d="M12 48H848V172H12Z" fill="#151820"/>
  <path d="M24 46.5H836 M24 173.5H836 M24 232.5H414 M446 232.5H836" fill="none" stroke="#373f52"/>
  <path d="M24 50.5H836 M24 169.5H836" stroke="#e0cfb4" opacity=".29"/>
  <text class="heading" x="24" y="33">Honors &amp; Ship Log</text>
  <text class="meta mono" x="836" y="30" text-anchor="end">2026</text>
  <g transform="translate(66 101)" aria-hidden="true" fill="none" stroke="#e0cfb4" stroke-linejoin="round">
    <path d="m-17 18-6 30 11-6 7 7 7-28m6-3 11 30 4-10 10 2-13-29" fill="#151820"/>
    <path d="m-12 24-4 15m29-16 6 14" opacity=".55"/>
    <circle r="29" fill="#0c0e12"/>
    <circle r="25.5" stroke-dasharray="1 3"/>
    <circle r="22"/>
    <path d="M0-18 6-5 16 0 6 5 0 18-6 5-16 0-6-5Z"/>
    <path d="M0-18 0 0-6-5ZM16 0 0 0 6 5ZM0 18 0 0-6 5Z" fill="#e0cfb4" stroke="none"/>
  </g>
  <g transform="translate(118 0)">
    <text class="issuer mono" y="72">FUSIONIX ’26 · ALGORAND TRACK</text>
    <text class="award" y="103">Joint Winner</text>
    <text class="body" y="127">Credow lets teams claim corporate credit on-chain</text>
    <text class="body" y="146">via x402. Unspent balances earn yield in a vault.</text>
  </g>
  <g transform="translate(451 0)">
    <text class="issuer mono" y="72">GOOGLE DEEPMIND × GOOGLE CLOUD STARTUP BUILDATHON ’26</text>
    <text class="award" y="103">Regional Finalist</text>
    <text class="body" y="127">DrishtiNet · Attack-path graph security engine</text>
    <text class="body" y="146">VC pitch showcase · Nov 28, 2026</text>
    <text class="meta mono" y="162">1 OF 10 SHORTLISTED · 22,000+ TEAMS ACROSS EASTERN INDIA</text>
  </g>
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
