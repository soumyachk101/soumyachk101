"""Draw Rasmancha and the palm trees within the hometown photograph.

[INPUT]: make_info_card supplies a 240 by 160 postcard frame.
[OUTPUT]: blocks defines the brickwork and light. landscape draws the two arch galleries.
[POS]: The profile intro nests this small illustration inside the portfolio's paper photograph.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

INK = "#272931"
SHADOW = "#6e2d20"
BRICK = "#af4120"
CLAY = "#d46939"
OCHRE = "#f8b667"
ORANGE = "#eb8f4e"
TEAL = "#40832f"
FOREST = "#1a5b2f"


# --- Brick relief and the alternating shadows at the gallery entrances --------

def blocks():
    return f"""
      <pattern id="walls" patternUnits="userSpaceOnUse" width="34" height="13">
        <path d="M0 0H34M0 6.5H34M14 0v6M30 6v7" stroke="#ffbd6e" stroke-width=".8" opacity=".5"/>
        <path d="M2 2h9m6 6h11M25 3h6M3 11h7" stroke="{SHADOW}" stroke-width="1" opacity=".35"/>
      </pattern>
      <pattern id="scratches" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
        <path d="M1 0v4" stroke="{INK}" stroke-width="1.25"/>
      </pattern>
      <pattern id="relief" width="15" height="19" patternUnits="userSpaceOnUse">
        <path d="M1 19V9Q1 4 7.5 2Q14 4 14 9V19" fill="none" stroke="{SHADOW}" stroke-width="1.4"/>
        <path d="M3 19V9Q3 5 8 4" fill="none" stroke="{OCHRE}" stroke-width=".8"/>
      </pattern>
      <g id="bay">
        <path d="M2 46V25Q2 14 13 9Q24 14 24 25V46" fill="{SHADOW}" stroke="#f5a557" stroke-width="1.5"/>
        <path d="M4 46V24Q4 15 13 11Q22 15 22 24V46" fill="{INK}"/>
        <path d="M4 24Q5 15 13 11Q21 14 22 24V46H18V24Q18 18 12 15Q7 17 4 24" fill="#541f19"/>
        <path d="M7 45V38Q7 34 9 32Q12 34 12 38V45Z" fill="#f2a254" opacity=".43"/>
        <path d="M7 45V38Q7 35 9 34V45Z" fill="{OCHRE}"/>
        <path d="M0 21H5V25H3L5.4 44H0ZM26 21H21V25H23L21 44H26Z" fill="currentColor"/>
        <path d="M0 21H5V23H0M0 24H4M0 42H6M26 21H21V23H26M26 24H22M26 42H20"
              fill="none" stroke="{SHADOW}" stroke-width="1.3"/>
        <path d="M2 24V42M0 26H3M0 43H6M21 22H26M21 43H26" stroke="{OCHRE}" stroke-width=".9"/>
        <path d="M3 20Q5 12 13 9Q21 12 23 20" stroke="{SHADOW}" stroke-width="2" stroke-dasharray="1 2" fill="none"/>
        <path d="M3 10l2-2 2 2-2 2Zm16 0 2-2 2 2-2 2Z" fill="{OCHRE}"/>
      </g>
      <g id="chala">
        <path d="M0-2Q4-18 26-22Q46-22 53-7V0H0" fill="{BRICK}" stroke="{SHADOW}"/>
        <path d="M0-2Q2-19 23-22Q42-23 53-7Q27-18 0-2Z" fill="{OCHRE}"/>
        <path d="M0-2Q17-21 52-7L52 0Z" fill="{CLAY}"/>
        <path d="M0-1Q19-18 52-6" stroke="{SHADOW}" stroke-width="2.5" fill="none"/>
        <path d="M6-4Q24-16 51-5" stroke="#ffe6c5" stroke-width="1" stroke-dasharray="2 2" fill="none"/>
        <path d="M1 0Q18-19 52-6V0Z" fill="url(#walls)"/>
      </g>
      <g id="frond">
        <path d="M0 0Q42-33 75 6L62-2L66 6L54-5L56 1L45-7L43 0L37-5L35-1L32-6L27-1L24-5L18 1L18-4L10 2L12-3Z"/>
        <path d="M5-2Q41-21 67-1Q43-18 5-2Z" fill="#d4ee78"/>
      </g>
    """


def pyramid():
    """Stepped courses converge on a flat top above the two visible faces."""
    courses = []
    for i in range(19):
        y, left, ridge, right = 86+4*i, 616-7*i, 634+4*i, 637+8*i
        courses.append(
            f'<path d="M{left} {y}L{ridge} {y-i*.25:.1f}V{y+9}H{left}Z" fill="{BRICK}"/>'
            f'<path d="M{left} {y}L{ridge} {y-i*.25:.1f}" stroke="{OCHRE}" stroke-width="1.5"/>'
            f'<path d="M{ridge} {y-i*.25:.1f}L{right} {y+1}V{y+12}H{ridge}Z" fill="{SHADOW}"/>'
            f'<path d="M{ridge} {y-i*.25:.1f}L{right} {y+1}" stroke="{INK}" stroke-width="1.7"/>'
        )
    return f"""
      <path d="M615 86Q624 81 633 86Z" fill="{BRICK}"/>
      {''.join(courses)}
      <path d="M618 87L484 165H705L632 87Z" fill="url(#walls)" opacity=".7"/>
      <path d="M632 87L705 165H781Z" fill="url(#scratches)" opacity=".56"/>
    """


def gallery(shaded=False):
    """Ten arches sit below four double-bay roofs and two narrower end roofs."""
    bays = "".join(f'<use href="#bay" x="{i*26}"/>' for i in range(10))
    huts = "".join(
        f'<use href="#chala" transform="translate({x} 0) scale({width} 1)"/>'
        for x, width in ((0,.5),(26,1),(78,1),(130,1),(182,1),(234,.5))
    )
    face = "matrix(.44 .13 0 1 725 149)" if shaded else "matrix(1 -.05 0 1 465 162)"
    return f"""
      <g transform="{face}" color="{ORANGE}">
        {huts}
        <path d="M0 0H260V48H0Z" fill="{ORANGE}"/>
        <path d="M0 0H260V48H0Z" fill="url(#walls)"/>
        {bays}
        <path d="M-3-1H263M0 4H260M0 46H260" stroke="{SHADOW}" stroke-width="3"/>
        <path d="M-2 1H262M0 44H260" stroke="#ffc374" stroke-width="1.6"/>
        <rect x="-2" y="47" width="264" height="26" fill="{BRICK}"/>
        <rect x="-2" y="50" width="264" height="20" fill="url(#walls)"/>
        <g transform="translate(0 51)"><rect width="260" height="19" fill="url(#relief)"/></g>
        <path d="M-3 47H263M0 51H260M0 70H260" stroke="{OCHRE}" stroke-width="2"/>
        <path d="M0 49H260M-3 74H263" stroke="{SHADOW}" stroke-width="2"/>
        {'<path d="M0 0Q13-40 26-8Q52-32 78-8Q104-32 130-8Q156-32 182-8Q208-32 234-8Q247-40 260-8V75H0Z" fill="#391d27" opacity=".48"/>' if shaded else ''}
      </g>
    """


def palm(x, y, scale, tilt, color):
    blades = "".join(
        f'<use href="#frond" transform="rotate({angle}) scale({sx} {sy})"/>'
        for angle, sx, sy in [(-44,.8,1),(-16,.87,.9),(16,.94,1),(53,.78,1),
                              (46,-.74,.8),(14,-.95,1),(-13,-1,1),(-43,-.79,.95)]
    )
    return f"""
      <g transform="translate({x} {y}) rotate({tilt}) scale({scale})" fill="{color}">
        <path d="M-3-1Q9 77-9 156H5Q17 93 3-1Z"/>
        <path d="M1 12Q12 94-3 152" stroke="#ffe6c5" stroke-dasharray="5 4" stroke-width="1.2" fill="none"/>
        {blades}<circle r="5"/>
      </g>
    """


def grasses():
    return "".join(
        f'<path transform="translate({400+i*13} {288-(i*7)%19}) rotate({-26+(13*i)%46})" '
        f'd="M0 10Q3-17-10-28Q-8-16 0-8Q3-34 8-30Q7-15 0-10Q11-23 16-20Q13-11 1-7Z" '
        f'fill="{FOREST if i%3 else TEAL}"/>'
        for i in range(37)
    )


def landscape():
    return f"""
      <defs>
        <linearGradient id="sky" x2="0" y2="1">
          <stop stop-color="#1383ed"/><stop offset=".6" stop-color="#9ee3ff"/><stop offset="1" stop-color="#ffffdf"/>
        </linearGradient>
        <linearGradient id="grass" x2=".4" y2="1">
          <stop stop-color="#d7e764"/><stop offset="1" stop-color="#4f9829"/>
        </linearGradient>
        <g id="cloud">
          <path d="M0 25Q8 17 15 18Q17 6 28 8Q39-8 56 6Q68 4 73 16Q90 17 100 25Z" fill="white"/>
          <path d="M7 25Q10 22 23 20Q26 16 31 17Q34 12 45 13Q57 15 65 22Q78 19 92 25Z" fill="#cbe9ff"/>
        </g>
      </defs>
      <rect width="240" height="160" fill="url(#sky)"/>
      <g transform="matrix(.5 0 0 .5 -197 0)">
        <use href="#cloud" transform="translate(386 10) scale(1.7 1.5)"/>
        <use href="#cloud" transform="translate(677 38) scale(1.7 1.4)"/>
        <use href="#cloud" transform="translate(435 68) scale(1.4 1)"/>
        <path d="M579 52q10 0 14 4 4-7 14-8-10 4-14 12-5-6-14-8
                 M559 66q8-2 13 3 2-5 10-6-6 3-10 10-5-5-13-7
                 M621 39q8-2 11 1 4-5 12-5-10 4-12 10-3-5-11-6" fill="white" class="flock"/>
        {palm(801,94,.79,-3,TEAL)}
        {palm(836,109,.76,4,FOREST)}
        {palm(436,98,.91,-8,FOREST)}
        {palm(480,145,.49,-5,TEAL)}
        <path d="M377 118Q399 104 410 149Q419 118 453 146Q463 139 480 156L733 165Q739 151 762 154
                 Q774 136 809 138Q820 116 853 125Q859 112 875 107V249H377Z" fill="#72ab36"/>
        <path d="M375 152Q396 129 402 150Q421 135 438 165Q448 137 473 169L753 158Q766 148 785 164
                 Q823 151 827 179Q855 135 875 148V247H375Z" fill="{TEAL}"/>
        <path d="M375 185Q395 144 416 187Q434 158 467 189L803 191Q852 155 884 171V247H375Z" fill="{FOREST}"/>
        <rect x="369" width="520" y="221" height="99" fill="url(#grass)"/>
        {pyramid()}
        {gallery()}
        {gallery(shaded=True)}
        <path d="M462 209H521L494 240H429Z" fill="{CLAY}" stroke="{SHADOW}"/>
        <path d="M456 213H516M450 219H511M443 225H505M435 232H499M428 239H493" stroke="#ffc779" stroke-width="2"/>
        <path d="M458 216H514M450 222H509M443 228H502M435 235H496" stroke="{BRICK}" stroke-width="2"/>
        <path d="M400 273L727 226L826 249L534 273L464 303H394Z" fill="#96ba42"/>
        <path d="M429 239H494L646 321H521Z" fill="#e6b174"/>
        <path d="M450 256H522M475 279H565M505 305H610" fill="none" stroke="#f5d195" stroke-width="2"/>
        <path d="M390 246L452 235L477 249L394 253Z M566 248L725 229L849 250L799 257L709 242L591 258Z" fill="#789d38"/>
        <path d="M384 305Q407 280 430 290Q441 270 466 300Q486 285 510 294Q542 284 576 314
                 Q600 299 642 301Q664 269 691 273Q695 251 730 264Q759 238 788 262Q815 236 837 244Q845 213 875 224V330H380Z" fill="{TEAL}"/>
        <g transform="translate(0 39)">{grasses()}</g>
      </g>
    """
