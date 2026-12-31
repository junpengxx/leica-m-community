<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/godox-m6-ttl.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/godox-m6-ttl.md">🇪🇸 Español</a></p>

# godox-m6-ttl [胶片 M 工具]

> 机型：胶片 M ｜ 类型：工具与修复

[返回工具与修复列表](README.md) ｜ [返回其余机型](../机型/其余机型.md) ｜ [返回首页](../README.md)

一句话特点：给神牛 iT30Pro L（徕卡版）闪光灯刷固件，在胶片 M6 TTL（及美能达 CLE）上实现真胶片 TTL 闪光测光。

| 项目 | 内容 |
|---|---|
| 作者 | @sconner1337 |
| 原仓库 | https://github.com/sconner1337/godox-m6-ttl |
| 许可 | PolyForm 非商业许可 |
| 适用机型 | 胶片 Leica M6 TTL；美能达 CLE（A 档）；神牛 iT30Pro L（徕卡版）闪光灯 |
| 核查日期 | 2026-12-31 |

## 简单介绍

闪光在曝光中由胶片面反射测光、达到量后关断，是胶片机真正的 TTL 闪光测光；上一个能做到这件事的是 2009 年的 SF 58。固件经 USB 用神牛官方更新程序刷入闪光灯，可回原厂固件。在 M6 TTL 上，它能读机身 ISO，闪光补偿 -3~+3，屏显 f/2~f/16 的闪光距离，取景器里有就绪灯；2026-12-26 首发，作者已在 M6 TTL 上实机拍胶片验证。

## 注意事项

- 美能达 CLE 上是 A 档真 TTL：传感器实测能关断闪光，但尚未实拍胶片验证，不要当已验证结论。
- 刷的是闪光灯固件、不是相机固件；刷入前先看原仓库说明，确认回原厂的路径。

## 相关项目

- [rangefinder](../04-研究与逆向/rangefinder.md)：M8 及其他 M 胶片机研究资料集
- [其余机型](../机型/其余机型.md)：胶片 M / SL / Q 项目入口

---

去原仓库点个 Star 支持作者：https://github.com/sconner1337/godox-m6-ttl
