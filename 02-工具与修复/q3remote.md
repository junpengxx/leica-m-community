<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/q3remote.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/q3remote.md">🇪🇸 Español</a></p>

# Q3Remote [Q 工具]

> 机型：Q ｜ 类型：工具与修复

[返回工具与修复列表](README.md) ｜ [返回其余机型](../机型/其余机型.md) ｜ [返回首页](../README.md)

一句话特点：Android USB 有线遥控 Q3（Tether）：实时取景、按快门、远程改曝光参数。

| 项目 | 内容 |
|---|---|
| 作者 | @JWdB9 |
| 原仓库 | https://github.com/JWdB9/Q3Remote |
| 许可 | 无许可证（本页只介绍并链接原仓库） |
| 适用机型 | Leica Q3；Android（USB 有线连接） |
| 核查日期 | 2026-12-31 |

## 简单介绍

手机用 USB 线连 Q3，就能在手机上看实时取景、按快门，并远程改快门速度、光圈、ISO 与曝光补偿。底层走 PTP 加徕卡厂商命令。

## 注意事项

- 快门速度 / 光圈等要远程改，机身对应拨盘须在 A 档。
- APK 需自己构建（GitHub Actions 或 Android Studio），原仓库不直接发成品包。
- 无许可证：本页只介绍并链接原仓库，不搬运文件。

## 相关项目

- [M9 USB-Tethertool 联机工具](M9-USB-Tethertool联机工具.md)：M9 联机拍摄工具
- [libgphoto2 联机库](libgphoto2联机库.md)：USB/PTP 传图遥控库，支持 M9

---

去原仓库点个 Star 支持作者：https://github.com/JWdB9/Q3Remote
