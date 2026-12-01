"""Generate a cinematic Studio Showcase card for the Google DeepMind x Cloud
Startup Buildathon India 2026 — Regional Finalist achievement.

Renders an 860px wide Noir studio backdrop with ambient glow, subtle tech grid,
multi-layer drop shadow, editorial metadata panel, and film-slate chrome.
"""

import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont


def load_font(path: str, size: int, weight: int | None = None, index: int = 0):
    try:
        font = ImageFont.truetype(path, size, index=index)
        if weight is not None:
            try:
                axes = font.get_variation_axes()
                values = [
                    weight if ax["name"].decode("utf-8", errors="ignore") == "Weight" else ax["default"]
                    for ax in axes
                ]
                if values:
                    font.set_variation_by_axes(values)
            except Exception:
                pass
        return font
    except Exception:
        return ImageFont.load_default()


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    w, h = size
    scale = 4
    mask = Image.new("L", (w * scale, h * scale), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle(
        [0, 0, w * scale - 1, h * scale - 1],
        radius=radius * scale,
        fill=255,
    )
    return mask.resize((w, h), Image.Resampling.LANCZOS)


def wrap_by_width(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        bbox = draw.textbbox((0, 0), candidate, font=font)
        if bbox[2] - bbox[0] <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def generate_buildathon_showcase() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    badge_path = os.path.join(root_dir, "Google_DeepMind_Buildathon_Badge.jpg")
    out_path = os.path.join(root_dir, "Google_DeepMind_Buildathon_Card.png")

    badge_raw = Image.open(badge_path).convert("RGBA")
    rw_raw, rh_raw = badge_raw.size
    # Trim the dark outer bleed just outside the card's glowing border
    badge_orig = badge_raw.crop((14, 22, rw_raw - 14, rh_raw - 26))
    bw, bh = badge_orig.size

    cw, ch = 860, 560
    canvas = Image.new("RGBA", (cw, ch), (10, 10, 15, 255))
    draw = ImageDraw.Draw(canvas)

    # 1. Base vertical noir gradient (fully opaque)
    for y in range(ch):
        t = y / ch
        r = int(14 * (1 - t) + 7 * t)
        g = int(16 * (1 - t) + 9 * t)
        b = int(23 * (1 - t) + 14 * t)
        draw.line([(0, y), (cw, y)], fill=(r, g, b, 255))

    top_bar_h = 44
    bottom_bar_h = 46

    # 2. Ambient radial glow on its own composited layer
    card_w = 336
    card_h = round(bh * (card_w / bw))
    card_x = 34
    card_y = top_bar_h + ((ch - top_bar_h - bottom_bar_h) - card_h) // 2

    glow_cx = card_x + card_w // 2
    glow_cy = card_y + card_h // 2
    glow_layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow_layer)
    for r in range(300, 0, -5):
        t = r / 300
        alpha = int(58 * (1 - t) ** 1.9)
        gr = int(34 * (1 - t) + 12 * t)
        gg = int(50 * (1 - t) + 18 * t)
        gb = int(84 * (1 - t) + 30 * t)
        glow_draw.ellipse(
            [glow_cx - r, glow_cy - int(r * 1.15), glow_cx + r, glow_cy + int(r * 1.15)],
            fill=(gr, gg, gb, alpha),
        )
    for r in range(210, 0, -5):
        t = r / 210
        alpha = int(20 * (1 - t) ** 2.0)
        glow_draw.ellipse(
            [635 - r, 155 - int(r * 0.7), 635 + r, 155 + int(r * 0.7)],
            fill=(216, 166, 63, alpha),
        )
    canvas = Image.alpha_composite(canvas, glow_layer)

    # 3. Whisper-subtle tech grid + crosshairs on dedicated alpha layer
    grid_layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    grid_draw = ImageDraw.Draw(grid_layer)
    grid_color = (48, 60, 84, 38)
    for gx in range(40, cw, 40):
        grid_draw.line([(gx, top_bar_h), (gx, ch - bottom_bar_h)], fill=grid_color, width=1)
    for gy in range(top_bar_h + 40, ch - bottom_bar_h, 40):
        grid_draw.line([(0, gy), (cw, gy)], fill=grid_color, width=1)

    cross_color = (82, 98, 128, 72)
    for cx_m, cy_m in [(20, 64), (cw - 20, 64), (20, ch - 64), (cw - 20, ch - 64)]:
        grid_draw.line([(cx_m - 6, cy_m), (cx_m + 6, cy_m)], fill=cross_color, width=1)
        grid_draw.line([(cx_m, cy_m - 6), (cx_m, cy_m + 6)], fill=cross_color, width=1)
    canvas = Image.alpha_composite(canvas, grid_layer)

    # 4. Left keyline strip (crimson -> gold -> dark gold)
    draw = ImageDraw.Draw(canvas)
    for y in range(top_bar_h + 6, ch - bottom_bar_h - 6):
        t = (y - top_bar_h) / max(1, ch - top_bar_h - bottom_bar_h)
        if t < 0.55:
            lt = t / 0.55
            kr = int(176 * (1 - lt) + 216 * lt)
            kg = int(58 * (1 - lt) + 166 * lt)
            kb = int(69 * (1 - lt) + 63 * lt)
        else:
            lt = (t - 0.55) / 0.45
            kr = int(216 * (1 - lt) + 124 * lt)
            kg = int(166 * (1 - lt) + 95 * lt)
            kb = int(63 * (1 - lt) + 36 * lt)
        draw.line([(1, y), (4, y)], fill=(kr, kg, kb, 255))

    # 5. Rounded achievement card + soft multi-layer drop shadow
    card_scaled = badge_orig.resize((card_w, card_h), Image.Resampling.LANCZOS)
    mask = rounded_mask((card_w, card_h), radius=15)
    card_scaled.putalpha(mask)

    shadow_soft = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    sm_soft = Image.new("L", (cw, ch), 0)
    sm_soft.paste(mask, (card_x, card_y + 18))
    sm_soft = sm_soft.filter(ImageFilter.GaussianBlur(radius=24))
    shadow_soft.paste(Image.new("RGBA", (cw, ch), (0, 2, 8, 200)), (0, 0), sm_soft)
    canvas = Image.alpha_composite(canvas, shadow_soft)

    shadow_contact = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    sm_contact = Image.new("L", (cw, ch), 0)
    sm_contact.paste(mask, (card_x, card_y + 6))
    sm_contact = sm_contact.filter(ImageFilter.GaussianBlur(radius=8))
    shadow_contact.paste(Image.new("RGBA", (cw, ch), (0, 0, 0, 180)), (0, 0), sm_contact)
    canvas = Image.alpha_composite(canvas, shadow_contact)

    canvas.paste(card_scaled, (card_x, card_y), card_scaled)

    # 6. Fonts
    sf_sans = "/System/Library/Fonts/SFNS.ttf"
    sf_mono = "/System/Library/Fonts/SFNSMono.ttf"
    helv_neue = "/System/Library/Fonts/HelveticaNeue.ttc"

    f_mono_title = load_font(sf_mono, 12, 500)
    f_mono_sm = load_font(sf_mono, 11, 500)
    f_mono_pill = load_font(sf_mono, 11, 700)
    f_mono_key = load_font(sf_mono, 12, 700)
    f_mono_val = load_font(sf_mono, 12, 400)
    f_h1 = load_font(sf_sans, 26, 700)
    f_h2 = load_font(sf_sans, 22, 600)
    f_body = load_font(helv_neue, 13, index=0)

    # 7. Right column: editorial Noir metadata panel
    rx = 406
    rw = cw - rx - 34

    # Eyebrow pill with vector 4-point sparkle
    pill_y = card_y + 6
    pill_text = "REGIONAL FINALIST"
    draw = ImageDraw.Draw(canvas)
    pb = draw.textbbox((0, 0), pill_text, font=f_mono_pill)
    pw = (pb[2] - pb[0]) + 36
    ph = 24

    panel_layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(panel_layer)
    pdraw.rounded_rectangle(
        [rx, pill_y, rx + pw, pill_y + ph],
        radius=6,
        fill=(28, 18, 24, 240),
        outline=(176, 58, 69, 255),
        width=1,
    )
    # 4-point gold star/diamond glyph
    sx_c, sy_c = rx + 15, pill_y + ph // 2
    pdraw.polygon(
        [(sx_c, sy_c - 5), (sx_c + 1.8, sy_c - 1.8), (sx_c + 5, sy_c), (sx_c + 1.8, sy_c + 1.8),
         (sx_c, sy_c + 5), (sx_c - 1.8, sy_c + 1.8), (sx_c - 5, sy_c), (sx_c - 1.8, sy_c - 1.8)],
        fill=(242, 212, 137, 255),
    )

    # Recessed citation card background on same composited layer
    # Compute quote position after specs
    ty = pill_y + 40
    div_y = ty + 76
    specs = [
        ("HOST", "Google DeepMind × Google Cloud"),
        ("PROJECT", "DrishtiNet · AI Startup Product"),
        ("TIER", "Regional Finalist"),
        ("COHORT", "Selected from 10 City Buildathons"),
        ("STAGE", "VC & Industry Regional Showcases"),
        ("EARNED", "Nov 28, 2026"),
    ]
    sy_end = div_y + 22 + len(specs) * 28
    quote_y = sy_end + 12
    quote_h = (card_y + card_h) - quote_y - 2

    pdraw.rounded_rectangle(
        [rx, quote_y, rx + rw, quote_y + quote_h],
        radius=8,
        fill=(18, 21, 30, 230),
        outline=(44, 50, 66, 235),
        width=1,
    )
    pdraw.rounded_rectangle(
        [rx + 1, quote_y + 9, rx + 4, quote_y + quote_h - 9],
        radius=1,
        fill=(216, 166, 63, 240),
    )
    canvas = Image.alpha_composite(canvas, panel_layer)
    draw = ImageDraw.Draw(canvas)

    draw.text((rx + 26, pill_y + 5), pill_text, fill=(242, 212, 137, 255), font=f_mono_pill)

    earned_tag = "NOV 28, 2026"
    eb = draw.textbbox((0, 0), earned_tag, font=f_mono_sm)
    draw.text((rx + rw - (eb[2] - eb[0]), pill_y + 6), earned_tag, fill=(147, 167, 196, 255), font=f_mono_sm)

    # Heading
    draw.text((rx, ty), "Google DeepMind × Cloud", fill=(236, 228, 212, 255), font=f_h1)
    draw.text((rx, ty + 34), "Startup Buildathon ", fill=(236, 228, 212, 255), font=f_h2)
    sb = draw.textbbox((0, 0), "Startup Buildathon ", font=f_h2)
    draw.text((rx + (sb[2] - sb[0]), ty + 34), "India 2026", fill=(242, 212, 137, 255), font=f_h2)

    # Gold fading hairline divider
    for x in range(rx, rx + rw):
        t = (x - rx) / rw
        alpha = int(175 * (1 - t) ** 1.35)
        r_d = int(14 + (216 - 14) * (alpha / 255))
        g_d = int(16 + (166 - 16) * (alpha / 255))
        b_d = int(22 + (63 - 22) * (alpha / 255))
        draw.point((x, div_y), fill=(r_d, g_d, b_d, 255))

    # Metadata specs table
    sy = div_y + 22
    for key, val in specs:
        draw.text((rx, sy), key, fill=(216, 166, 63, 255), font=f_mono_key)
        draw.text((rx + 74, sy), ":", fill=(106, 106, 117, 255), font=f_mono_val)
        draw.text((rx + 92, sy), val, fill=(236, 228, 212, 255), font=f_mono_val)
        sy += 28

    # Quote text wrapped precisely to box width
    quote_text = (
        "Selected from 10 City Buildathons to pitch an AI startup product "
        "to VCs and industry leaders at the Regional Showcases."
    )
    quote_lines = wrap_by_width(draw, quote_text, f_body, rw - 34)
    line_step = 20
    qy = quote_y + max(12, (quote_h - len(quote_lines) * line_step) // 2)
    for line in quote_lines:
        draw.text((rx + 18, qy), line, fill=(182, 178, 168, 255), font=f_body)
        qy += line_step

    # 8. Chrome Top Bar
    draw.rectangle([0, 0, cw, top_bar_h], fill=(18, 20, 27, 255))
    draw.line([(0, top_bar_h), (cw, top_bar_h)], fill=(45, 52, 68, 255), width=1)
    draw.line([(cw // 4, top_bar_h), (3 * cw // 4, top_bar_h)], fill=(216, 166, 63, 180), width=1)

    dot_y = top_bar_h // 2
    draw.ellipse([20, dot_y - 4, 28, dot_y + 4], fill=(216, 166, 63, 255))
    draw.ellipse([36, dot_y - 4, 44, dot_y + 4], fill=(176, 58, 69, 255))
    draw.ellipse([52, dot_y - 4, 60, dot_y + 4], fill=(107, 127, 156, 255))

    title_text = "GOOGLE DEEPMIND × CLOUD · STARTUP BUILDATHON INDIA"
    tb = draw.textbbox((0, 0), title_text, font=f_mono_title)
    draw.text(((cw - (tb[2] - tb[0])) // 2, dot_y - 7), title_text, fill=(236, 228, 212, 255), font=f_mono_title)

    # Small status dot + FINALIST
    status_text = "FINALIST"
    sb_st = draw.textbbox((0, 0), status_text, font=f_mono_title)
    st_x = cw - (sb_st[2] - sb_st[0]) - 22
    draw.ellipse([st_x - 14, dot_y - 3, st_x - 8, dot_y + 3], fill=(242, 212, 137, 255))
    draw.text((st_x, dot_y - 7), status_text, fill=(242, 212, 137, 255), font=f_mono_title)

    # 9. Chrome Bottom Bar
    bottom_y = ch - bottom_bar_h
    draw.rectangle([0, bottom_y, cw, ch], fill=(14, 16, 22, 255))
    draw.line([(0, bottom_y), (cw, bottom_y)], fill=(38, 46, 60, 255), width=1)

    draw.text((24, bottom_y + 15), "ID // @soumyachk101", fill=(154, 148, 136, 255), font=f_mono_sm)

    center_meta = "GOOGLE DEEPMIND × CLOUD · INDIA 2026"
    cb = draw.textbbox((0, 0), center_meta, font=f_mono_sm)
    draw.text(((cw - (cb[2] - cb[0])) // 2, bottom_y + 15), center_meta, fill=(216, 166, 63, 225), font=f_mono_sm)

    right_meta = "TIER: REGIONAL FINALIST"
    rb = draw.textbbox((0, 0), right_meta, font=f_mono_sm)
    draw.text((cw - (rb[2] - rb[0]) - 24, bottom_y + 15), right_meta, fill=(147, 167, 196, 255), font=f_mono_sm)

    # 10. Outer hairline frame
    draw.rounded_rectangle(
        [0.5, 0.5, cw - 1.5, ch - 1.5],
        radius=12,
        outline=(42, 54, 75, 255),
        width=1,
    )

    canvas.convert("RGB").save(out_path, "PNG", optimize=True)
    print(f"Showcase card generated at: {out_path} ({cw}x{ch})")


if __name__ == "__main__":
    generate_buildathon_showcase()
