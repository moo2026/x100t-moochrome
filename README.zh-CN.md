# MooChrome · X100T · 胶片与宽幅试色

*by moo*

[English](README.md) · [离线试色页](index.html) · [真机记录](docs/field-notes.md) · [研究笔记](docs/research.md)

用同一张照片比较七种色彩风格和七种画幅。打开页面，默认看到合成色卡上的 **5207 日光电影与 65:24 宽幅**。真机记录来自另一项测试，使用一台原厂固件为 1.11 的富士 X100T 和社区项目 [X100T-Custom v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) 原版发行包。

![合成色卡对照，首行为输入，下面七行由网页试色模块计算。](docs/looks.svg)

合成色卡对照，首行为输入，下面七行由网页试色模块计算。

## 下载后直接试色

1. 在 GitHub 打开 [index.html](index.html)，点右上角 **Download raw file**，用 Chrome 打开保存的 HTML 文件。页面已内嵌 WebAssembly 模块，可以断网使用，无需安装或编译。
2. 直接用色卡，或点“打开本地照片”选一张 JPEG 或 PNG。照片只在浏览器里处理。其他比例会先居中裁成横向 3:2，最大 4896 × 3264，竖图会裁掉较多上下内容。
3. 选择胶片和画幅，调整强度、对比度和颗粒。按住“按住看半按遮幅”模拟半按快门，点“看裁切成片”检查构图。
4. 点“导出 JPEG”另存图片。关闭取景遮幅只会隐藏黑边，导出仍按所选画幅裁切。导出文件不沿用原图 EXIF，分享前仍要检查画面里的人脸、文字和地标。

| 项目 | 按菜单顺序排列 |
|---|---|
| 胶片风格 | REALA ACE、经典负片、怀旧负片、800T 霓虹夜色、GR 正片、GR 负片、5207 日光电影 |
| 画幅 | 3:2、65:24、4:3、5:4、17:6、2.35:1、7:6 |

**配方库**有 R01 至 R32 共 32 个位置，可保存、读取和删除。浏览器可能按文件路径隔离存储，移动网页或换浏览器前请备份。导入时会先询问，确认后整库替换。XC01 是本工具的专用格式，不能直接导入相机。

网页用中性基准近似呈现公开的色彩参数。机内色调曲线、曝光和白平衡都会影响成片。缩小预览和全尺寸导出各自按像素对齐，边缘可能有几像素差异。本仓库不包含相机固件或安装程序。

## 真机拍到了什么

| 主图画幅与尺寸 | JPEG 数量 | EXIF 宽高一致 | 写入配方注释 |
|---|---:|---:|---:|
| 3:2 · 4896 × 3264 | 2 | 2 | 0 |
| 65:24 · 4896 × 1808 | 6 | 6 | 0 |
| 2.35:1 · 4896 × 2080 | 26 | 26 | 26 |

最后一批 26 张全部写入配方，覆盖 14 个标签，均为 **Manual 手动设置**。三批拍摄设置不同，不能据此判断画幅决定配方能否写入。标签能确认记录了什么设置，无法量化调色幅度。机内编号配方和录像效果仍待验证。

公开数据只含[批次统计](data/batches.csv)和[各风格计数](data/looks.csv)。[真机记录](docs/field-notes.md)说明了复测方法和样本限制。

## 自行构建和测试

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

## 来源与许可

[X100T-Custom](https://github.com/ierlu888-wq/X100T-Custom) 提供七款风格的参数，[X100T-Progress](https://github.com/brycej42/X100T-Progress) 提供画幅算法参考。本项目整理真机数据，开发离线试色页和本地配方格式。[研究笔记](docs/research.md)列出了参考版本和改动。独立社区研究，与富士官方无隶属关系。

### 按文件区分许可

* **[MIT + No Claude 1.0](LICENSE-MITNC-1.0)**（LicenseRef-MITNC-1.0）适用于独立的 [JPEG 统计工具](tools/count.py)、[对应测试](tests/count_test.py)、[真机记录](docs/field-notes.md)以及[批次统计](data/batches.csv)和[风格统计](data/looks.csv)中受版权保护的编排。这是源码可用许可。第 2 条列明了排除对象，也保留了独立用户为自身项目选择工具的权利。
* **[GPL-2.0-or-later](LICENSE)** 继续适用于试色页、核心源码、构建脚本和其他未另行标注的项目文件。MITNC 的排除条款不适用于 GPL 内容。

此前取得的副本继续适用其发布时的许可。这里采用的是 [MITNC-1.0 的 No Claude 原版](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)。
