<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/libgphoto2.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/libgphoto2.md">🇪🇸 Español</a></p>

# libgphoto2 联机库 [M9 工具]

> 机型：M9 ｜ 类型：工具与修复

[返回修复工具列表](README.md) ｜ [返回首页](../README.md)
关键词：联机拍摄、USB、PTP、遥控、gphoto2、开源

一句话特点：开源的相机联机库，支持列表里有 M9——想用电脑连 M9
传图、遥控拍摄，这是目前唯一成熟的开源路径。

| 项目 | 内容 |
|---|---|
| 作者 | gphoto 项目（社区维护） |
| 原仓库 | https://github.com/gphoto/libgphoto2/ |
| 许可 | LGPL-2.1 |
| 类型 | 联机库（给软件用的底层库，不是开箱即用的 App） |
| 适用 | M9 在支持列表内（Image Capture、Configuration）；Unix 类系统，主要在 Linux 上使用，Windows 不支持 |

## 简单介绍

M9 没有官方联机软件。libgphoto2 是开源社区维护了多年的相机联机库：
很多 Linux 上的相机软件（以及命令行工具 gphoto2）都靠它跟相机说话。
它走 USB/PTP 协议，支持列表明确包含 M9。

用人话说：它不是一个装好就能点的软件，而是「零件」。
普通用户想联机，要么用基于它的现成软件，要么用命令行 gphoto2；
开发者则可以直接调用它做自己的联机工具。

能做什么（以 M9 实际支持程度为准，联机功能通常只到传文件/遥控快门
这一层，不刷机、不改相机内部数据）：
- 把照片从相机直接传到电脑
- 电脑遥控释放快门（联机拍摄的基础）
- 读取相机基本信息

适合谁：开发者、愿意折腾命令行的普通用户。
只想在 Windows 上开箱联机，看相关项目里的 M9 USB-Tethertool。

## 注意事项

- 这是库不是 App：先想清楚你要用哪个上层软件或命令行，再装。
- M9 的 PTP 支持深度有限：能传图、能遥控，不等于能改设置、
  更不等于能刷固件。刷机请走 SD 卡正规流程。
- 本仓只放介绍与原仓库链接，不搬运代码；下载与文档去原仓库。

## 相关项目

- [M9 USB-Tethertool 联机工具](M9-USB-Tethertool联机工具.md)：Windows 开箱联机方案，和这个开源库二选一
- [leica-m9-research-public 机身内部](../04-研究与逆向/leica-m9-research-public.md)：研究 M9 的 USB/PTP 接口本身

## 版权声明

本项目为 gphoto 社区作品，版权归原作者所有，许可 LGPL-2.1。
本页为社区介绍，使用与下载请走原仓库；作者如需认领、更新或下架，请联系维护者。
