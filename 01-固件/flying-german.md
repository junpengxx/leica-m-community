<p align="center">🇨🇳 中文 | <a href="../en/01-firmware/flying-german.md">🇬🇧 English</a> | <a href="../es/01-firmware/flying-german.md">🇪🇸 Español</a></p>

# Flying German 应用加载器固件 [M9 固件]

> 机型：M9 ｜ 类型：固件 ｜ 标签：应用加载器、社区、仅模拟器验证

[返回社区固件列表](README.md) ｜ [返回 M9 机型页](../机型/M9.md) ｜ [返回首页](../README.md)

一句话特点：基于 Leica M9 Pro Max 的社区固件，给 M9 加应用启动器与第三方应用 SDK，可从 SD 卡热更新 `.M9A` 应用；**目前仅在模拟器中验证、真机未测**。本页只介绍并链接回原仓库，不镜像、不转存任何固件文件。

> ⚠️ **风险提示：v1.0.0 只在模拟器里通过冷启动与回归测试，尚未在任何一台真 M9 上验证。** 作者原仓库明确写明这一点。刷改版固件有变砖与保修风险，未经真机验证的固件风险更高；请等真机测试报告出现后再考虑刷入，不要拿主力机首刷。

| 项目 | 内容 |
|---|---|
| 作者 | @RyanYuFish |
| 原仓库 | https://github.com/RyanYuFish/flying-german |
| 许可 | GPL-3.0（原仓库 LICENSE；源码公开） |
| 适用机型 | Leica M9（作者目标机型）；M9-P / M-E（Typ 220）/ M Monochrom 未见作者说明与验证，待核 |
| 版本 | v1.0.0（2027-01-01 核查；2026-12-31 首个正式发布） |
| 验证状态 | **仅模拟器验证，真机未测**（作者原仓库声明） |
| 下载 | [原仓库 Releases](https://github.com/RyanYuFish/flying-german/releases) |

## 简单介绍

Flying German 在官方 1.216 程序与 Leica M9 Pro Max v1.4 地基上，加了一个双栏应用启动器：从相机原生菜单 `MENU -> Flying German` 打开，界面按 320×240 屏幕排版并跟随相机菜单语言。把 `.M9A` 应用文件放进 SD 卡 `\FLYGERMN\APPS\` 即可热更新安装，卡上版本覆盖固件内置版本。内置系统应用 Pro Max Set 提供动态范围优化、高光重建、高 ISO 降噪、JPEG 质量、增强白平衡、胶片风格、颗粒、日期戳与机内坏点屏蔽等设置。发布包含基础固件、SD 卡包、第三方 SDK（头文件、链接脚本与打包工具，可自己写 `.M9A` 应用）和三个示例应用（PROMAX、HELLO、DOOM，DOOM 的游戏数据文件不含在内）。

## 它能做什么 / 注意事项

- 能做什么：给 M9 一个可扩展的应用平台，第三方可以按 SDK 写机内应用放卡上运行，不必每次重刷整包固件。
- 注意事项：**真机未测是当前最大的不确定性**——模拟器通过不等于真机能开机、能拍摄、能刷回。刷前务必满电、备份照片、备好官方 1.216 回滚，步骤看[M9 / M Monochrom 固件升级步骤](../03-指南与自查/固件升级步骤.md)；下载与刷入说明一律以作者原仓库为准，本社区不提供固件文件下载。
- 许可状态：GPL-3.0 开源，源码在原仓库；本页只介绍并链接回原仓库，不镜像固件文件。

## 相关项目

- [Leica M9 Pro Max 增强固件](Leica-M9-Pro-Max.md)（Flying German 的地基）
- [leica-m9-film 胶片滤镜固件](leica-m9-film.md)
- [Darkroom 9 胶片模拟固件](darkroom-9.md)

---

去原仓库点个 Star 支持作者：https://github.com/RyanYuFish/flying-german
