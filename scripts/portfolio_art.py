"""Embed local portfolio illustrations and the signature on the GitHub profile.

[INPUT]: assets/ holds the original portfolio WebPs and the outlined Instrument Serif Italic name.
[OUTPUT]: image returns an inline image tag. NAME fits the hand-set 560 by 100 masthead.
[POS]: The profile generators can render offline without deployed assets or custom browser fonts.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import base64
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
NAME = (ASSETS / "signature.path").read_text(encoding="ascii").strip()


def image(name, x, y, w, h, *, fit="xMidYMid meet"):
    """Embed unchanged WebP bytes so the image remains portable behind GitHub's proxy."""
    data = (ASSETS / name).read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError(f"Expected WebP artwork for {name}")
    encoded = base64.b64encode(data).decode("ascii")
    return (f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="{fit}" href="data:image/webp;base64,{encoded}"/>')
