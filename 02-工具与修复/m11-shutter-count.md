<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/m11-shutter-count.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/m11-shutter-count.md">🇪🇸 Español</a></p>

# M11ShutterCount [M11 工具]

> 机型：M11 ｜ 类型：工具与修复

[返回研究项目列表](../全项目索引.md) ｜ [返回 M11 机型页](../机型/M11.md) ｜ [返回首页](../README.md)

一句话特点：USB-C 连接只读 M11 快门数与使用计数，非官方工具。

| 项目 | 内容 |
|---|---|
| 作者 | @halftruths |
| 原仓库 | https://github.com/halftruths/M11ShutterCount |
| 许可 | MIT |
| 适用机型 | Leica M11（作者实测范围见注意事项） |

## 简单介绍

通过 USB PTP 读取 M11 的快门动作计数、开机次数、工作时长等使用计数，只读不写。需要 Python 与 pyusb/libusb，连接前关掉会占用相机的照片类应用。

## 它能做什么 / 注意事项

- 能做什么：二手验机、估算机身使用强度时查真实快门动作数。
- 注意事项：作者仅在 M11（其测试固件）加 arm Mac 上实测，其他固件与系统组合待核；非徕卡官方工具，使用风险自担。

## 相关项目

- [M11](../机型/M11.md)

---

去原仓库点个 Star 支持作者：https://github.com/halftruths/M11ShutterCount
