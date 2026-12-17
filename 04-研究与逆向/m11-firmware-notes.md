<p align="center">🇨🇳 中文 | <a href="../en/04-research/m11-firmware-notes.md">🇬🇧 English</a> | <a href="../es/04-investigacion/m11-firmware-notes.md">🇪🇸 Español</a></p>

# m11-firmware-notes [M11 研究]

> 机型：M11 ｜ 类型：研究与逆向

[返回研究项目列表](../全项目索引.md) ｜ [返回 M11 机型页](../机型/M11.md) ｜ [返回首页](../README.md)

一句话特点：M11 固件逆向笔记与工具：.FW 容器、完整性校验、JPEG 色彩管线表，仓库不含任何固件二进制。

| 项目 | 内容 |
|---|---|
| 作者 | @matnetik |
| 原仓库 | https://github.com/matnetik/m11-firmware-notes |
| 许可 | MIT |
| 适用机型 | Leica M11 / M11 Monochrom（作者基于其固件分析；其他变体待核） |

## 简单介绍

作者以只读分析拆解 M11 固件：.FW 容器结构与哈希链、直出 JPEG 色彩与降噪管线表、镜头暗角表解码，并提供解包、编辑与重打包工具。仓库只有研究发现与工具，不分发徕卡原厂固件，也不分发改版固件。作者记录改版曾在一台机器上实机刷入启动。

## 它能做什么 / 注意事项

- 能做什么：离线研究自己下载的固件包结构与色彩表；理解部分更新与全量刷写的差别。
- 注意事项：改版刷机有变砖与保修风险，不推荐普通用户刷；全量改版刷写会重写系统，断电或构建错误可能导致无法开机且无自动回滚。只看研究结论最稳妥。

## 相关项目

- [M11](../机型/M11.md)

---

去原仓库点个 Star 支持作者：https://github.com/matnetik/m11-firmware-notes
