<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/leica-m10-shutter-counter.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/leica-m10-shutter-counter.md">🇪🇸 Español</a></p>

# leica-m10-shutter-counter [M10 工具]

> 机型：M10 ｜ 类型：工具与修复

[返回研究项目列表](../全项目索引.md) ｜ [返回 M10 机型页](../机型/M10.md) ｜ [返回首页](../README.md)

一句话特点：Wi-Fi 只读 M10 快门数：M10 没有 USB 数据口，这是开源查快门数的正道。

| 项目 | 内容 |
|---|---|
| 作者 | @diogodh |
| 原仓库 | https://github.com/diogodh/leica-m10-shutter-counter |
| 许可 | MIT |
| 适用机型 | Leica M10（带 Wi-Fi 的机型；变体适用性待核） |

## 简单介绍

单个 Python 脚本通过 Wi-Fi（PTP/IP，徕卡 App 同款协议）读取快门数、序列号、固件与电量，只读不写，无需额外安装包。相机开 Leica FOTOS 的 WLAN，电脑加入相机热点后运行脚本；相机一次只接受一个客户端，先关手机上的 Leica FOTOS。

## 它能做什么 / 注意事项

- 能做什么：二手验机查 M10 快门数，不用送修、不用拆机。
- 注意事项：计数不含 Live View 快门动作，实际快门动作会更多；读数只作使用强度参考。

## 相关项目

- [M10](../机型/M10.md)

---

去原仓库点个 Star 支持作者：https://github.com/diogodh/leica-m10-shutter-counter
