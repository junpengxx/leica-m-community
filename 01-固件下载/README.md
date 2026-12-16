<p align="center">🇨🇳 中文 | <a href="../en/01-firmware/README.md">🇬🇧 English</a> | <a href="../es/01-firmware/README.md">🇪🇸 Español</a></p>

# 01 · 固件下载

[返回首页](../README.md) ｜ 关键词：固件下载、1.216、1.210、1.202、M Monochrom、1.022、升级、upd、upm

## 先看这里

- 最新版是 **1.216**（2017-11-29），M9 / M9-P / M-E 都能用。
- M Monochrom（CCD 一代）是另一套固件，最新 **1.022**（2017-11-29），
  文件后缀 .upm，与 M9 的 .upd 不通用，见下「M Monochrom 固件」。
- 升级步骤看：[固件升级步骤](../04-新手指南/固件升级步骤.md)，照着做就行。
- 2026-12-11 实测：徕卡官网下载区**还能下到 1.202、1.210、1.216**
  三个版本的固件文件（.upd，约 8.8–8.97 MB）：
  [徕卡官网下载区（M9 & M9-P）](https://leica-camera.com/en-US/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_topic=1074&page=4)
  官网还能下的时候，优先下官网的。

> **固件文件已收录进本仓库**（Releases 下载区，2026-12-11 从徕卡官网取得原文件存档）：
> [1.216](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_216.upd) · [1.210](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_210.upd) · [1.202](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_202.upd) · [1.196](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_196.upd) · [MM 1.022](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/Mm-1_022.upm) · [M8 2.024](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m8-2_024.upd) · [M8 2.014](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m8-2_014.upd)。
> 固件版权归徕卡所有，本仓仅作社区存档；如权利方要求下架将配合移除。
> 下载后请核对下表 SHA-256。

## 版本全表

| 版本 | 日期 | 改了什么（一句话） | 文件 |
|---|---|---|---|
| 1.002 | 2009-09-09 | 初始版本 | 无 |
| 1.116 | 2010-03-15 | 放大/格式化变快，SD 卡兼容，广角偏色与暗角修正，修多个小毛病 | 无 |
| 1.138 | 2010-08-06 | SDHC 兼容改善，自动白平衡改善，用户预设保存改善，自动关机 bug 修复 | 无 |
| 1.162 | 2011-06-15 | 广角镜头色彩均匀性，系统稳定性 | 无 |
| 1.174 | 2011-11-08 | 修某些新存储卡的兼容问题（当时部分闪迪 UHS-I 卡仍不推荐） | 无 |
| 1.176 | 2011-12-06 | 当时在售的闪迪卡均已做兼容测试（不保证此后同名新卡） | 无 |
| 1.196 | 2012-07-23 | SD 卡兼容再改进，支持 APO-Summicron-M 50 f/2 ASPH 识别，电源管理 | [m9-1_196.upd](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_196.upd) 9,231,320 字节<br>SHA-256 `f659a72709b9cf259522e3b1f829a2410bf15417820dc15d6c9b1d6eed3719a5` |
| 1.202 | 2014-11-15 | 支持 Summarit-M 35/50/75/90 f/2.4 镜头识别 | [m9-1_202.upd](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_202.upd) 9,228,516 字节<br>SHA-256 `7f7bc56cc8444da507823b101afd682d40a8f612a049f99f5657900b7ebb2628` |
| 1.210 | 2016-11 | 支持 Summaron-M 28 f/5.6 镜头识别 | [m9-1_210.upd](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_210.upd) 9,377,664 字节<br>SHA-256 `4eb7b87f6820a2539facad40327744355687bd5a77936acfb3d7773336d98535` |
| **1.216** | **2017-11-29** | **支持 Thambar-M 90 f/2.2、Noctilux-M 75 f/1.25 ASPH 镜头识别（最新版）** | [m9-1_216.upd](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m9-1_216.upd) 9,407,124 字节<br>SHA-256 `c3d30d7124abe6a3674cf2095719c178454b8773b1454cb70cf54ae468024da4` |

## M Monochrom 固件（CCD 一代）

最新版 **1.022**（2017-11-29，与 M9 的 1.216 同日发布），只加了
Thambar-M 90 f/2.2、Noctilux-M 75 f/1.25 ASPH 两支镜头的识别。
2026-12-12 核对：徕卡官网下载区仍能下到 1.008、1.016、1.022 三个
版本的 .upm 文件（页面标注 5.72 MB）：
[徕卡官网下载区（M 系列）](https://leica-camera.com/en-GB/downloads?download_area_category=1161&download_area_subcategory=1115&field_media_document_language=984&page=3)
在页面里找「Firmware Leica M Monochrom (Firmware 1.022)」一条下载。
官网还能下的时候，优先下官网的；1.022 文件已收录进本仓 Releases（见下表），固件版权归徕卡所有，如权利方要求下架将配合移除。

| 版本 | 日期 | 改了什么（一句话） | 文件 |
|---|---|---|---|
| 1.002 | 2013-06 | Discreet 模式稳定性、法语/意大利语菜单修正、USB 连接稳定性 | 无 |
| 1.008 | 2014-11-15 | 支持 Summarit-M 35/50/75/90 f/2.4 镜头识别（与 M9 1.202 同批） | 官网下载区 |
| 1.016 | 2016-11 | 支持 Summaron-M 28 f/5.6 镜头识别（与 M9 1.210 同批） | 官网下载区 |
| **1.022** | **2017-11-29** | **支持 Thambar-M 90 f/2.2、Noctilux-M 75 f/1.25 ASPH 镜头识别（最新版）** | [Mm-1_022.upm](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/Mm-1_022.upm) 6,001,180 字节<br>SHA-256 `53330385edfbfb9beeffa06645bffa2789e27dda614869107698919464f80ad8` |

注意三件事：

1. MM 固件后缀是 **.upm**，M9 是 .upd，两套不能混用，下载时看清机型；
   也别拿 M Monochrom (Typ 246) 的固件（1.0.x.x / 1.1.0.0）往 CCD 版上刷。
2. 升级步骤与 M9 相同，见 [固件升级步骤](../04-新手指南/固件升级步骤.md)；
   MM 使用要点见 [M Monochrom 使用要点](../04-新手指南/M-Monochrom使用要点.md)。
3. 社区胶片固件 FilmLab 的 MM 版基于官方 1.022，刷机前先从官网
   下好官方 1.022 留作回滚，见
   [Leica-M-FilmLab](../02-社区固件/Leica-M-FilmLab-胶片固件.md)。

## M8 固件

M8 是单独的固件线，最新 **2.024**，与 M9 的 .upd 不能混刷（同为 .upd 后缀，下载时看清机型）。文件已收录进本仓 Releases，固件版权归徕卡所有，如权利方要求下架将配合移除。

| 版本 | 文件 |
|---|---|
| 2.014 | [m8-2_014.upd](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m8-2_014.upd) 5,017,486 字节<br>SHA-256 `99f5254847a92c68086f37b1a4140c359379801b479df12052136abb73f09ed0` |
| **2.024（最新版）** | [m8-2_024.upd](https://github.com/junpengxx/leica-m9-community/releases/download/firmware/m8-2_024.upd) 5,011,306 字节<br>SHA-256 `95dbb319ba6b2d675437853402a8bbabe8e96796b74a52ed325fa5c8b3f68acb` |

## 容易搞混的两件事

1. 论坛里提到的 **1.204**，有多例报告称是换 CCD 传感器后
   售后装上的版本，未见公开发布下载；相关说法未经官方证实（待核）。
2. 固件版本高低**不能**证明传感器换没换过。要判断脱膜，
   看 [CCD 脱膜自查](../05-故障自查/CCD脱膜自查.md)。

## 出处

- 徕卡官网下载区与 1.202 / 1.210 / 1.216 官方更新说明（2026-12-11 核对）。
- 1.002–1.196 的日期与说明来自 Leica Wiki（L-Camera-Forum）。
- 1.202 发布日期：Red Dot Forum 与 Leica Rumors 均于 2014-11-15 报道。
- MM 1.022：徕卡官方更新说明（1.216/1.022 同一份 PDF，Thambar-M 90 f/2.2、
  Noctilux-M 75 f/1.25 ASPH）https://leica-camera.com/sites/default/files/Improvments%20Firmware%20Updates%201_216_1022_en.pdf ；
  发布日期 2017-11-29 见 Red Dot Forum 固件总表与 Leica Rumors 当日报道；
  官网下载区 1.008/1.016/1.022 条目于 2026-12-12 核对。
- MM 1.002 日期：Leica Rumors 记 2013-06-04、ePHOTOzine 与 Photography Blog
  记 2013-06-06，具体日期待核，表中只写月份。1.008/1.016 与 M9 对应版本同批
  发布，见徕卡官方更新说明与 Leica Rumors 报道。
