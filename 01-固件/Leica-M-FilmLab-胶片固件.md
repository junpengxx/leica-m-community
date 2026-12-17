<p align="center">🇨🇳 中文 | <a href="../en/01-firmware/Leica-M-FilmLab.md">🇬🇧 English</a> | <a href="../es/01-firmware/Leica-M-FilmLab.md">🇪🇸 Español</a></p>

# Leica-M-FilmLab 胶片风格固件 [M9/MM 固件]

> 机型： M9 / M Monochrom ｜ 类型：固件 ｜ 标签：色彩、社区

[返回社区固件列表](README.md) ｜ [返回首页](../README.md)
关键词：胶片滤镜、胶片模拟、直出、黑白、彩色、TMax、Tri-X、Portra、Ektar、Gold200

一句话：把多款胶片色彩做进 M9 / M Monochrom 菜单里，选档位即可直出，
官方 Standard 档保留。

| 项目 | 内容 |
|---|---|
| 作者 | shanleiguang |
| 原仓库（下载去这里） | https://github.com/shanleiguang/Leica-M-FilmLab |
| 许可证 | 2026-12-12 核查时原仓库未见 LICENSE 文件；本仓只做介绍与链接，不转存固件文件，使用条款以作者说明为准 |
| 基础固件 | M9 基于官方 1.216；MM（M Monochrom CCD 一代，作者 README 标注 Typ 220）基于官方 1.022。MM 只有黑白版，没有彩色版 |
| 风险等级 | 刷机类。务必保留官方固件用于回滚 |

## 版本（作者原仓库 2026-12-12 核对）

| 机型 | 版本 | 内容 | 安装文件 |
|---|---|---|---|
| M9 | v0.1_bw01 | 4 款黑白胶片，彩色保持官方 | m9-1_216_v01_bw01.upd |
| M9 | v0.1_color01 | 4 款彩色胶片 | m9-1_216_v01_color01.upd |
| M9 | v0.1_combined | 4 款黑白 + 4 款彩色 + Vintage | m9-1_216_v01_combined.upd |
| MM | v0.1_mm01 | 4 款黑白胶片 | Mm-1_022_v01_mm01.upm |

校验和以作者原仓库公布的 SHA-256 为准，下载后请核对。

## 胶片档位（M9 合并版）

在相机 Contrast 档位里选；彩色时 Saturation 选同一个名字，
黑白时 Saturation 选 B&W / Vintage。

| Contrast | 彩色 | 黑白 |
|---|---|---|
| Gold/TM | Gold200 | T-Max 100 |
| Portra/3200 | Portra400 | Delta 3200 |
| Standard | 官方 | 官方 |
| Ektar/5222 | Ektar100 | Double-X 5222 |
| VS/TriX | E100VS | Tri-X 400 |

MM 版在 Contrast 档位里选（作者 README 菜单表）：

| Contrast | 胶片 |
|---|---|
| Low | FP4 Plus |
| Med-low | Acros 100 II |
| Standard | 官方 |
| Med-high | Double-X 5222 |
| High | Tri-X 400 |

效果样片见作者原仓库。

## 安装与回滚（作者说明摘要）

1. 先保留官方固件文件（M9：m9-1_216.upd；MM：Mm-1_022.upm）用于回滚。
2. 从作者原仓库下载所选版本，改名为官方文件名（M9 改为 `m9-1_216.upd`，
   MM 改为 `Mm-1_022.upm`）。
3. 放到 SD 卡根目录（最外层，不要放进文件夹）。
4. 相机里 SET → Firmware → Update。
5. 回滚：把官方固件文件放回卡根目录，同样走 SET → Firmware → Update。

刷机前满电、确认机型与基础固件版本；刷机风险自负（作者免责声明同此）。

## 相关项目

- [官方固件下载](官方固件下载.md)：刷机前先备好官方固件，回滚要用（MM 官方 1.022 在官网下载区，本仓不转存 .upm）
- [M Monochrom 使用要点](../03-指南与自查/M-Monochrom使用要点.md)：MM 与 M9 不同的地方
- [leica-m9-firmware 完全逆向](../04-研究与逆向/leica-m9-firmware.md)：改色彩的理论基础：固件里的色彩矩阵与曲线
- [LeicaHacks 固件解包](../04-研究与逆向/leicahacks.md)：解包原厂固件的早期工具

## 版权

本固件为作者 shanleiguang 的作品，本页仅作中文介绍与链接。
Leica、M9、M Monochrom 及各胶片名称为各自所有者的商标。
