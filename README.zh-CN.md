![MooChrome by moo — 富士 X100T 机顶与机背按键图，橙色标出 Fn1、电源拨杆和后拨盘中央。屏幕内是 65:24 日落插画。](docs/cover.svg?v=13)

**[English](README.md)**　·　**[下载 ZIP](https://github.com/moo2026/x100t-moochrome/archive/refs/heads/main.zip)**　·　[单文件试色页](index.html)　·　[真机记录](docs/field-notes.md)　·　[研究笔记](docs/research.md)

**MooChrome** 是为富士 X100T 做的离线试色工具。用同一张照片比较 **13 款扩展胶片风格**，拖动分界线查看 **v0.9.8 和 v1.0.3** 的调色差异，试一试 65:24 宽幅构图，还能保存 32 组配方。照片只在浏览器里处理。

封面橙色标注对应[机顶 Fn1、电源拨杆和后拨盘中央](https://fujifilm-dsc.com/en/manual/x100t/parts/parts_camera/index.html)。使用网页无需连接相机、插卡或安装固件。

## 先试一张 65:24

1. **打开试色页**　下载 ZIP，解压后用 Chrome 打开 `index.html`。只想下载一个文件，也可以进入 [index.html](index.html)，点击 **Download raw file**。
2. **对比同一张照片**　点击“打开本地照片”选择 JPEG 或 PNG。默认用 **5207 日光电影和 65:24**。拖动分界线，或选中分界线后按方向键，左侧是 v0.9.8，右侧是 v1.0.3。两边共用画幅和调节参数。
3. **试试新风格**　ETERNA、漂白效果、ACROS、Portra 400、Ektar 100 和 Gold 200 在旧版中没有对应项，左侧会换成未调色的原图。REALA ACE 两版参数相同。
4. **选择导出版本**　关闭“同图对比”可单看选定版本。点“看裁切成片”核对边缘，再点“导出 JPEG”。导出始终采用按钮标明的版本，保留完整裁切画面，不带分界线或取景黑边。

<details>
<summary><strong>查看全部画幅、照片尺寸和配方备份方法</strong></summary>

**七种画幅**　3:2 · 65:24 · 4:3 · 5:4 · 17:6 · 2.35:1 · 7:6

导入时先居中裁成横向 3:2，最大 4896 × 3264。竖图会裁掉较多上下内容。缩小预览和全尺寸导出分别对齐像素，边缘可能差几像素。导出的 JPEG 不沿用原图 EXIF，分享前仍需检查画面中的人脸、文字和地标。

**预览**　可调节强度、对比度和颗粒。按住“按住看半按遮幅”模拟半按快门，黑边不会写入成片。

**配方**　选中 R01 至 R32 中的一个位置，就能保存、读取或删除配方。移动网页或换浏览器前，先点“备份配方库”。导入时会先询问，确认后替换全部 32 个位置。新版 XC02 备份会记住每个配方的试色版本，也可导入旧版 XC01，按 v0.9.8 还原。两种格式均为 MooChrome 专用，不能直接导入相机。

</details>

## 同一组颜色，13 款胶片风格

沿着同一列往下看，比较每款风格如何改变这个颜色。第一行是合成色卡原色，后 13 行均由试色页按 v1.0.3 参数计算，**强度 100%，对比度和颗粒均为 0**。

![每行 16 个色块，依次是输入原色、REALA ACE、经典负片、怀旧负片、800T 霓虹夜色、GR 正片、GR 负片、5207 日光电影、ETERNA、漂白效果、ACROS、Portra 400、Ektar 100 和 Gold 200。](docs/looks.svg?v=13)

网页用中性基准近似呈现公开的色彩参数。机内色调曲线、曝光和白平衡都会影响实际成片。[查看调色原理](docs/research.md)

## 34 张真机照片的核对结果

我们用一台原厂固件为 **1.11 的 X100T**，搭配社区项目 [X100T-Custom v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) 原版发行包，核对机内 JPEG 的尺寸和配方注释。这些记录只覆盖 v0.9.8，尚未用真机验证 v1.0.3 的试色结果。

| 画幅 | 主图尺寸 | EXIF 宽高一致 | 写入配方 |
|:---|---:|---:|---:|
| 3:2 | 4896 × 3264 | 2 / 2 | 0 / 2 |
| 65:24 | 4896 × 1808 | 6 / 6 | 0 / 6 |
| 2.35:1 | 4896 × 2080 | 26 / 26 | 26 / 26 |

写入配方的 26 张均来自最后一批，共有 **14 个不同的风格标签**，全部是 Manual 手动设置。各批次设置不同，无法单独判断画幅是否影响配方写入。标签能说明拍摄设置，无法衡量色彩还原精度。机内编号配方和录像效果仍待验证。

[复测方法](docs/field-notes.md)　·　[批次统计](data/batches.csv)　·　[风格统计](data/looks.csv)

## 工具与来源

<details>
<summary><strong>重新构建试色页、运行测试或统计自己的 JPEG</strong></summary>

直接使用网页可跳过本节。重新构建需要 Python 3.9 以上及 Zig 0.14.1，可把 Zig 加到 PATH 或将 ZIG 设为可执行文件路径。测试需要 Node.js 18 以上，无需安装 npm 依赖。

```sh
python3 build.py
node tests/check.mjs
node tools/chart.mjs
```

如需统计自己的 JPEG，在 Python 环境安装 Pillow，将 PHOTO_FOLDER 换成单个照片目录。

```sh
python3 -m pip install Pillow
python3 tests/count_test.py
python3 tools/count.py PHOTO_FOLDER
```

</details>

[X100T-Custom](https://github.com/ierlu888-wq/X100T-Custom) 提供 v0.9.8 和 v1.0.3 的调色参数，[X100T-Progress](https://github.com/brycej42/X100T-Progress) 提供画幅算法参考。本项目整理真机数据，开发离线试色页和本地配方格式。[研究笔记](docs/research.md)列出了参考版本和改动。独立社区研究，与富士官方无隶属关系。

### 按文件区分许可

* **[MIT + No Claude 1.0](LICENSE-MITNC-1.0)**（LicenseRef-MITNC-1.0）适用于独立的 [JPEG 统计工具](tools/count.py)、[对应测试](tests/count_test.py)、[真机记录](docs/field-notes.md)以及[批次统计](data/batches.csv)和[风格统计](data/looks.csv)中受版权保护的编排。这是源码可用许可。第 2 条列明了排除对象，也保留了独立用户为自身项目选择工具的权利。
* **[GPL-2.0-or-later](LICENSE)** 继续适用于试色页、核心源码、构建脚本和其他未另行标注的项目文件。MITNC 的排除条款不适用于 GPL 内容。

此前取得的副本继续适用其发布时的许可。这里采用的是 [MITNC-1.0 的 No Claude 原版](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)。
