<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/m8raw2dng.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/m8raw2dng.md">🇪🇸 Español</a></p>

# m8raw2dng [M8 工具]

> 机型：M8 ｜ 类型：工具与修复

[返回研究项目列表](../全项目索引.md) ｜ [返回首页](../README.md)

**一句话特点：最早的 M8 RAW 转 DNG 工具（Mac 拖放版），把维修模式的 14-bit 数据转成能修图的 DNG。**

| 项目 | 内容 |
|---|---|
| 作者 | @BlackCursive（仓库维护者；原程序作者为 Arvid Kuehl，见下） |
| 原仓库 | [BlackCursive/m8raw2dng](https://github.com/BlackCursive/m8raw2dng) |
| 许可 | 原仓库未说明 |
| 适用机型 | 徕卡 M8（诊断模式 RAW 文件；M8.2 是否适用，原仓库未说明） |

## 简单介绍

背景和 m8raw2dng2 一样：M8 隐藏的维修模式能吐出传感器完整的 14-bit 数据（记录更多明暗层次，16384 级，原厂 DNG 只有 256 级），但 .RAW 文件主流修图软件打不开，要先转成 DNG。

这个工具是这条路线的开创者：Arvid Kuehl 最早写了 m8raw2dng 把 .RAW 转成 DNG，社区用了很多年，后来才有净室重写的 m8raw2dng2（不看原代码重新实现）。本仓库是 @BlackCursive 维护的 Mac 版：一个 AppleScript 拖放小工具（droplet），把文件拖上去就转换；他改过脚本，让它在当前文件夹里工作，整个文件夹可以随身带走，不用像旧版那样先改脚本指定路径。仓库里附带示例 RAW 文件可以试。

原仓库说这个转换在低光下特别有用：M8 平时一般不拍过 ISO 640，转换后的文件 ISO 2500 也能用（作者说法，效果因人而异）。

适合谁：用 Mac、想要最简单拖放操作的人，或者想了解这个工具历史的人。新手更推荐 m8raw2dng2：开源、跨平台、有图形界面、功能更多，输出和这个原版一致。

## 它能做什么

- 把 M8 维修模式的 .RAW（16-bit 容器装 14-bit 数据）转成 DNG。
- Mac 上拖放使用，在当前文件夹内完成转换，文件夹可整体搬走。

功能细节（参数、校正选项等）原仓库未说明，仓库只有一个 README 和 Mac 压缩包。

## 怎么用与注意事项

先在相机上拍出 .RAW（维修模式按键顺序）：右键 4 次、左键 3 次、右键 1 次、按 SET，进压缩菜单选「JPG fine+RAW」。相机一关机或休眠，这个设置就变回 JPG fine，下次要重新按一遍。

电脑端：Mac 版拖放工具，不用装 Python。第一次打开若提示「无法打开，因为无法验证开发者」，按住 Option 键点文件选「打开」，再点一次「打开」即可。支持的 macOS 版本原仓库未说明，老系统和新系统都建议先拿仓库附带的示例文件试转一遍，确认能用再处理自己的照片。

转换在电脑上生成新文件，不动相机、不刷机，风险主要在维修模式本身：这是未公开功能，进入风险自担，里面的诊断项别乱动。

## 相关项目

- [m8raw2dng2](m8raw2dng2.md)：净室重写版，优先用这个

## 支持作者

觉得有用，去原仓库给作者点个 Star：[BlackCursive/m8raw2dng](https://github.com/BlackCursive/m8raw2dng)
