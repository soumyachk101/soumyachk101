"""Draw the Credow treasury and DrishtiNet path views inside the project windows.

[INPUT]: theme supplies typography and colors. make_project_cards places a 416 x 218 window and its 44px header.
[OUTPUT]: credow and drishtinet return SVG fragments for the window body.
[POS]: These illustrations show a masked credit card and an example route. Neither reads account or network data.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from theme import MONO, SANS, P

GOLD = P("champagne")
CORAL = P("garnet_hi")


def credow() -> str:
    """Keep the account number masked and the two settlement options visible."""
    engraving = "".join(
        f'<path d="M{64 + 7 * i} 149C{183 + i * 3} 57 {83 + i * 4} 81 {164 + 5 * i}-9"/>'
        for i in range(28)
    )
    dots = "".join(
        f'<circle cx="{18 + 8 * (i % 4) + 46 * (i // 4)}" cy="112" r="2.35"/>'
        for i in range(16)
    )
    return f"""
      <defs>
        <linearGradient id="credit-metal" x2="1" y2=".84">
          <stop stop-color="#735b40"/><stop offset=".32" stop-color="#362d27"/>
          <stop offset=".68" stop-color="#19191d"/><stop offset="1" stop-color="#493827"/>
        </linearGradient>
        <linearGradient id="credit-foil" x2=".84" y2="1">
          <stop stop-color="#ffefc8"/><stop offset=".31" stop-color="#b98a53"/>
          <stop offset=".56" stop-color="#ffe6aa"/><stop offset="1" stop-color="#c69355"/>
        </linearGradient>
        <clipPath id="credit-face"><rect width="218" height="136" rx="12"/></clipPath>
      </defs>
      <g font-family="{SANS}">
        <g transform="translate(18 63)">
          <rect y="4" width="218" height="136" rx="12" fill="#05080e"/>
          <rect width="218" height="136" rx="12" fill="url(#credit-metal)" stroke="url(#credit-foil)"/>
          <g clip-path="url(#credit-face)" fill="none" stroke="url(#credit-foil)" stroke-width=".8" opacity=".6">
            {engraving}
          </g>
          <text x="15" y="33" font-size="22" font-weight="700" fill="#fff1d7" letter-spacing="-.7">Credow</text>
          <g transform="translate(17 53)">
            <rect width="34" height="26" rx="5" fill="url(#credit-foil)" stroke="#ffe39d"/>
            <path d="M0 9H10M0 17H10M24 9H34M24 17H34M9 0L12 5M25 0L22 5M9 26L12 21M25 26L22 21
                     M10 8Q10 5 13 5H21Q24 5 24 8V18Q24 21 21 21H13Q10 21 10 18Z"
                  fill="none" stroke="#73512a"/>
          </g>
          <path d="M62 62Q65 66 62 70M66 59Q71 66 66 73M70 56Q77 66 70 76"
                fill="none" stroke="{GOLD}" stroke-width="1.8" stroke-linecap="round"/>
          <g fill="#fff3d8">{dots}</g>
        </g>
        <g class="notice">
          <text x="255" y="83" font-family="{MONO}" font-size="12.5" font-weight="550"
                letter-spacing=".9" fill="{P('muted')}">QUICK ACTIONS</text>
          <rect x="254" y="97" width="144" height="43" rx="9" fill="{GOLD}"/>
          <path d="M280 109v13m-5-5 5 5 5-5M272 123v4h16v-4"
                fill="none" stroke="#362610" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
          <text x="299" y="124" font-size="16" font-weight="650" fill="#271c0f">x402 claim</text>
          <rect x="254" y="151" width="144" height="43" rx="9" fill="#1b212b" stroke="#435061"/>
          <g transform="translate(271 164)" fill="none" stroke="{GOLD}" stroke-width="1.5">
            <rect width="18" height="17" rx="3"/><circle cx="8" cy="8.5" r="4"/>
            <path d="M8 5v7M4 8.5h8M15 5v7"/>
          </g>
          <text x="299" y="178" font-size="16" font-weight="600" fill="{P('ink')}">Yield vault</text>
        </g>
      </g>
    """


def drishtinet() -> str:
    """Draw the selected route in coral over the unselected links of the graph."""
    services = (
        (61, "Gateway", "M-12-1H12V8H-12ZM-8-1V-9M8-1V-9M-7 3.5h1m4 0h1m6 0h2"),
        (208, "API", "M-6-6-12 0-6 6M6-6 12 0 6 6M2-9-2 9"),
        (355, "Database", "M-9-7a9 4 0 1 0 18 0a9 4 0 1 0-18 0V7a9 4 0 0 0 18 0V-7M-9 0a9 4 0 0 0 18 0"),
    )
    nodes = "".join(f"""
        <g transform="translate({x} 95)">
          <circle r="25" fill="#2a1f25" stroke="#824c50"/>
          <circle r="21" fill="#392329" stroke="{CORAL}" stroke-width="1.5"/>
          <path d="{path}" fill="none" stroke="#ffcec5" stroke-width="2"
                stroke-linecap="round" stroke-linejoin="round"/>
          <text y="45" fill="{P('ink')}" font-size="15" font-weight="600" text-anchor="middle">{name}</text>
        </g>
    """ for x, name, path in services)
    return f"""
      <defs>
        <pattern id="network-grid" patternUnits="userSpaceOnUse" width="12" height="12">
          <circle cx="6" cy="6" r=".9" fill="#354253"/>
        </pattern>
      </defs>
      <g font-family="{SANS}">
        <rect x="1" y="45" width="414" height="109" fill="url(#network-grid)"/>
        <g fill="none" stroke="#4d627b" stroke-width="1.4">
          <path d="M61 95C98 95 98 64 131 64S178 95 208 95S242 126 282 126S317 95 355 95"/>
          <path d="M131 64H282Q307 64 306 45M131 126H282M131 126V64M282 126V64" stroke-dasharray="3 4"/>
          <g fill="#233245" stroke="#607995">
            <circle cx="131" cy="64" r="6"/><circle cx="282" cy="126" r="6"/>
            <circle cx="131" cy="126" r="4"/><circle cx="282" cy="64" r="4"/>
          </g>
        </g>
        <path d="M61 95H355" stroke="#321f25" stroke-width="7"/>
        <path d="M61 95H355" stroke="{CORAL}" stroke-width="2"/>
        <path d="M128 89l11 6-11 6ZM275 89l11 6-11 6Z" fill="{CORAL}"/>
        {nodes}
        <path d="M1 154.5H415" stroke="#2e3c4e"/>
        <g class="notice">
          <rect x="18" y="176" width="34" height="19" rx="9.5" fill="{P('sage_hi')}"/>
          <circle cx="42" cy="185.5" r="7" fill="#0b2924"/>
          <text x="62" y="191" font-size="15" font-weight="500" fill="{P('ink')}">Redact identifiers</text>
          <rect x="248" y="166" width="150" height="38" rx="8" fill="{CORAL}"/>
          <path d="M272 177v11m-5-5 5 5 5-5M265 189v4h14v-4" fill="none"
                stroke="#36181d" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
          <text x="290" y="191" font-size="15" font-weight="650" fill="#31151a">Export report</text>
        </g>
      </g>
    """
