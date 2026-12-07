# 枕宋 · Zhensong Serif

给长篇阅读用的宋体。三档字重，静态 TTF，派生自 Noto Serif CJK。

![枕宋](specimen/hero.png)

## 一句话

一本书读到第三百页，眼睛还肯不肯往下走，取决于四件事：行距、笔画对比、标点位置、栏宽。枕宋只做这四件事。

## 名字

枕是靠头的东西，宋是宋体。合起来：读久了能靠一靠的宋体。英文名走拼音 `Zhensong Serif`，图的是检索唯一；`A pillow song for long reading` 里 song 一半读作“宋”（sòng），一半是“歌”——所以是一首给长夜的摇篮曲，不是字体在唱。谐音只在汉语耳朵里成立，不懂中文的人读到的只是这句话本身。

## 改了什么

**行距。** typo 880 / -240 / 500，行高 1.62 em。W3C《中文排版需求》给的范围是字号的 50%–100%，1.62 em 落在下沿，比字幕版的 1.12 松得多。长文里这一条比字形重要。

**标点。** 回到全角。长文里半角标点会让句子粘在一起，读三段就想停。

**字重。** 400 / 500 / 700。400 是正文，500 用来区分引文或章节小标题，700 给书名和强调。没有更细的档——300 在 20px 下会散。

**度量。** 三档共用一条基线网格，混排时不会跳。

![字重](specimen/weights.png)

## 用在哪

电子书、视觉小说正文、长篇文稿。视觉小说里就是名字用黑体、正文用枕宋，暗底不要低于 88%，正文不小于 28px（1920 宽下 30–36 字一行、最多三行）。

![视觉小说](specimen/visual-novel.png)

## 下载

Releases：`zhensong-sc.zip` 一个整包，含三档字重与 OFL；三档单文件与 OFL 也单独挂在资产里。

## 字符覆盖

| 文件 | 基本区汉字 | 扩展 A | 假名 | 拉丁 | 西里尔 | 总码位 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SC | 20,992 | 6,592 | 189 | 191 | 66 | 30,928 |

简体骨架。繁体汉字、日文汉字、韩文谚文都不在这份文件里，需要时用 Noto Serif CJK 对应地区版。

## 安装

Windows 双击，macOS 拖进字体册，Linux：

```bash
cp ZhenSong-*.ttf ~/.local/share/fonts/ && fc-cache -f
```

## 字号

正文 20px 起，电子书常用 24–34px，视觉小说 28–36px。低于 20px 收笔会发飘，那是宋体的物理限制，不是这一款的问题。

![字号](specimen/sizes.png)

## 构建

```bash
pip install fonttools
python build/build_zs.py
```

从 Noto Serif CJK 可变字体实例化 400 / 500 / 700，烘垂直度量，保留全角标点。

## 许可

SIL Open Font License 1.1。上游为 Noto Serif CJK（Adobe + Google），商标 `Noto` 未使用。改动清单在 `NOTICE.md`。衍生作品仍是 OFL。

---

## English

**Zhensong Serif** is a text serif for long-form reading: ebooks, visual novels, long manuscripts. Three static weights, derived from Noto Serif CJK.

**Name.** 枕 (zhěn) is a pillow, 宋 (sòng) is the Song serif. Together: a serif you can lean on after a long read. The Latin form is pinyin for uniqueness. In *A pillow song for long reading*, song reads both as a near-homophone of 宋 and as the English word — a lullaby for a long night, not a typeface trying to sing. The pun works only in Chinese ears; everyone else simply reads the sentence.

Whether a reader stays with a book past page three hundred depends on four things: line spacing, stroke contrast, punctuation position, column width. This family only touches those four.

Line gap is set to 500 on top of typo 880/−240, giving 1.62 em line height — the lower edge of the 50–100% range the W3C Chinese typography requirements give, and far looser than the caption family's 1.12.

Punctuation stays full-width. Half-width punctuation glues sentences together in long text; three paragraphs in, the reader stops.

Weights are 400 for body, 500 for quotations and section heads, 700 for titles and emphasis. There is no lighter cut: at 20px a 300-weight serif falls apart.

The file is a Simplified Chinese skeleton: 20,992 Hanzi of the basic block plus 6,592 of Extension A. Traditional, Japanese and Korean Hanzi and Hangul are not included; use the regional Noto Serif CJK cuts for those.

Licensed under SIL OFL 1.1. Upstream is Noto Serif CJK; the `Noto` trademark is not used. See `NOTICE.md`.
