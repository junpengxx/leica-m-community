<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/leica-sl-shutter-counter.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/leica-sl-shutter-counter.md">🇪🇸 Español</a></p>

# leica-sl-shutter-counter [SL 工具]

> 机型：SL ｜ 类型：工具与修复

[返回工具与修复列表](README.md) ｜ [返回其余机型](../机型/其余机型.md) ｜ [返回首页](../README.md)

一句话特点：从 SL3 RAW 未公开的 MakerNote 标签读出快门计数——徕卡机身不直接显示的数字。

| 项目 | 内容 |
|---|---|
| 作者 | @ClickCalickClick |
| 原仓库 | https://github.com/ClickCalickClick/leica-sl-shutter-counter |
| 许可 | MIT |
| 适用机型 | Leica SL3（读计数）；SL2 / SL2-S / CL（不存计数，只读其他信息） |
| 核查日期 | 2026-12-31 |

## 简单介绍

读一张 SL3 RAW，工具从未公开的 MakerNote 标签里取出机械快门计数、总曝光、电子快门估算、开关机次数，以及机身制造日期、固件与镜头信息。有命令行版（Python、无依赖），也有本地构建的拖放 App。SL2 / SL2-S / CL 不存计数，工具只读其他信息并明确提示，不会编一个数字出来。

## 注意事项

- 计数是开机时的快照，不是拍摄当下实时写入的数字。
- 增量已验证、零点未验证：两次读数之差可信，绝对总数请谨慎看待。

## 相关项目

- [M11ShutterCount](m11-shutter-count.md)：M11 只读快门计数工具
- [leica-m10-shutter-counter](leica-m10-shutter-counter.md)：M10 快门计数工具

---

去原仓库点个 Star 支持作者：https://github.com/ClickCalickClick/leica-sl-shutter-counter
