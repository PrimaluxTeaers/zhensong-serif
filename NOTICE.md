# NOTICE

上游字体：**Noto Serif CJK**（可变字体，SIL OFL 1.1）

版权声明（保留原文）：

> Copyright 2017-2024 Adobe (http://www.adobe.com/).
> Copyright Google Inc.

上游 name 表未声明保留字体名；商标 `Noto` 未用于本衍生字体。本字体家族名为 **Zhensong Serif / 枕宋**。

## 修改清单

1. **实例化**：从可变字体取 wght 400 / 500 / 700 三个原生母版值，输出静态 TTF（不做插值）。
2. **垂直度量**：`hhea` 与 `OS/2` typo 值为 880 / -240 / 500，行高合计 1.62 em；`OS/2` version 4，`fsSelection` 置 bit 7（USE_TYPO_METRICS）。
3. **标点**：保持上游全角宽度（1000），未做压缩。
4. **改名**：家族名 `Zhensong Serif` / 中文名 `枕宋`；PostScript 名 `ZhenSongSC-Regular`、`ZhenSongSC-Medium`、`ZhenSongSC-Bold`。
5. **移除可变表**：`fvar`、`gvar`、`avar`、`HVAR`、`MVAR`、`STAT` 均不保留。

没有改动字形轮廓，没有增删字符。

## 上游许可

SIL Open Font License 1.1，全文见 `OFL.txt`。本衍生字体同样以 OFL 1.1 发布。
