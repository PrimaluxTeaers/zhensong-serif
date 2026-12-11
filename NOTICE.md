# NOTICE

上游字体：**Noto Serif CJK**（可变字体，SIL OFL 1.1）

版权声明（保留原文）：

> Copyright 2017-2024 Adobe (http://www.adobe.com/).
> Copyright Google Inc.

商标 `Noto` 未用于本衍生字体。家族名为 **Zhensong Serif / 枕宋**（SC 不带后缀，TC / JP 带地区后缀）。

## 修改清单（1.1.0）

1. **实例化**：Regular 取 wght 400，Medium 取 600，Bold 取 780。Medium 与 Bold 各比上游母版重 100 / 80，这是为 480p 屏幕加的配重（grade），字距、码位、字宽不变。`usWeightClass` 仍写 500 / 700，因为样式名保留 Medium / Bold。
2. **字形**：TC、JP 两份各自默认本地区字形（由上游 cmap 指向决定，不依赖 locl）。
3. **垂直度量**：`hhea` 与 `OS/2` typo 为 880 / -240 / 500，行高 1.62 em；`OS/2` version 4，`fsSelection` 置 bit 7。
4. **gasp 表**：全域 0x000A（灰度抗锯齿 + 对称平滑）。
5. **标点**：保持上游全角宽度，未压缩。
6. **改名**：`Zhensong Serif` / `Zhensong Serif TC` / `Zhensong Serif JP`；PostScript 名 `ZhenSongSC-Regular`、`ZhenSongTC-Bold` 等。
7. **移除可变表**：`fvar`、`gvar`、`avar`、`HVAR`、`MVAR`、`STAT` 均不保留。

没有改动字形结构，没有增删字符。

## 上游许可

SIL Open Font License 1.1，全文见 `OFL.txt`。本衍生字体同样以 OFL 1.1 发布。
nSongSC-Regular`、`ZhenSongTC-Bold` 等。
8. **移除可变表**：`fvar`、`gvar`、`avar`、`HVAR`、`MVAR`、`STAT` 均不保留。

除数字平移与度量外没有改动字形结构；SC 相对 1.1 因换全量母版而增加码位，TC / JP 未增删字符。

## 上游许可

SIL Open Font License 1.1，全文见 `OFL.txt`。本衍生字体同样以 OFL 1.1 发布。
