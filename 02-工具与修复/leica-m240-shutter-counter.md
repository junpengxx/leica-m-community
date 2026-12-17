<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/leica-m240-shutter-counter.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/leica-m240-shutter-counter.md">🇪🇸 Español</a></p>

# leica-m240-shutter-counter [M240 工具]

> 机型：M240 ｜ 类型：工具与修复

[返回研究项目列表](../全项目索引.md) ｜ [返回 M240 机型页](../机型/M240.md) ｜ [返回首页](../README.md)

一句话特点：USB 只读 M240 快门数，M240 区第一个专属开源项目。

| 项目 | 内容 |
|---|---|
| 作者 | @diogodh |
| 原仓库 | https://github.com/diogodh/leica-m240-shutter-counter |
| 许可 | MIT |
| 适用机型 | Leica M (Typ 240)（作者标注；家族其他机型待核，未真机测试） |

## 简单介绍

M240 的快门数不在普通菜单里，藏在调试/服务接口后。这个单文件 Python 脚本经 USB 用 PTP 只读命令读出快门数、序列号、固件与上弦计数。需要 pyusb/libusb。

## 它能做什么 / 注意事项

- 能做什么：二手验机查 M240 快门数。
- 注意事项：作者自述未真机测试，读数与兼容性未经实机验证；先用 --raw 看原始数据核对，不要把读数当唯一依据。只发送只读命令。

## 相关项目

- [M240](../机型/M240.md)

---

去原仓库点个 Star 支持作者：https://github.com/diogodh/leica-m240-shutter-counter
