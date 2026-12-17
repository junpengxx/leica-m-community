<p align="center">🇨🇳 中文 | <a href="../en/04-research/anycam-offlinem9.md">🇬🇧 English</a> | <a href="../es/04-investigacion/anycam-offlinem9.md">🇪🇸 Español</a></p>

# AnyCam + OffLineM9 [M9 色彩]

> 机型：M9 ｜ 类型：研究与逆向 ｜ 标签：色彩

[返回研究项目列表](../全项目索引.md) ｜ [返回首页](../README.md)

**一句话特点：** 同一位作者的两个项目：OffLineM9 在电脑上离线复刻小米 17 Ultra「徕卡一瞬 · M9」的出片管线；AnyCam 更进一步，把 M9 CCD 等相机的色彩「移植」到任意 RAW 照片上。

| 项目 | 内容 |
|---|---|
| 作者 | @benbaobaoshigemi |
| 原仓库 | [OffLineM9](https://github.com/benbaobaoshigemi/OffLineM9) ｜ [AnyCam](https://github.com/benbaobaoshigemi/AnyCam) |
| 许可 | AnyCam：GPL-3.0-or-later；OffLineM9：原仓库未说明 |
| 适用机型/平台 | 电脑（Python 命令行运行）；输入为 RAW/DNG 照片（相机原始文件），输出 JPG 等成片。不是手机 App，也不是装进相机里的东西 |

## 简单介绍

先说人话：这两个项目都不是给 M9 机身用的，而是给「别的相机拍的照片」用的——让你手里其他相机（或手机）拍的 RAW，显影出接近 M9 的颜色。

**OffLineM9** 研究的是小米 17 Ultra 手机里那个「徕卡一瞬 · M9」模式。作者把这个模式的出片过程一步步拆开（逆向），再在电脑上照着重做了一遍：你给它一张 DNG，它在电脑本地按同样的步骤显影，不用小米手机、不用联网。仓库里还有 M9 风格分析和一张「节点核对表」，逐项说明原版每一步做什么、离线版做到了哪一步、哪些地方做了取舍。适合想搞懂「小米那个 M9 模式到底对颜色做了什么」的人，也适合想在电脑上批量套这个效果的人。

**AnyCam** 的想法更通用，叫「虚拟传感器」：先把你相机拍的 RAW 换算成「假如这张照片是 M9 的 CCD 拍的，原始数据会是什么样」，再交给 M9 的色彩管线去显影。除了 M9 的彩色与黑白，它还接了富士 X100VI 的 20 种胶片模拟、徕卡 M240/M10-R、哈苏 X2D II 100C 的 HNCS、OPPO Find X9 Ultra 大师模式、ARRI LogC3、徕卡 L-Log 和 FotuFilm 光谱胶片等多种目标管线。适合手里有其他相机、想试 M9 或其他相机色彩性格的人。

如果你本身就用 M9 拍 DNG，这两个项目对你不是必需品——你的照片本来就是 M9 的颜色；它们更像是给「没有 M9、或想把 M9 颜色用到别的照片上」的人准备的。两个项目都没有图形界面，要在电脑上敲命令运行；没有编程基础也能照着 README 一步步来，但要预留一点折腾环境的时间。

## 它能做什么

- **OffLineM9**：输入 DNG、输出 JPG；有长焦版（默认）和主摄版两套调校，对应小米 17 Ultra 的两个镜头；含 M9 风格分析文档与原版节点核对表。
- **AnyCam**：把 M9 CCD 色彩与黑白、富士胶片模拟、哈苏 HNCS 等管线移植到任意 RAW；M9 后端含自动白平衡（预设与 63 档色温）和可选的动态范围扩展。

## 怎么用 / 注意事项

- 需要一台电脑和 Python 环境，在命令行里运行（例如 OffLineM9 的 `python -m m9.render input.dng -o out.jpg`；AnyCam 用 `python run_anycam.py <子命令> --help` 查看全部选项）。AnyCam 作者建议：最省事的方法是让 AI 助手先读仓库里的 `FORAGENT.md`，帮你配置环境并定位配置文件。
- 两个项目都需要 **DCP 文件**（Adobe 给每台相机做的色彩配置文件，相当于相机的「色彩身份证」）。OffLineM9 要精确还原，必须同时备齐目标机型（小米 17 Ultra 对应镜头）和你照片来源机型对应的官方 Adobe Standard `.dcp`；缺了源机型的 DCP，部分镜头下草地等颜色会明显偏黄。AnyCam 仓库不附带任何厂商原始文件或 Adobe 配置文件数据，所需的 `.dcp` 在你本机运行时读取。
- OffLineM9 有已知取舍：多帧降噪、去紫边、畸变校正等小米镜头专属步骤不做，主摄版的 AI 类别矩阵混合未复刻；细节见原仓库节点核对表。
- 这两个项目只处理照片文件，不改相机、不刷固件，对 M9 机身没有任何影响。

## 相关项目

- [leica-m9-style-lut](leica-m9-style-lut.md)：另一条拿 M9 色彩的路：从固件提取的 LUT
- [m9-simulation 色彩模拟 LUT](m9-simulation.md)：色彩模拟 LUT，带网页演示先看效果
- [Leica M Darkroom 暗房 App](../02-工具与修复/leica-m-darkroom.md)：在安卓手机上用 M9 色彩显影 RAW

---

去原仓库点个 Star 支持作者：[OffLineM9](https://github.com/benbaobaoshigemi/OffLineM9) ｜ [AnyCam](https://github.com/benbaobaoshigemi/AnyCam)
