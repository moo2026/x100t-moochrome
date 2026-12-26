# Implementation notes · 研究笔记

## Why a ratio needs a name · 画幅不能只存序号

The same integer can select different crops. The table compares the v8 aspect array in the [X100T-Custom source archive](https://github.com/ierlu888-wq/X100T-Custom/tree/d0331991bb90686dc5bdacf68959dff76bfe3c45/source) with [our enum](../src/photo.h), derived from [X100T-Progress M78](https://github.com/brycej42/X100T-Progress/tree/f9f6bd117fb5b4de0948cbbf4d3c2f732206909c). An importer should match ratios and format versions explicitly.

| Ratio | Custom v8 | MooChrome | 4896 × 3264 | 3456 × 2304 | 2496 × 1664 |
|---|---:|---:|---|---|---|
| 65:24 | 3 | 1 | 4896 × 1808 | 3456 × 1280 | 2496 × 920 |
| 2.35:1 | 1 | 5 | 4896 × 2080 | 3456 × 1472 | 2496 × 1064 |
| 17:6 | 4 | 4 | 4896 × 1728 | 3456 × 1216 | 2496 × 880 |
| 2.39:1 | 2 | — | — | — | — |

For example, 4896 × 24 / 65 gives a height of about 1807.75 pixels. [photo.c](../src/photo.c) rounds to an 8-row boundary, producing 1808. Narrower crops align width to 16 pixels. The left edge stays on a two-pixel chroma boundary. Only the large 65:24 and 2.35:1 examples above have matching camera observations in this set.

例如，Custom 的序号 3 是 65:24，MooChrome的 3 却是 5:4。跨工程导入应核对比例与格式版本。MooChrome不支持 2.39:1。表中尺寸由算法计算，本次真机样本只覆盖表内最大尺寸的 65:24 和 2.35:1。宽幅高度按 8 行对齐，窄幅宽度按 16 像素对齐，左边缘按两个像素一组对齐。

## Film profiles · 胶片参数

[Profiles](../src/profiles.json) follow [X100T-Custom v0.9.8](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v0.9.8) and [v1.0.3](https://github.com/ierlu888-wq/X100T-Custom/releases/tag/v1.0.3). The first seven raw parameter sets match across releases. The [table](../src/color_table.h) contains seven original rows followed by thirteen rows with normalized RGB matrices. [Color processing](../src/custom.c) approximates the ETERNA, Bleach Bypass and ACROS curves. Camera tone response, white balance and skin protection remain unverified.

两版共有的七款风格沿用相同的原始参数。新版调整 RGB 矩阵的对角线，让每行之和等于 1024。表中的 20 行对应两版参数，共 13 款风格。三条明暗曲线采用 28 点近似。机内基础曲线和白平衡会影响成片。判断肤色保护效果还需在相同光线下单独切换该设置拍摄。

## Recipe persistence · 配方保存

[bank.c](../src/bank.c) validates versioned snapshots and selects a valid copy. Its 32 records are a storage design. The [field observations](field-notes.md) cover manual EXIF labels only.

配方代码保留两份快照，校验后选择有效版本。32 个存储位置属于数据结构。已拍的 26 张带标签照片均为手动设置，尚无编号配方在机内保存、重启和调回的实测结论。

## Earlier link experiment · 早期链接实验

An earlier M78 build left 32 unresolved references. Finding declarations did not resolve them. The camera results in this repository come from the unmodified upstream release.

早期 M78 工程的 32 个未解析引用中，静态拍摄入口占 31 个，菜单标题占 1 个。当时查到了全部声明，仍缺链接所需的实现。该数字仅描述那次构建。
