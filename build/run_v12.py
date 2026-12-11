#!/usr/bin/env python3
"""v1.2 总装：SC 换全量母版重出，全部地区加等宽数字 / 修 halt。

用法: python3 run_v12.py serif SC | serif TC | serif JP | sans SC | sans TC | sans JP | sans KR
"""
import os, sys, time, shutil
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import build_v12 as V
import build_vf as B

OUT = "fonts_v12"
FULL = {
    "serif": {"SC": "vf_full/NotoSerifCJKsc-VF.ttf", "TC": "vf/NotoSerifTC-VF.ttf", "JP": "vf/NotoSerifJP-VF.ttf"},
    "sans": {"SC": "vf_full/NotoSansCJKsc-VF.ttf", "TC": "vf/NotoSansTC-VF.ttf", "JP": "vf/NotoSansJP-VF.ttf", "KR": "vf/NotoSansKR-VF.ttf"},
}
SERIF = {
    "SC": ("Zhensong Serif", "枕宋", "Noto Serif CJK SC"),
    "TC": ("Zhensong Serif TC", "枕宋 TC", "Noto Serif CJK TC"),
    "JP": ("Zhensong Serif JP", "枕宋 JP", "Noto Serif CJK JP"),
}
SANS = {
    "SC": ("Zhaohei Sans SC", "昭黑 SC", "Noto Sans CJK SC"),
    "TC": ("Zhaohei Sans TC", "昭黑 TC", "Noto Sans CJK TC"),
    "JP": ("Zhaohei Sans JP", "昭黑 JP", "Noto Sans CJK JP"),
    "KR": ("Zhaohei Sans KR", "昭黑 KR", "Noto Sans CJK KR"),
}
SERIF_W = [(400, "Regular", 0), (500, "Medium", 100), (700, "Bold", 80)]
SANS_W = [(400, "Regular"), (700, "Bold"), (900, "Black")]


def metrics(font, gap):
    font["hhea"].ascent, font["hhea"].descent, font["hhea"].lineGap = 880, -240, gap
    os2 = font["OS/2"]
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = 880, -240, gap
    os2.usWinAscent, os2.usWinDescent = 880, 240
    os2.version = 4
    os2.fsSelection |= 1 << 7
    os2.achVendID = "NONE"


def names(font, fam, cn, style, ps, notice, lic, weight, rev=1.2):
    for nid, val in ((1, fam), (2, style), (3, f"{fam};{style};v1.2"),
                     (4, f"{fam} {style}"), (6, ps), (16, fam), (17, style)):
        font["name"].setName(val, nid, 3, 1, 0x409)
    for nid, val in ((1, cn), (4, f"{cn} {style}"), (16, cn)):
        font["name"].setName(val, nid, 3, 1, 0x804)
    font["name"].setName(notice, 0, 3, 1, 0x409)
    font["name"].setName(lic, 13, 3, 1, 0x409)
    font["name"].setName("https://openfontlicense.org", 14, 3, 1, 0x409)
    font["name"].setName(ps, 8, 3, 1, 0x409)
    font["OS/2"].usWeightClass = weight
    font["head"].macStyle = 1 if style == "Bold" else 0
    sel = font["OS/2"].fsSelection & ~0x41
    font["OS/2"].fsSelection = sel | (0x20 if style == "Bold" else 0x40)
    font["head"].fontRevision = rev


def strip_var(font):
    for t in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar"):
        if t in font:
            del font[t]


NOTICE_SERIF = ("Copyright 2017-2024 Adobe (http://www.adobe.com/); copyright Google Inc. "
                "Derivative of Noto Serif CJK {r}, renamed to {fam}, modified (vertical metrics, "
                "screen grade on Medium and Bold, tabular figures, gasp table). "
                "Distributed under SIL OFL 1.1. The trademark 'Noto' is not used.")
NOTICE_SANS = ("Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'; "
               "copyright Google Inc. Derivative of Noto Sans CJK {r}, renamed to {fam}, modified "
               "(half-width CJK punctuation, vertical metrics, gasp table). Distributed under SIL OFL 1.1. "
               "The reserved names 'Source' and 'Noto' are not used.")
LIC = ('This Font Software is licensed under the SIL Open Font License, Version 1.1. '
       'Distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND. '
       'Derivative work; distributed under OFL 1.1 only.')


def save(font, path):
    font.save(path)
    print(f"  {path}  {os.path.getsize(path):,} B", flush=True)


def build_serif(region):
    fam, cn, src_name = SERIF[region]
    notice = NOTICE_SERIF.format(r=region, fam=fam)
    os.makedirs(OUT, exist_ok=True)
    if region != "SC":
        for w, style, grade in SERIF_W:
            src = f"fonts_v11/ZhenSong-{region}-{style}.ttf"
            f = TTFont(src)
            n = V.tabular_digits(f)
            V.set_meta(f, fam, cn, style, f"ZhenSong{region}-{style}", notice, LIC, weight=w)
            V.strip_var(f)
            save(f, f"{OUT}/ZhenSong-{region}-{style}.ttf")
            print(f"    tabular {n}", flush=True)
        return
    for w, style, grade in SERIF_W:
        t0 = time.time()
        f = TTFont(FULL["serif"][region])
        f = instantiateVariableFont(f, {"wght": float(w + grade)})
        import gc; gc.collect()
        metrics(f, 500)
        V.set_gasp(f)
        n = V.tabular_digits(f)
        V.set_meta(f, fam, cn, style, f"ZhenSong{region}-{style}", notice, LIC, weight=w)
        V.strip_var(f)
        save(f, f"{OUT}/ZhenSong-{region}-{style}.ttf")
        print(f"    tabular {n}  {time.time()-t0:.0f}s", flush=True)


def build_sans(region):
    fam, cn, src_name = SANS[region]
    notice = NOTICE_SANS.format(r=region, fam=fam)
    os.makedirs(OUT, exist_ok=True)
    if region != "SC":
        for w, style in SANS_W:
            src = f"fonts_v11/ZhaoHei-{region}-{style}.ttf"
            f = TTFont(src)
            n = V.bake_punct_ext(f, 500)
            k = V.remove_feature(f, "GPOS", "halt") + V.remove_feature(f, "GPOS", "palt")
            V.set_meta(f, fam, cn, style, f"ZhaoHei{region}-{style}", notice, LIC, weight=w)
            V.strip_var(f)
            save(f, f"{OUT}/ZhaoHei-{region}-{style}.ttf")
            print(f"    baked {n}  dropped {k}", flush=True)
        return
    for w, style in SANS_W:
        t0 = time.time()
        f = TTFont(FULL["sans"][region])
        V.bake_punct_ext(f, 500)
        f = instantiateVariableFont(f, {"wght": float(w)})
        metrics(f, 0)
        V.set_gasp(f)
        k = V.remove_feature(f, "GPOS", "halt") + V.remove_feature(f, "GPOS", "palt")
        V.set_meta(f, fam, cn, style, f"ZhaoHei{region}-{style}", notice, LIC, weight=w)
        V.strip_var(f)
        save(f, f"{OUT}/ZhaoHei-{region}-{style}.ttf")
        print(f"    dropped {k}  {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    kind, region = sys.argv[1], sys.argv[2]
    (build_serif if kind == "serif" else build_sans)(region)
