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

The seven original looks in [profiles.json](../src/profiles.json) use the display order from ierlu888-wq’s [v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) source, `v6/build.py`. The [v1.0.3 pre-release](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v1.0.3) source archive, `v24/films23.py`, supplies 13 sets of RGB and chroma deltas. Its first seven raw sets match the old ones. [build.py](../build.py) subtracts each RGB row’s sum from the diagonal for the modern set only, then uses identity baselines scaled by 1024. REALA ACE already has zero row sums. No face detection or skin mask is applied.

[web.c](../src/web.c) converts the same input to full-range YCbCr 4:2:2 for each pass. [custom.c](../src/custom.c) crops and grades it. We approximate the ETERNA, Bleach Bypass and ACROS adjustments from `v24/tele_tone.c` on 28 equally spaced luminance samples, with linear interpolation. ACROS uses a monochrome base at full strength. The camera’s original tone curves, white balance and sensor response are outside this model. Chroma sharing and rounding can affect pixels at zero strength. The divider and mask only affect the preview.

两版共有的七款风格共用同一组原始参数。新版按上游算法调整矩阵对角线，使中性灰保持中性。REALA ACE 原本就满足条件。网页没有检测人脸，也没有单独处理皮肤。ETERNA、漂白效果和 ACROS 的明暗调整采用等距的 28 点近似曲线，ACROS 在满强度下呈黑白。相机的原厂基础曲线、白平衡和传感器响应会影响实际成片。两侧独立处理同一份输入，移动分界线不会重新调色。

Source archive SHA-256 · v1.0.3 · `bcbe1ceda3aba6c1903d08ae3361fb95f3c1182fe7590fd150dd346089085550`

## Local library · 本地配方

[bank.c](../src/bank.c) stores a 268-byte snapshot. Four magic bytes XC02 and a little-endian generation counter precede 32 eight-byte records and a little-endian CRC32. Each record holds film, ratio, mask, strength, grain, quality, contrast biased by 5, and profile version (1 for v0.9.8, 2 for v1.0.3). XC01 imports only allow the seven version 1 looks. New saves use separate XC02 keys and leave the legacy snapshots untouched. All zeros mark an empty slot. Two alternating local snapshots let the reader fall back to a valid older copy. A backup contains one snapshot. CRC detects accidental corruption only.

本工具的 32 个位置与相机配方位彼此独立。浏览器交替写入两份快照，优先读取较新的有效副本。每份共 268 字节，包含标识、代数、32 条各 8 字节的记录和 CRC32 校验值。备份只导出当前一份。读取时优先使用 XC02，没有有效新版副本时再尝试 XC01。旧配方仍按 v0.9.8 呈现，旧版网页不能读取 XC02。

## Evidence boundary · 验证范围

A separate M78 full-link experiment left 32 unresolved references across 15 public compilation units and local adapters. Of these, 31 were associated with the still-photo entry and one with a menu title. We traced declarations for all 32. Adding the image pipeline left the unresolved count unchanged. The browser build has its own entry point and does not test those camera dependencies.

另一项 M78 完整链接实验保留了 15 个公开编译单元及本地适配层。32 个未解析引用中，静态拍摄入口占 31 个，菜单标题占 1 个。虽然找到了全部声明来源，加入图像处理模块后未解析数量仍为 32。本仓库只构建浏览器目标，无法据此证明完整机身工程已经链接或运行。

The [automated tests](../tests/check.mjs) exercise the embedded module with synthetic data. [Field observations](field-notes.md) refer to a separate, unmodified upstream release. No firmware, original camera photos or proprietary camera resources are distributed.

The profile data and crop adaptations retain the upstream GPL-2.0-or-later terms. The corresponding source for the embedded WebAssembly is in [src](../src), with the build script at the repository root. See [LICENSE](../LICENSE).
