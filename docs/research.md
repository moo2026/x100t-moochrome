# Implementation notes · 研究笔记

## Why a ratio needs a name · 画幅不能只存序号

The same integer can select different crops. The table compares the v8 aspect array in the [X100T-Custom source archive](https://github.com/ierlu888-wq/X100T-Custom/tree/d0331991bb90686dc5bdacf68959dff76bfe3c45/source) with [our enum](../src/photo.h), derived from [X100T-Progress M78](https://github.com/brycej42/X100T-Progress/tree/f9f6bd117fb5b4de0948cbbf4d3c2f732206909c). An importer should match ratios and format versions explicitly.

| Ratio | Custom v8 | Lab | 4896 × 3264 | 3456 × 2304 | 2496 × 1664 |
|---|---:|---:|---|---|---|
| 65:24 | 3 | 1 | 4896 × 1808 | 3456 × 1280 | 2496 × 920 |
| 2.35:1 | 1 | 5 | 4896 × 2080 | 3456 × 1472 | 2496 × 1064 |
| 17:6 | 4 | 4 | 4896 × 1728 | 3456 × 1216 | 2496 × 880 |
| 2.39:1 | 2 | — | — | — | — |

For example, 4896 × 24 / 65 gives a height of about 1807.75 pixels. [photo.c](../src/photo.c) rounds to an 8-row boundary, producing 1808. Narrower crops align width to 16 pixels. The left edge stays on a two-pixel chroma boundary. Only the large 65:24 and 2.35:1 examples above have matching camera observations in this set.

例如，Custom 的序号 3 是 65:24，本工具的 3 却是 5:4。跨工程导入应核对比例与格式版本。本工具不支持 2.39:1。表中尺寸由算法计算，本次真机样本只覆盖表内最大尺寸的 65:24 和 2.35:1。宽幅高度按 8 行对齐，窄幅宽度按 16 像素对齐，左边缘按两个像素一组对齐。

## Color and framing · 试色与遮幅

[profiles.json](../src/profiles.json) adapts the seven matrix and chroma delta sets in DISPLAY order from ierlu888-wq's X100T-Custom v0.9.8 source archive, v6/build.py. [build.py](../build.py) adds the deltas to identity matrices scaled by 1024. [web.c](../src/web.c) converts RGBA to full-range YCbCr 4:2:2. [custom.c](../src/custom.c) applies the crop, then the RGB and chroma transforms, strength mixing, contrast and deterministic grain. Shared chroma and rounding can affect pixels even at zero strength. The mask is a separate browser overlay. Playback preview shows the cropped pixels once.

七组参数按上游菜单显示顺序整理，构建时将差值加到以 1024 为单位的单位矩阵。浏览器先将图像转为全范围 YCbCr 4:2:2，裁切后再计算颜色、强度、对比度和颗粒。相邻像素共用色度，加上舍入误差，强度为零时也可能与原图有细微差异。遮幅单独绘制，预览成片时不再二次裁切。网页未复现机内图像处理器的基础色调，也未测试实际取景器延迟。

## Local library · 本地配方

[bank.c](../src/bank.c) stores a 268-byte snapshot. Four magic bytes XC01 and a little-endian generation counter precede 32 eight-byte records and a little-endian CRC32. Each record holds film, ratio, mask, strength, grain, quality, contrast biased by 5, and format version 1. All zeros mark an empty slot. Two alternating local snapshots let the reader fall back to a valid older copy. A backup contains one snapshot. CRC detects accidental corruption only.

本工具的 32 个位置与相机配方位彼此独立。浏览器交替写入两份快照，优先读取较新的有效副本。每份共 268 字节，包含标识、代数、32 条各 8 字节的记录和 CRC32 校验值。备份只导出当前一份。

## Evidence boundary · 验证范围

A separate M78 full-link experiment left 32 unresolved references across 15 public compilation units and local adapters. Of these, 31 were associated with the still-photo entry and one with a menu title. We traced declarations for all 32. Adding the image pipeline left the unresolved count unchanged. The browser build has its own entry point and does not test those camera dependencies.

另一项 M78 完整链接实验保留了 15 个公开编译单元及本地适配层。32 个未解析引用中，静态拍摄入口占 31 个，菜单标题占 1 个。虽然找到了全部声明来源，加入图像处理模块后未解析数量仍为 32。本仓库只构建浏览器目标，无法据此证明完整机身工程已经链接或运行。

The [automated tests](../tests/check.mjs) exercise the embedded module with synthetic data. [Field observations](field-notes.md) refer to a separate, unmodified upstream release. No firmware, original camera photos or proprietary camera resources are distributed.

The profile data and crop adaptations retain the upstream GPL-2.0-or-later terms. The corresponding source for the embedded WebAssembly is in [src](../src), with the build script at the repository root. See [LICENSE](../LICENSE).
