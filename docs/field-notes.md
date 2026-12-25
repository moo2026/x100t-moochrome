# Camera observations · 真机测试记录

<!--
SPDX-FileCopyrightText: 2026 moo
SPDX-License-Identifier: LicenseRef-MITNC-1.0
-->
[MIT + No Claude 1.0](../LICENSE-MITNC-1.0) · © 2026 moo

[English guide](../README.md) · [中文说明](../README.zh-CN.md) · [Batch CSV](../data/batches.csv) · [Label CSV](../data/looks.csv)

One X100T, factory firmware 1.11, one 16 GB FAT32 card, unmodified [community v0.9.8 release](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8). These field observations describe one setup. The release author describes a narrower 32 GB card scenario. This single result cannot establish which other cards will work.

实测使用一台 X100T 1.11、一张 16 GB FAT32 卡和社区原版 v0.9.8。原作者说明针对特定的 32 GB 卡使用情形。本次拍摄成功仅代表这套组合。相机上运行的是上游发行包，网页工具没有在相机上运行。

| Batch / 批次 | Main JPEG / 主图 | Dimensions agree / 宽高一致 | Recipe / 配方 |
|---|---|---:|---:|
| A | 2 × 3:2, 2 × 65:24 | 4/4 | 0/4 |
| B | 4 × 65:24 | 4/4 | 0/4 |
| C | 26 × 2.35:1 | 26/26 | 26/26 |

**Reading the table.** Compare the decoded main JPEG with EXIF PixelXDimension and PixelYDimension. Count recipe annotations in UserComment (0x9286). A and B had no recipe markers. The available settings at readout indicated tagging was off. The reported Classic Neg. → PROVIA sequence in B could not be confirmed per file, so it is excluded from the label breakdown. Batch C contains 13 base and 13 extended selections. NEG denotes Classic Neg. here. All 26 are Manual. The label tally counts frames, not independent trials of color accuracy.

**怎么读这张表。** 用主 JPEG 的实际宽高与 EXIF 像素尺寸对照，另读 UserComment（0x9286）。前两批没有配方标记，读卡时相关设置为关闭。第二批据拍摄者回忆先拍经典负片，再拍 PROVIA，缺少逐张标签，未计入风格分组。第三批基础和扩展风格各 13 张，其中 NEG 表示经典负片。26 张都是手动设置。计数单位为照片，无法据此判断色彩还原精度。

## Repeat the check · 如何复测

1. Keep scene, lighting, exposure and white balance fixed. Change one setting at a time. Photograph a neutral target in 3:2, then 65:24, then 65:24 with 5207, then return to the initial settings.
2. Record the selected look and whether annotation is enabled separately. For a numbered-slot trial, save and recall the slot, power-cycle and repeat. Check both camera playback and the original full-resolution JPEG before editing.
3. Run [count.py](../tools/count.py) on each batch separately. It scans visible JPEGs in one directory, skips symlinks, and prints totals by size. It checks only a plain or ASCII-prefixed “FujiMod ” marker. Manually verify labels before reporting them. Missing dimensions do not count as matches. Unreadable candidates produce a nonzero exit status.
4. Report model, firmware, settings and totals. Leave images, file lists, identifiers, EXIF dumps and full comments private.

固定场景、光线、曝光和白平衡，每次只改一项。建议依次拍摄原始 3:2、原色 65:24、5207 加 65:24、恢复原始设置。另记配方写入开关。测试编号配方时，保存后调回，再关机重开复测。检查机内回放和未经转存的主 JPEG。

按批次运行 [count.py](../tools/count.py)。它只读取指定目录当前层的可见 JPEG，跳过符号链接，按尺寸汇总。脚本只识别普通或带 ASCII 前缀的 FujiMod 标记，具体标签需另行核对。缺失宽高不算匹配，遇到无法读取的候选文件会报告数量并返回非零状态。分享时只发机型、版本、设置和汇总数字。

The CSVs transcribe prior field observations. The new counter is tested on synthetic JPEGs. Without the original files, repository tests can verify arithmetic and geometry only.

两张表根据此前的实测记录整理。新增统计脚本用合成 JPEG 验证。仓库不含原片，仓库测试只能复核汇总数字和尺寸计算。
