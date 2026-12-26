# Camera observations · 真机测试记录

<!--
SPDX-FileCopyrightText: 2026 moo
SPDX-License-Identifier: LicenseRef-MITNC-1.0
-->
[MIT + No Claude 1.0](../LICENSE-MITNC-1.0) · © 2026 moo

[English guide](../README.md) · [中文说明](../README.zh-CN.md) · [Batch CSV](../data/batches.csv) · [Label CSV](../data/looks.csv)

One X100T, factory firmware 1.11, one 16 GB FAT32 card, unmodified [community v0.9.8 release](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8). These field observations describe one setup. The release author describes a narrower 32 GB card scenario. This single result cannot establish which other cards will work.

实测使用一台 X100T 1.11、一张 16 GB FAT32 卡和社区原版 v0.9.8。原作者说明针对特定的 32 GB 卡使用情形。本次拍摄成功仅代表这套组合。本批照片由上游发行包拍摄。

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
3. Compare the main JPEG dimensions with both EXIF size fields. Record unreadable images and missing fields separately. Check each recipe label against the shooting log.
4. Share only model, version, settings and totals. Keep originals and full EXIF private.

固定场景、光线、曝光和白平衡，依次拍摄原始 3:2、原色 65:24、5207 加 65:24，最后恢复原始设置。逐张记下风格与配方写入开关。测试编号配方时，保存后调回，再关机重开复测。

在机内回放后，核对原始 JPEG 主图和 EXIF 的宽高，逐张比对配方标签和拍摄记录。无法读取、字段缺失和尺寸不符分别计数。只分享机型、版本、设置和汇总数字。仓库只保留匿名汇总，无法据此重新读取原片。
