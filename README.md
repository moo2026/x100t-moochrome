![MooChrome · X100T controls and panoramic framing](docs/cover.svg)

# MooChrome · FUJIFILM X100T 1.11

[中文说明](README.zh-CN.md) · [Camera observations](docs/field-notes.md) · [Imaging notes](docs/research.md) · [Field checklist](DESIGN.md)

MooChrome studies how the X100T frames, saves and plays back still photographs. The imaging code is experimental. **There is no installable MooChrome firmware in this repository.**

## Framing in motion

<p align="center">
  <img src="framing-demo.gif" width="100%" alt="Illustration of three X100T framing modes: 3:2, 65:24 and 2.35:1. The image width stays fixed while the crop height changes." />
</p>

The animation compares the recorded JPEG dimensions using a single illustrated scene. It is a framing illustration, **not camera footage or a demonstration of installable MooChrome firmware**. [MP4 video (silent, 8 s)](framing-demo.mp4) · [Render source](render-framing-demo.py)

## What the camera recorded

One X100T running [X100T-Custom v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) with a 16 GB FAT32 card produced 34 JPEGs. EXIF dimensions agreed with the main image in all 34.

| Frame | Main JPEG | Photos | Recipe comments |
|---|---|---:|---:|
| 3:2 | 4896 × 3264 | 2 | 0 |
| 65:24 | 4896 × 1808 | 6 | 0 |
| 2.35:1 | 4896 × 2080 | 26 | 26 |

All 26 tagged frames came from one manual-settings batch. The [14 labels](data/looks.csv) identify selections. They do not establish color accuracy or prove that a saved recipe survived a restart. The [batch totals](data/batches.csv) omit original files and camera identifiers.

## In development

The [imaging source](src) covers crop geometry, framing guides, 13 extended profile definitions and recipe storage. On-camera menu selection, capture, playback, skin protection and recipe recall still need verification with MooChrome. The cover illustrates control positions.

## Credits and licenses

Profile parameters come from [X100T-Custom](https://github.com/ierlu888-wq/X100T-Custom) and crop geometry follows [X100T-Progress](https://github.com/brycej42/X100T-Progress). This independent project is unaffiliated with Fujifilm.

[MIT + No Claude 1.0](LICENSE-MITNC-1.0) covers the field report and the two CSV compilations where copyright applies. [GPL-2.0-or-later](LICENSE) covers the remaining files unless marked otherwise. Earlier copies retain their original terms.
