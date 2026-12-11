#!/usr/bin/env python3
"""v1.2 后处理：全量母版 + 等宽数字 + halt 半角标点（GPOS，不新增字形）。

思路：所有"改字形"都用现成轮廓搬运 / 度量平移，不重画。
- 枕宋数字：advance 统一 570，墨迹居中（真等宽，默认生效，任何渲染器都吃）。
- 枕宋 halt：25 类标点 XAdvance 压到 500 并水平归位（GPOS single pos，选开）。
- 昭黑 halt：括号引号类从 1000 压到 500（GPOS，选开；默认仍是半角那 11 类）。
"""
import io
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables.otBase import ValueRecord
from fontTools.otlLib import builder as otl

TAB_ADV = 570
HALF = 500
DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
CENTER = "、。，：；！？·"
OPEN_B = "「『《〈（【〔［｛“‘"
CLOSE_B = "」』》〉）】〕］｝”’"


def bounds(font, gname, gs=None):
    gs = gs or font.getGlyphSet()
    pen = BoundsPen(gs)
    gs[gname].draw(pen)
    return pen.bounds


def tabular_digits(font, target=None):
    """10 个数字统一字宽 + 居中，轮廓只平移不重画。target 缺省按该档最宽数字取整到 10。"""
    cm = font.getBestCmap()
    gs = font.getGlyphSet()
    glyf = font["glyf"]
    hmtx = font["hmtx"]
    if target is None:
        widths = [hmtx[cm[ord("0") + i]][0] for i in range(10) if ord("0") + i in cm]
        target = int((max(widths) + 9) // 10 * 10)
    n = 0
    for d in DIGITS:
        cp = ord("0") + DIGITS.index(d)
        if cp not in cm:
            continue
        g = cm[cp]
        b = bounds(font, g, gs)
        if not b:
            continue
        x0, _, x1, _ = b
        dx = (target - (x1 - x0)) / 2.0 - x0
        if abs(dx) > 0.01:
            pen = TTGlyphPen(None)
            gs[g].draw(TransformPen(pen, (1, 0, 0, 1, dx, 0)))
            ng = pen.glyph()
            glyf[g] = ng
            ng.recalcBounds(glyf)
        hmtx[g] = (target, glyf[g].xMin)
        n += 1
    return n


def _shift(font, g, width, kind):
    gs = font.getGlyphSet()
    b = bounds(font, g, gs)
    if not b:
        return 0, width - font["hmtx"][g][0]
    x0, _, x1, _ = b
    old = font["hmtx"][g][0]
    if kind == "right":
        dx = width - x1
    elif kind == "left":
        dx = -x0
    else:
        dx = width / 2.0 - (x0 + x1) / 2.0
    return dx, width - old


def halt_values(font, chars):
    cm = font.getBestCmap()
    vals = {}
    for ch in chars:
        cp = ord(ch)
        if cp not in cm:
            continue
        g = cm[cp]
        kind = "right" if ch in OPEN_B else ("left" if ch in CLOSE_B else "center")
        dx, da = _shift(font, g, HALF, kind)
        if abs(dx) < 0.01 and da == 0:
            continue
        vr = ValueRecord()
        vr.XPlacement = int(round(dx))
        vr.XAdvance = int(round(da))
        vals[g] = vr
    return vals


def _add_feature(table, tag, subtable, glyph_map, lookup_type):
    lk = ot.Lookup()
    lk.LookupType = lookup_type
    lk.LookupFlag = 0
    lk.SubTable = [subtable]
    lk.SubTableCount = 1
    table.LookupList.Lookup.append(lk)
    table.LookupList.LookupCount = len(table.LookupList.Lookup)
    li = table.LookupList.LookupCount - 1
    fr = ot.FeatureRecord()
    fr.FeatureTag = tag
    fr.Feature = ot.Feature()
    fr.Feature.FeatureParams = None
    fr.Feature.LookupListIndex = [li]
    fr.Feature.LookupCount = 1
    tags = [r.FeatureTag for r in table.FeatureList.FeatureRecord]
    pos = 0
    while pos < len(tags) and tags[pos] < tag:
        pos += 1
    table.FeatureList.FeatureRecord.insert(pos, fr)
    table.FeatureList.FeatureCount = len(table.FeatureList.FeatureRecord)

    def shift(ls):
        if ls:
            ls.FeatureIndex = [i + 1 if i >= pos else i for i in ls.FeatureIndex]
            ls.FeatureCount = len(ls.FeatureIndex)

    def attach(ls):
        if ls:
            ls.FeatureIndex = sorted(ls.FeatureIndex + [pos])
            ls.FeatureCount = len(ls.FeatureIndex)

    for sr in table.ScriptList.ScriptRecord:
        shift(sr.Script.DefaultLangSys)
        for lsr in (sr.Script.LangSysRecord or []):
            shift(lsr.LangSys)
    for sr in table.ScriptList.ScriptRecord:
        attach(sr.Script.DefaultLangSys)
        for lsr in (sr.Script.LangSysRecord or []):
            attach(lsr.LangSys)


def add_halt(font, chars):
    vals = halt_values(font, chars)
    if not vals:
        return 0
    gm = font.getReverseGlyphMap()
    sub = otl.buildSinglePosSubtable(vals, gm)
    _add_feature(font["GPOS"].table, "halt", sub, gm, 1)
    return len(vals)


def set_meta(font, family, cn, style, ps, notice, lic, rev=1.2, weight=400):
    for nid, val in ((1, family), (2, style), (3, f"{family};{style};v1.2"),
                     (4, f"{family} {style}"), (6, ps), (16, family), (17, style)):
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


def set_gasp(font):
    g = newTable("gasp")
    g.version = 1
    g.gaspRange = {0xFFFF: 0x000A}
    font["gasp"] = g


def strip_var(font):
    for t in ("fvar", "gvar", "avar", "HVAR", "MVAR", "STAT", "cvar"):
        if t in font:
            del font[t]


def bake_punct_ext(font, width=HALF, chars=None):
    """把括号/引号类统一压到半角（写进 hmtx + 平移轮廓，不新增字形）。"""
    chars = chars or (CENTER + OPEN_B + CLOSE_B)
    cm = font.getBestCmap()
    gs = font.getGlyphSet()
    glyf = font["glyf"]
    n = 0
    for ch in chars:
        cp = ord(ch)
        if cp not in cm:
            continue
        g = cm[cp]
        if font["hmtx"][g][0] == width:
            continue
        b = bounds(font, g, gs)
        if not b:
            continue
        x0, _, x1, _ = b
        if ch in OPEN_B:
            dx = width - x1
        elif ch in CLOSE_B:
            dx = -x0
        else:
            dx = width / 2.0 - (x0 + x1) / 2.0
        if abs(dx) > 0.01:
            pen = TTGlyphPen(None)
            gs[g].draw(TransformPen(pen, (1, 0, 0, 1, dx, 0)))
            ng = pen.glyph()
            glyf[g] = ng
            ng.recalcBounds(glyf)
        font["hmtx"][g] = (width, glyf[g].xMin)
        n += 1
    return n


def remove_feature(font, table_tag, tag):
    """删掉一个特性及其独占 lookup，保持其余特性引用正确。"""
    try:
        table = font[table_tag].table
    except KeyError:
        return 0
    recs = table.FeatureList.FeatureRecord
    dead = [i for i, r in enumerate(recs) if r.FeatureTag == tag]
    if not dead:
        return 0
    old_n = len(recs)
    dead_lk = set()
    for i in dead:
        dead_lk.update(recs[i].Feature.LookupListIndex)
    for i in sorted(dead, reverse=True):
        del recs[i]
    table.FeatureList.FeatureCount = len(recs)
    keep = [i for i in range(old_n) if i not in dead]
    remap = {o: n for n, o in enumerate(keep)}

    def fix(ls):
        if ls:
            ls.FeatureIndex = sorted(remap[i] for i in ls.FeatureIndex if i in remap)
            ls.FeatureCount = len(ls.FeatureIndex)

    for sr in table.ScriptList.ScriptRecord:
        fix(sr.Script.DefaultLangSys)
        for lsr in (sr.Script.LangSysRecord or []):
            fix(lsr.LangSys)

    used = set()
    for r in recs:
        used.update(r.Feature.LookupListIndex)
    orphans = sorted(dead_lk - used)
    if orphans:
        ll = table.LookupList
        keep_l = [i for i in range(len(ll.Lookup)) if i not in orphans]
        lmap = {o: n for n, o in enumerate(keep_l)}
        ll.Lookup = [ll.Lookup[i] for i in keep_l]
        ll.LookupCount = len(ll.Lookup)
        for r in recs:
            r.Feature.LookupListIndex = [lmap[i] for i in r.Feature.LookupListIndex]
    return len(dead)
