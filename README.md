# MooChrome · X100T

*by moo*

[简体中文](README.zh-CN.md) · [Offline workbench](index.html) · [Field notes](docs/field-notes.md) · [How it works](docs/research.md)

Compare seven color treatments and wide crops on the same photo, offline. The default view pairs **5207 Daylight with 65:24** on a synthetic chart. The separate field study covers 34 JPEGs from one Fujifilm X100T running factory firmware 1.11 with the community [X100T-Custom v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) release.

![Synthetic chart. The first row is the input. The next seven rows come from the offline workbench.](docs/looks.svg)

Synthetic chart. The first row is the input. The next seven rows come from the offline workbench.

## Try it locally

1. Open [index.html](index.html) on GitHub, choose **Download raw file**, and open the saved HTML in Chrome. The page includes its own WebAssembly module. No server or build is required.
2. Use the chart or choose **打开本地照片** to load a JPEG or PNG. Other aspect ratios are center-cropped to landscape 3:2 first, up to 4896 × 3264. Your photo stays in the browser.
3. Choose **胶片风格** (look) and the aspect ratio. Adjust **调色强度** (strength), **对比度** (contrast) and **颗粒** (grain). Hold **按住看半按遮幅** to inspect the simulated half-press mask. Toggle **看裁切成片** to preview the crop.
4. Choose **导出 JPEG** to save a new image. Turning off **取景遮幅** hides the overlay only. The selected crop still applies. The export omits the source EXIF. Check the image itself for private details before sharing.

| Look menu, in order | Crop menu, in order |
|---|---|
| REALA ACE, Classic Neg., Nostalgic Neg., 800T Neon Night, GR Positive, GR Negative, 5207 Daylight | 3:2, 65:24, 4:3, 5:4, 17:6, 2.35:1, 7:6 |

**Recipes** — Pick R01–R32 and choose 保存 (save), 读取 (load) or 删除 (delete). Use 备份配方库 to export an XC01 backup before moving the HTML file or switching browsers. 导入配方库 replaces the entire library after confirmation. XC01 is specific to this workbench. Keep it separate from camera settings.

The preview approximates published matrix adjustments on a neutral base. In-camera tone curves, exposure and white balance can all change the result. Preview rounding can differ by a few pixels from the full export. The repository contains no camera firmware or installer.

## What the camera recorded

| Main JPEG | Files | EXIF dimensions agree | Recipe comments |
|---|---:|---:|---:|
| 3:2 · 4896 × 3264 | 2 | 2 | 0 |
| 65:24 · 4896 × 1808 | 6 | 6 | 0 |
| 2.35:1 · 4896 × 2080 | 26 | 26 | 26 |

All 26 tagged files were from the last batch, all in **Manual** mode, covering 14 labels. The batches used different settings. The data cannot establish a relationship between aspect ratio and tagging. A tag documents a selection, not the magnitude of a color shift. Numbered camera recipes and video remain unverified.

See [batch counts](data/batches.csv), [look counts](data/looks.csv) and the [repeatable check](docs/field-notes.md). Only aggregates are published.

## Build and test

The checked-in page runs directly. To rebuild, use Python 3.9+ and Zig 0.14.1 on PATH (or set ZIG to the executable). Node.js 18+ runs the tests with no npm packages.

```sh
python3 build.py
node tests/check.mjs
node tools/chart.mjs
```

For optional JPEG checks, install Pillow in a Python environment, then run the commands below. Replace PHOTO_FOLDER with one folder of JPEGs.

```sh
python3 -m pip install Pillow
python3 tests/count_test.py
python3 tools/count.py PHOTO_FOLDER
```

## Sources and license

The [research notes](docs/research.md) credit [X100T-Custom](https://github.com/ierlu888-wq/X100T-Custom) for profile parameters and [X100T-Progress](https://github.com/brycej42/X100T-Progress) for crop geometry. The offline workbench, recipe format and field summaries are maintained here. Independent community research, unaffiliated with Fujifilm.

### License by file

* **[MIT + No Claude 1.0](LICENSE-MITNC-1.0)** (`LicenseRef-MITNC-1.0`) covers the independent [JPEG counter](tools/count.py), [counter test](tests/count_test.py), [field report](docs/field-notes.md) and the compilation of [batch](data/batches.csv) and [look](data/looks.csv) statistics, to the extent protected by copyright. This is a source-available license. Section 2 identifies the excluded parties and preserves independent users’ choice of tools.
* **[GPL-2.0-or-later](LICENSE)** continues to cover the workbench, its source and build script, and all other project files unless expressly marked otherwise. The MITNC exclusion does not apply to GPL material.

Earlier copies retain the license under which they were distributed. The [MITNC-1.0 template](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE) is pinned to the No Claude edition.
