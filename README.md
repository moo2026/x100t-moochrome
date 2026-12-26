![MooChrome by moo — Fujifilm X100T top and rear views, with Fn1, the power switch and rear dial highlighted. The LCD shows an illustrated 65:24 sunset.](docs/cover.svg?v=13)

**[简体中文](README.zh-CN.md)**　·　**[Download ZIP](https://github.com/moo2026/x100t-moochrome/archive/refs/heads/main.zip)**　·　[Single HTML file](index.html)　·　[Field notes](docs/field-notes.md)　·　[Research](docs/research.md)

**MooChrome** is an offline film preview for the Fujifilm X100T. Compare **v0.9.8 and v1.0.3** on one photo, explore **13 extended looks**, frame a 65:24 panorama and save up to 32 recipes. Your photos stay in the browser.

The cover maps the [X100T controls](https://fujifilm-dsc.com/en/manual/x100t/parts/parts_camera/index.html). The workbench runs without a camera, SD card or firmware installation.

## Try a 65:24 crop

1. **Open the workbench.** Unzip the download and open `index.html` in Chrome. For the single-file version, open [index.html](index.html) on GitHub and choose **Download raw file**.
2. **Compare the same frame.** Choose **打开本地照片** to load a JPEG or PNG. Start with **5207 Daylight at 65:24**. Drag the divider or focus it and use the arrow keys. The left half shows v0.9.8 and the right half shows v1.0.3 with the same framing and adjustments.
3. **Explore the six additions.** For ETERNA, Bleach Bypass, ACROS, Portra 400, Ektar 100 and Gold 200, the left side shows the ungraded input. These looks had no v0.9.8 equivalent. REALA ACE uses identical parameters in both versions.
4. **Pick an export version.** Turn off 同图对比 to see that version alone. Click 看裁切成片 to check the crop. 导出 JPEG saves the entire crop from the version shown on the button, without the divider or mask.

<details>
<summary><strong>All seven formats, image sizing and recipe backups</strong></summary>

**Formats**　3:2 · 65:24 · 4:3 · 5:4 · 17:6 · 2.35:1 · 7:6

The workbench first centers the image in a landscape 3:2 frame up to 4896 × 3264. Portrait photos lose much of the top and bottom. Full-size export can differ from the scaled preview by a few pixels. JPEG export omits the source EXIF. Check the visible image for private details before sharing.

**Controls**　Adjust strength (调色强度), contrast (对比度) and grain (颗粒). Hold 按住看半按遮幅 to simulate a half-press. The mask stays out of the exported pixels.

**Recipes**　Choose R01–R32, then 保存 (save), 读取 (load) or 删除 (delete). Back up with 备份配方库 before moving the HTML file or switching browsers. 导入配方库 replaces all 32 slots after confirmation. XC02 backups remember each recipe’s profile version. Importing an old XC01 backup restores v0.9.8 looks. Neither format is a camera preset.

</details>

## Thirteen looks, one chart

Read down each column to compare the same color. The first row shows the synthetic input. MooChrome rendered the 13 v1.0.3 previews at **100% strength, zero contrast adjustment and zero grain**.

![Sixteen samples per row, from the input through REALA ACE, Classic Neg., Nostalgic Neg., 800T Neon Night, GR Positive, GR Negative, 5207 Daylight, ETERNA, Bleach Bypass, ACROS, Portra 400, Ektar 100 and Gold 200.](docs/looks.svg?v=13)

The preview applies published color adjustments to a neutral base. In-camera tone curves, exposure and white balance can change the result. [How the color model works](docs/research.md)

## Field notes · 34 JPEGs

One **X100T running 1.11** captured these shots with the unmodified [X100T-Custom v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) community release. These observations cover only v0.9.8. The new v1.0.3 previews have not been matched to camera JPEGs.

| Frame | Main JPEG | EXIF size matches | Recipe tags |
|:---|---:|---:|---:|
| 3:2 | 4896 × 3264 | 2 / 2 | 0 / 2 |
| 65:24 | 4896 × 1808 | 6 / 6 | 0 / 6 |
| 2.35:1 | 4896 × 2080 | 26 / 26 | 26 / 26 |

All 26 tagged shots came from the last batch and carried **14 distinct labels**, all in Manual mode. Settings varied by batch, so the counts cannot isolate the effect of aspect ratio. Tags record settings, not color accuracy. Numbered camera presets and video remain unverified.

[Repeat the check](docs/field-notes.md)　·　[Batch counts](data/batches.csv)　·　[Label counts](data/looks.csv)

## Tools and credits

<details>
<summary><strong>Rebuild the offline page, run tests or check your own JPEGs</strong></summary>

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

</details>

The [research notes](docs/research.md) credit [X100T-Custom](https://github.com/ierlu888-wq/X100T-Custom) for profile parameters and [X100T-Progress](https://github.com/brycej42/X100T-Progress) for crop geometry. The offline workbench, recipe format and field summaries are maintained here. Independent community research, unaffiliated with Fujifilm.

### License by file

* **[MIT + No Claude 1.0](LICENSE-MITNC-1.0)** (`LicenseRef-MITNC-1.0`) covers the independent [JPEG counter](tools/count.py), [counter test](tests/count_test.py), [field report](docs/field-notes.md) and the compilation of [batch](data/batches.csv) and [look](data/looks.csv) statistics, to the extent protected by copyright. This is a source-available license. Section 2 identifies the excluded parties and preserves independent users’ choice of tools.
* **[GPL-2.0-or-later](LICENSE)** continues to cover the workbench, its source and build script, and all other project files unless expressly marked otherwise. The MITNC exclusion does not apply to GPL material.

Earlier copies retain the license under which they were distributed. The [MITNC-1.0 template](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE) is pinned to the No Claude edition.
