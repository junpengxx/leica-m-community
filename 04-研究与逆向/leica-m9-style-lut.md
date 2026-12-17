<p align="center">🇨🇳 中文 | <a href="../en/04-research/leica-m9-style-lut.md">🇬🇧 English</a> | <a href="../es/04-investigacion/leica-m9-style-lut.md">🇪🇸 Español</a></p>

# leica-m9-style-lut [M9 色彩]

> 机型：M9 ｜ 类型：研究与逆向 ｜ 标签：色彩

[返回研究项目列表](../全项目索引.md) ｜ [返回首页](../README.md)

**一句话特点：** 从 M9 固件（1.210 / 1.216）里提取的机身风格，做成现成的色彩文件：黑白、老照片、彩色，套到照片上就是 M9 机身直出的味道。

| 项目 | 内容 |
|---|---|
| 作者 | @LaowuENT |
| 原仓库 | [LaowuENT/leica-m9-style-lut](https://github.com/LaowuENT/leica-m9-style-lut) |
| 许可 | 原仓库未说明 |
| 适用机型/平台 | 不是独立软件，是一套色彩文件，配合 Capture One、Lightroom、Photoshop、达芬奇等修图/调色软件使用；版本 v1.0.0（2026-11-05） |

## 简单介绍

M9 机身里有几种现成的出片风格（黑白、老照片那种暖褐色调、彩色），平时只有拍 JPG 时相机才会帮你套上。这个项目把这些风格从 M9 固件里提取出来，做成可以在电脑修图软件里直接套用的文件。

先解释几个词：**LUT** 就是一张「色彩滤镜对照表」，软件照着表把照片的颜色逐个换算成目标风格；`.cube` 是最通用的 LUT 文件格式，很多软件都认。**ICC** 和 **XMP** 则是给特定软件用的色彩配置文件——这里 ICC 是给 Capture One 用的，XMP 是给 Lightroom 用的。它们本质上是同一套风格的不同包装，选你用的软件对应的那份就行。

适合谁：用 M9 拍 DNG（相机原始文件）、又喜欢机身 JPG 风格的人——显影时套上，就不用在「DNG 的后期空间」和「JPG 的机身味道」之间二选一；其他相机的照片想试 M9 风格也可以套。用法上不用装新软件、不懂编程：把文件放进你已有的修图软件里选上即可。

## 它能做什么

- `ICC_v1.1.3/`：11 个 `.icc`（黑白 5 档、老照片 5 档、彩色 1 个），给 Capture One 用。
- `CUBE_sRGB通用/`：11 个 `.cube`（同样黑白/老照片各 5 档 + 彩色 1 个），给 Photoshop、达芬奇等软件用。
- `XMP_LR/`：3 个 `.xmp`，给 Lightroom 用，只有普通档。
- 老照片风格的输出是暖褐单色调；整套参数基于 5600K 白平衡。

## 怎么用 / 注意事项

- **套在成品上，不要套在原始数据上。** 这套 `.cube` 是 sRGB 空间的 LUT（sRGB 是最常见的屏幕显示色彩空间），不是相机校准文件：输入应该是已经完成 RAW 解码、白平衡和曝光调整的成品图像或视频，不要把线性 RAW 数据直接送进去。说人话：先在软件里把照片正常显影、白平衡和曝光调好，再套这个风格。
- Capture One 用法（原仓库说明）：ICC 文件放到 `C:\Users\Administrator\AppData\Local\CaptureOne\Color Profiles\`，打开 DNG 后在「基本特征」的「ICC 色彩特性文件」里选「显示全部」，再选 `LW_Leica M9_...` 开头的 ICC；曲线里选「线性响应」，不能选 Auto。
- ICC 与 XMP 都是由 `.cube` 转换而来的，作者说如果碰到问题，建议直接使用 `.cube` 文件。
- 文件名含空格，在命令行/脚本里引用时需要加引号。

## 相关项目

- [m9-simulation 色彩模拟 LUT](m9-simulation.md)：另一套 M9 色彩模拟 LUT，可对比效果
- [AnyCam / OffLineM9 色彩移植](anycam-offlinem9.md)：在电脑上把 M9 色彩移植到任意 RAW
- [Leica M Darkroom 暗房 App](../02-工具与修复/leica-m-darkroom.md)：手机上直接用 M9 色彩显影

---

去原仓库点个 Star 支持作者：[LaowuENT/leica-m9-style-lut](https://github.com/LaowuENT/leica-m9-style-lut)
