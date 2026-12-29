![MooChrome · X100T 机身按键与宽幅取景示意](docs/cover.svg)

# MooChrome · 富士 X100T 1.11

[English](README.md) · [真机记录](docs/field-notes.md) · [影像研究](docs/research.md) · [实拍检查表](DESIGN.md)

MooChrome 关注 X100T 的取景、拍摄、保存和回放。影像代码仍在研究中，**仓库尚无可安装的 MooChrome 固件**。

## 动态取景演示

<p align="center">
  <img src="framing-demo.gif" width="100%" alt="X100T 的三种画幅示意：3:2、65:24、2.35:1，画面宽度保持不变，裁切高度随画幅变化。" />
</p>

用同一张原创插画对照公开记录中的 JPEG 实际尺寸，仅用于解释画幅差异，**并非相机实拍录像，也不是可安装 MooChrome 固件的演示**。[MP4 视频（静音，8 秒）](framing-demo.mp4) · [演示生成脚本](render-framing-demo.py)

## 真机拍到了什么

一台原厂固件 1.11 的 X100T，搭配一张 16 GB FAT32 卡和 [X100T-Custom v0.9.8 原版](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8)，共拍摄 34 张 JPEG。每张主图的实际宽高都与 EXIF 记录一致。

| 画幅 | 主图尺寸 | 照片数 | 带配方注释 |
|---|---|---:|---:|
| 3:2 | 4896 × 3264 | 2 | 0 |
| 65:24 | 4896 × 1808 | 6 | 0 |
| 2.35:1 | 4896 × 2080 | 26 | 26 |

带配方的 26 张照片都来自同一批手动设置，记录到 [14 种标签](data/looks.csv)。这些标签能说明当时选了哪种风格，无法据此判断颜色是否准确、编号配方能否在重启后调回。[分批统计](data/batches.csv)已去除原片和设备标识。

## MooChrome 做到哪一步

[影像源码](src)包含裁切、遮幅计算、13 款扩展胶片参数和配方存储逻辑。MooChrome 的机内菜单、实际拍摄、回放、肤色保护和配方调回仍待真机验证。封面为按键位置示意图。

## 来源与许可

胶片参数参考 [X100T-Custom](https://github.com/ierlu888-wq/X100T-Custom)，裁切计算参考 [X100T-Progress](https://github.com/brycej42/X100T-Progress)。本项目由社区独立维护，与富士官方无关。

真机记录和两份 CSV 汇编中受著作权保护的内容适用 [MIT + No Claude 1.0](LICENSE-MITNC-1.0)。其他文件除单独标注外，适用 [GPL-2.0-or-later](LICENSE)。已分发的旧版本保留原许可。
