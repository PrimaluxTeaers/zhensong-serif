#!/usr/bin/env python3
"""Build Zhensong Serif statics (SC / TC / JP) with a screen grade.

Grade = extra weight on top of the canonical master, applied to keep hairlines
alive at 480p. Regular stays at 400; Medium is struck at 600 and Bold at 780 so hairlines
survive 480p. The canonical names stay Medium / Bold.
"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

SRC = {
    "SC": ("src/NotoSerifSC-VF.ttf", "Zhensong Serif", "枕宋"),
    "TC": ("src/NotoSerifTC-VF.ttf", "Zhensong Serif TC", "枕宋 TC"),
    "JP": ("src/NotoSerifJP-VF.ttf", "Zhensong Serif JP", "枕宋 JP"),
}
# (canonical weight, style, grade)
WEIGHTS = [(400, "Regular", 0), (500, "Medium", 100), (700, "Bold", 80)]

NOTICE = {
    "SC": "Copyright 2017-2024 Adobe (http://www.adobe.com/); copyright Google Inc. "
          "Derivative of Noto Serif CJK SC, renamed to Zhensong Serif, modified "
          "(vertical metrics, screen grade on Medium and Bold, gasp table). "
          "Distributed under SIL OFL 1.1. The trademark 'Noto' is not used.",
    "TC": "Copyright 2017-2024 Adobe (http://www.adobe.com/); copyright Google Inc. "
          "Derivative of Noto Serif CJK TC, renamed to Zhensong Serif TC, modified "
          "(vertical metrics, screen grade on Medium and Bold, gasp table). "
          "Distributed under SIL OFL 1.1. The trademark 'Noto' is not used.",
    "JP": "Copyright 2017-2024 Adobe (http://www.adobe.com/); copyright Google Inc. "
          "Derivative of Noto Serif CJK JP, renamed to Zhensong Serif JP, modified "
          "(vertical metrics, screen grade on Medium and Bold, gasp table). "
          "Distributed under SIL OFL 1.1. The trademark 'Noto' is not used.",
}
LICENSE = ("This Font Software is licensed under the SIL Open Font License, Version 1.1. "
           "Distributed on an \"AS IS\" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND. "
           "Derivative work; distributed under OFL 1.1 only.")


def set_metrics(font, asc=880, desc=-240, gap=500):
    font["hhea"].ascent, font["hhea"].descent, font["hhea"].lineGap = asc, desc, gap
    os2 = font["OS/2"]
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = asc, desc, gap
    os2.usWinAscent, os2.usWinDescent = asc, -desc
    os2.version = 4
    os2.fsSelection |= 1 << 7
    os2.achVendID = "NONE"


def set_gasp(font):
    from fontTools.ttLib import newTable
    gasp = newTable("gasp")
    gasp.version = 1
    gasp.gaspRange = {0xFFFF: 0x000A}
    font["gasp"] = gasp   # grayscale AA + symmetric smoothing everywhere


def build(script, canonical, style, grade):
    path, family, cn = SRC[script]
    font = TTFont(path)
    if grade:
        font = instantiateVariableFont(font, {"wght": float(canonical + grade)})
    else:
        font = instantiateVariableFont(font, {"wght": float(canonical)})
    set_metrics(font)
    set_gasp(font)
    ps = f"ZhenSong{script}-{style}"
    for nid, val in ((1, family), (2, style), (3, f"{family};{style};v1.100"),
                     (4, f"{family} {style}"), (6, ps), (16, family), (17, style)):
        font["name"].setName(val, nid, 3, 1, 0x409)
        if nid in (1, 4, 16):
            font["name"].setName(cn if nid != 4 else f"{cn} {style}", nid, 3, 1, 0x804)
    font["name"].setName(NOTICE[script], 0, 3, 1, 0x409)
    font["name"].setName(LICENSE, 13, 3, 1, 0x409)
    font["name"].setName("https://openfontlicense.org", 14, 3, 1, 0x409)
    font["name"].setName(ps, 8, 3, 1, 0x409)
    font["OS/2"].usWeightClass = canonical
    font["head"].macStyle = 1 if style == "Bold" else 0
    sel = font["OS/2"].fsSelection & ~0x41
    font["OS/2"].fsSelection = sel | (0x20 if style == "Bold" else 0x40)
    font["head"].fontRevision = 1.1
    for tag in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar"):
        if tag in font:
            del font[tag]
    os.makedirs("fonts", exist_ok=True)
    out = f"fonts/ZhenSong-{script}-{style}.ttf"
    font.save(out)
    print(f"{out}  {os.path.getsize(out):,} B  (wght {canonical + grade})", flush=True)


if __name__ == "__main__":
    targets = sys.argv[1:] or list(SRC)
    for sc in targets:
        for weight, style, grade in WEIGHTS:
            build(sc, weight, style, grade)
