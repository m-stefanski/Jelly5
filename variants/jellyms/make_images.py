#!/usr/bin/env python3
# JellyMS, based on Jelly5 — Jellyfin for PS5
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Draws this variant's wordmark.png and pic0/pic1 (png and dds) in the icon's
grayscale: black, a soft light from the top right and a faint one at the left.

    python3 -m venv /tmp/dds && /tmp/dds/bin/pip install numpy etcpak pillow
    /tmp/dds/bin/python variants/jellyms/make_images.py
"""
import json
import sys
from pathlib import Path

import etcpak
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
APP = HERE.parent.parent / "app"
sys.dont_write_bytecode = True
sys.path.insert(0, str(APP / "scripts"))
from make_dds import H, W, dds_header  # noqa: E402


def wordmark():
    """880x300's layout for any width: tall letters from y 6, baseline at y 231."""
    k = 4   # drawn larger, then scaled down
    font = ImageFont.truetype(str(APP / "assets/fonts/Inter-Bold.ttf"), 297 * k)
    text, gap, x, pos = "JellyMS", -0.05 * 297 * k, 6 * k, []
    for i, ch in enumerate(text):
        pos.append(x)
        nxt = text[i:i + 2]
        x += (font.getlength(nxt) - font.getlength(nxt[1]) if len(nxt) == 2 else font.getlength(ch)) + gap
    width = (int(x - gap) // k + 8) // 2 * 2
    ramp = np.linspace(0, 1, 300 * k)[:, None]
    out = Image.new("RGBA", (width * k, 300 * k))
    for part, top, bottom in ((range(0, 5), 255, 232), (range(5, 7), 200, 96)):
        mask = Image.new("L", out.size)
        d = ImageDraw.Draw(mask)
        for i in part:
            d.text((pos[i], 231 * k), text[i], font=font, fill=255, anchor="ls")
        t = np.clip((ramp - 0.02) / 0.75, 0, 1)
        v = np.repeat((top + (bottom - top) * t).astype(np.uint8), width * k, axis=1)
        out.paste(Image.merge("RGB", [Image.fromarray(v)] * 3), (0, 0), mask)
    out.resize((width, 300), Image.LANCZOS).save(HERE / "wordmark.png", optimize=True)
    print("wordmark", width, 300)


def backdrop():
    """variant.json's backdrop, by the app's own formula (launch_backdrop), so the start is seamless."""
    conf = json.loads((HERE / "variant.json").read_text())["backdrop"]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.full((H, W), conf["base"][0], np.float32)
    for r, _, _, cx, cy, radius, k in conf["glows"]:   # gray: one channel is all three
        dx, dy = ((x + 0.5) / W - cx) * (W / H), (y + 0.5) / H - cy
        v += r * k * np.exp(-(dx * dx + dy * dy) / (radius * radius))
    v += np.random.default_rng(5).random(v.shape, dtype=np.float32) - 0.5   # dither, or the ramps band
    g = np.clip(np.round(v), 0, 255).astype(np.uint8)
    img = Image.merge("RGB", [Image.fromarray(g)] * 3)
    data = etcpak.compress_bc7(img.convert("RGBA").tobytes(), W, H)
    for n in ("pic0", "pic1"):
        (HERE / f"{n}.dds").write_bytes(dds_header(W, H, len(data)) + data)
        img.resize((1920, 1080), Image.LANCZOS).save(HERE / f"{n}.png", optimize=True)


wordmark()
backdrop()
