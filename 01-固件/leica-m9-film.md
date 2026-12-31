<p align="center">🇨🇳 中文 | <a href="../en/01-firmware/leica-m9-film.md">🇬🇧 English</a> | <a href="../es/01-firmware/leica-m9-film.md">🇪🇸 Español</a></p>

# leica-m9-film 胶片滤镜固件 [M9 固件]

> 机型：M9 ｜ 类型：固件 ｜ 标签：色彩、社区

[返回社区固件列表](README.md) ｜ [返回 M9 机型页](../机型/M9.md) ｜ [返回首页](../README.md)

一句话特点：给 M9 加胶片滤镜的社区固件，滤镜文件放 SD 卡 FILM 文件夹、菜单里选，换滤镜不用重刷；本页只介绍并链接回原仓库，不镜像、不转存任何固件文件。

| 项目 | 内容 |
|---|---|
| 作者 | @ZexinLiu725 |
| 原仓库 | https://github.com/ZexinLiu725/leica-m9-film |
| 许可 | MIT（作者 2026-12-18 已补 LICENSE）；源码在原仓库 src/film-sd/ 与 tools/，宣发图在 promo/，构建说明见 BUILDING.md；上游 Pro Max 许可证保留在 third-party/ |
| 适用机型 | Leica M9（作者说明范围；M9-P / M-E / M Monochrom 未见验证，待核） |
| 地基 | 基于 LiJianle 的 [Leica M9 Pro Max 增强固件](Leica-M9-Pro-Max.md)，作者在原仓库致谢说明菜单、白平衡、JPEG 与 Profile 联动源于此 |
| 版本 | RC40 修订版（2026-12-31 核查；地基 Pro Max v1.4；作者已实机验证、只推荐此版；RC36.5 已于 2026-12-29 撤下，已刷的建议升级 RC40 或回退 RC24） |
| 下载 | [RC40 修订版（作者推荐）](https://github.com/ZexinLiu725/leica-m9-film/releases) ｜ [RC24（上一正式版）](https://github.com/ZexinLiu725/leica-m9-film/releases/tag/RC24) ｜ [RC23-C2（内置胶片的最后一个版本）](https://github.com/ZexinLiu725/leica-m9-film/releases/tag/RC23-C2) |

## 简单介绍

作者在 Pro Max 地基上外置胶片滤镜：GR 正片（多档强度）、GR 负片、Kodak 5207、Kodak TX400、Kodak UM400 等色彩做成 .M9F 文件放 SD 卡 FILM 文件夹，开机扫描、菜单选择，增删文件即可换滤镜。作者自述正片色彩参照理光 GR 实机同场拟合、仍在打磨，效果以原仓库说明与样片为准。

## 它能做什么 / 注意事项

- 能做什么：M9 直出 JPEG 带胶片色彩，滤镜外置免重刷。
- 注意事项：刷改版固件有变砖与保修风险，刷前满电、备好官方固件卡回滚，步骤看[M9 / M Monochrom 固件升级步骤](../03-指南与自查/固件升级步骤.md)；下载与刷入说明一律以作者原仓库为准，本社区不提供固件文件下载。
- 许可状态：MIT 开源，本页只介绍并链接回原仓库，不镜像固件文件。
- RC40 新增 JPG 画幅裁切（1:1/16:9/21:9/4:3/3:2，仅裁 JPG）、速览/回放统一裁切边界、5219 红条修复、C 档/自拍档胶片预设与切档显示修复、一键判焦；C 档/自拍档旧预设需重新保存一次。
- RC24 起零内置胶片：8 款胶片全部外置，须把 FILM 文件夹整个拷到 SD 卡根目录；红晕不生效问题已修复。想要内置胶片的，内置胶片的最后一个版本是 RC23-C2，下载链接见上表。

## 相关项目

- [Leica M9 Pro Max 增强固件](Leica-M9-Pro-Max.md)
- [Leica-M-FilmLab 胶片风格固件 [M9/MM 固件]](Leica-M-FilmLab-胶片固件.md)

---

去原仓库点个 Star 支持作者：https://github.com/ZexinLiu725/leica-m9-film
