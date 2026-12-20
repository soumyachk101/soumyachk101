"""Embed local portfolio illustrations and the signature on the GitHub profile.

[INPUT]: assets/ holds the GitHub avatar JPEG, portfolio WebPs and outlined Instrument Serif Italic name.
[OUTPUT]: image embeds the original bytes using their detected media type. NAME fits the 560 by 100 masthead.
[POS]: The profile generators can render offline without deployed assets or custom browser fonts.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import base64
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
NAME = (ASSETS / "signature.path").read_text(encoding="ascii").strip()


def image(name, x, y, w, h, *, fit="xMidYMid meet"):
    """Identify the local artwork by its file signature before embedding it."""
    data = (ASSETS / name).read_bytes()
    if data.startswith(b"\xff\xd8\xff"):
        media_type = "image/jpeg"
    elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        media_type = "image/webp"
    else:
        raise ValueError(f"Expected JPEG or WebP artwork for {name}")
    encoded = base64.b64encode(data).decode("ascii")
    return (f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="{fit}" href="data:{media_type};base64,{encoded}"/>')
