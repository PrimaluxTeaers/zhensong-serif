#!/usr/bin/env python3
"""Build Zhensong Serif static weights from Noto Serif CJK SC variable font.

Usage:
    python build/build_zs.py

Source file (not in this repo, download from googlefonts/noto-cjk releases):
    src/NotoSerifSC-VF.ttf

Steps:
    1. Instantiate wght 400 / 500 / 700 (native master values, no interpolation).
    2. Set vertical metrics: typo 880 / -240 / 500, i.e. 1.62 em line height.
    3. Enable USE_TYPO_METRICS so Windows, macOS and Android agree.
    4. Rename, drop variable tables, save.
Full-width punctuation is left as upstream.
"""
import os

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

SRC = "src/NotoSerifSC-VF.ttf"
FAMILY = "Zhensong Serif"
CN = "枕宋"
WEIGHTS = [(400, "Regular"), (500, "Medium"), (700, "Bold")]

NOTICE = ("Copyright 2017-2024 Adobe (http://www.adobe.com/); copyright Google Inc. "
          "Derivative of Noto Serif CJK SC, renamed to Zhensong Serif, modified "
          "(vertical metrics). Distributed under SIL OFL 1.1. The trademark 'Noto' is "
          "not used.")

LICENSE = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
           "This Font Software is distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR "
           "CONDITIONS OF ANY KIND, either express or implied. Derivative work; distributed "
           "under OFL 1.1 only.")


def set_metrics(font, asc=880, desc=-240, gap=500):
    font["hhea"].ascent, font["hhea"].descent, font["hhea"].lineGap = asc, desc, gap
    os2 = font["OS/2"]
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = asc, desc, gap
    os2.usWinAscent, os2.usWinDescent = asc, -desc
    os2.version = 4
    os2.fsSelection |= 1 << 7
    os2.achVendID = "NONE"


def build(weight, style):
    font = TTFont(SRC)
    font = instantiateVariableFont(font, {"wght": float(weight)})
    set_metrics(font)
    ps = f"ZhenSongSC-{style}"
    for nid, val in ((1, FAMILY), (2, style), (3, f"{FAMILY};{style};v1.000"),
                     (4, f"{FAMILY} {style}"), (6, ps), (16, FAMILY), (17, style)):
        font["name"].setName(val, nid, 3, 1, 0x409)
        if nid in (1, 4, 16):
            font["name"].setName(CN if nid != 4 else f"{CN} {style}", nid, 3, 1, 0x804)
    font["name"].setName(NOTICE, 0, 3, 1, 0x409)
    font["name"].setName(LICENSE, 13, 3, 1, 0x409)
    font["name"].setName("https://openfontlicense.org", 14, 3, 1, 0x409)
    font["name"].setName(ps, 8, 3, 1, 0x409)
    font["OS/2"].usWeightClass = weight
    font["head"].macStyle = 1 if style == "Bold" else 0
    sel = font["OS/2"].fsSelection & ~0x41
    font["OS/2"].fsSelection = sel | (0x20 if style == "Bold" else 0x40)
    font["head"].fontRevision = 1.0
    for tag in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar"):
        if tag in font:
            del font[tag]
    os.makedirs("fonts", exist_ok=True)
    out = f"fonts/ZhenSong-SC-{style}.ttf"
    font.save(out)
    print(f"{out}  {os.path.getsize(out):,} B")


if __name__ == "__main__":
    for weight, style in WEIGHTS:
        build(weight, style)
