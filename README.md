# 枕宋 · Zhensong Serif

给长篇阅读和低分辨率屏幕用的宋体。三种字形（简中 / 繁中 / 日文），三档字重，静态 TTF，派生自 Noto Serif CJK。

![枕宋](specimen/hero.png)

## 一句话

一本书读到第三百页，眼睛还肯不肯往下走，取决于四件事：行距、笔画对比、标点位置、栏宽。枕宋只做这四件事，顺带保证在 480p 这种烂屏上，笔画别断。

## 名字

枕是靠头的东西，宋是宋体。合起来：读久了能靠一靠的宋体。英文名走拼音 `Zhensong Serif`，图的是检索唯一；`A pillow song for long reading` 里 song 一半读作“宋”（sòng），一半是“歌”——所以是一首给长夜的摇篮曲，不是字体在唱。谐音只在汉语耳朵里成立，不懂中文的人读到的只是这句话本身。

## 1.1 改了什么

**加了繁中和日文。** 三份文件各自默认本地区字形：同一个「骨」，简中是 117 点，繁中是 131 点，日文是 110 点。`Zhensong Serif TC` / `Zhensong Serif JP` 是独立家族名，装进系统后三份可以共存。没有韩文版。

**中档和粗档加了屏幕配重。** Medium 打在 wght 600、Bold 打在 780（原本 500 / 700）。原因很直接：480p 一帧才 854×480，20px 的宋体最细的横画只有半个像素，压缩一遍就断。加 100 / 80 的配重之后，笔画重量上去了，行宽、字距、码位都没变；名字仍是 Medium / Bold，实际字重值写在 `NOTICE.md` 里。

**加了 gasp 表。** 全域强制灰度抗锯齿，老渲染器不会把字按黑白两档切。

**没动的。** 行距还是 1.62 em（typo 880 / -240 / 500），标点还是全角，字符集没删。

![字重与字形](specimen/weights.png)

## 三种字形

![繁中](specimen/tc.png)

![日文](specimen/jp.png)

## 屏幕档

同一句话，2px 黑边，先按目标分辨率渲染，再走 H.264 CRF 30 解码回来——也就是视频里的真实样子。

![清晰度](specimen/screen.png)

- 480p（854×480）：用 Medium 或 Bold，字号不低于 20px，黑边 2px。Regular 在 480p 会发飘，别用。
- 720p（1280×720）：三档都站得住。Regular 不低于 24px，Medium / Bold 不低于 20px。
- 低于 20px 时，任何宋体都会散架，这不是这一款的问题。

## 下载

Releases 里三个整包：`zhensong-sc.zip`、`zhensong-tc.zip`、`zhensong-jp.zip`，每包三档字重加 OFL。简中三档另挂了单文件；繁中、日文单文件 35 MB 一个，走整包更省事。

## 字符覆盖

| 文件 | 码位总数 | 基本区汉字 | 扩展 A | 假名 | 谚文 | 拉丁 | 西里尔 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SC | 30,928 | 20,992 | 6,592 | 189 | — | 336 | 66 |
| TC | 44,777 | 20,992 | 6,592 | 189 | 11,172 | 336 | 66 |
| JP | 44,777 | 20,992 | 6,592 | 189 | 11,172 | 336 | 66 |

繁中、日文两份按 CJK 全字符集出，码位都收，差别只在本地区默认字形。没有独立韩文版，但韩文码位在 TC / JP 里能排出来。

## 安装

Windows 双击，macOS 拖进字体册，Linux：

```bash
cp ZhenSong-*.ttf ~/.local/share/fonts/ && fc-cache -f
```

## 构建

```bash
pip install fonttools
python build/build_zs.py SC    # SC / TC / JP
```

从 Noto Serif CJK 可变字体实例化，Regular 取 400，Medium 取 600，Bold 取 780，然后烘垂直度量与 gasp。

## 许可

SIL Open Font License 1.1。上游为 Noto Serif CJK（Adobe + Google），商标 `Noto` 未使用。改动清单在 `NOTICE.md`。衍生作品仍是 OFL。

---

## English

**Zhensong Serif** is a text serif for long-form reading and low-resolution screens: Simplified Chinese, Traditional Chinese and Japanese cuts, three static weights, derived from Noto Serif CJK.

**Name.** 枕 is a pillow, 宋 is the Song serif. Together: a serif you can lean on after a long read. *A pillow song for long reading* uses song as both a near-homophone of 宋 and the English word.

**What 1.1 changed.** TC and JP cuts were added, each defaulting to its own regional glyphs — the same 骨 is a 117-point outline in SC, 131 in TC, 110 in JP. Medium and Bold are struck at wght 600 and 780 instead of 500 and 700: at 480p a 20px serif hairline is half a pixel wide and dies in the first compression pass, and +100 / +80 puts enough ink back without touching advances or codepoints. Style names stay Medium and Bold; the actual grade is recorded in `NOTICE.md`. A `gasp` table forces grayscale antialiasing everywhere.

**Screen rules.** 480p: Medium or Bold, at least 20px, 2px border; Regular is not meant for 480p. 720p: all three weights hold, Regular at least 24px, Medium and Bold at least 20px. Below 20px no serif survives.

Line height stays 1.62 em (typo 880/−240/500), punctuation stays full-width, no characters were removed.

Licensed under SIL OFL 1.1. Upstream is Noto Serif CJK; the `Noto` trademark is not used.
read. *A pillow song for long reading* uses song as both a near-homophone of 宋 and the English word.

**What 1.2 changed.** The SC cut is rebuilt from the full Noto Serif CJK SC master: 44,777 codepoints, 2,057 Extension-B characters, 65,535 glyphs, instead of the 30,928-codepoint Google Fonts subset. Figures are now tabular — 0–9 share one advance and are optically centred (570 / 590 / 610 units for Regular / Medium / Bold), so timecodes and table columns line up. Full-width punctuation stays the default; the `halt` feature is kept for anyone who wants half-width.

**What 1.1 changed.** TC and JP cuts were added, each defaulting to its own regional glyphs — the same 骨 is a 117-point outline in SC, 131 in TC, 110 in JP. Medium and Bold are struck at wght 600 and 780 instead of 500 and 700: at 480p a 20px serif hairline is half a pixel wide and dies in the first compression pass, and +100 / +80 puts enough ink back without touching advances or codepoints. Style names stay Medium and Bold; the actual grade is recorded in `NOTICE.md`. A `gasp` table forces grayscale antialiasing everywhere.

**Screen rules.** 480p: Medium or Bold, at least 20px, 2px border; Regular is not meant for 480p. 720p: all three weights hold, Regular at least 24px, Medium and Bold at least 20px. Below 20px no serif survives.

Line height stays 1.62 em (typo 880/−240/500), punctuation stays full-width, no characters were removed.

Licensed under SIL OFL 1.1. Upstream is Noto Serif CJK; the `Noto` trademark is not used.
