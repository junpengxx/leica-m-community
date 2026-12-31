<p align="center">🇨🇳 中文 | <a href="../en/02-tools-repair/README.md">🇬🇧 English</a> | <a href="../es/02-herramientas-reparacion/README.md">🇪🇸 Español</a></p>

# 工具与修复

[返回首页](../README.md) ｜ [全项目索引](../全项目索引.md) ｜ 双轴分类：机型（M8/M9 家族/M240/M10/M11/跨机型/其余机型〔胶片 M/SL/Q〕）× 类型（固件/工具与修复/指南与自查/研究与逆向/资料与链接）

| 名称 | 机型 | 类型 |
|---|---|---|
| [CornerFix 广角偏色校正 M8/M9 工具](CornerFix广角偏色校正.md) | 跨机型（M8/M9） | 工具与修复 |
| [FixBadPixels 后期坏点修复 M9 工具](FixBadPixels后期修复.md) | M9 | 工具与修复 |
| [M9 USB-Tethertool 联机工具 M9 工具](M9-USB-Tethertool联机工具.md) | M9 | 工具与修复 |
| [M9 亮点坏线简单修复工具](M9亮点坏线简单修复工具.md) | M9 | 工具与修复 |
| [⭐ 板载法：M9 亮点、黑点、坏线修复工具](M9亮点黑点坏线修复工具.md) | M9 | 工具与修复 |
| [leica-m-darkroom M9 色彩工具](leica-m-darkroom.md) | M9 | 工具与修复 |
| [leica-m10-shutter-counter M10 工具](leica-m10-shutter-counter.md) | M10 | 工具与修复 |
| [leica-m240-shutter-counter M240 工具](leica-m240-shutter-counter.md) | M240 | 工具与修复 |
| [libgphoto2 联机库 M9 工具](libgphoto2联机库.md) | M9 | 工具与修复 |
| [M11ShutterCount M11 工具](m11-shutter-count.md) | M11 | 工具与修复 |
| [m8raw2dng M8 工具](m8raw2dng.md) | M8 | 工具与修复 |
| [m8raw2dng2 M8 工具](m8raw2dng2.md) | M8 | 工具与修复 |
| [msetter M11 工具](msetter.md) | M11 | 工具与修复 |
| [uncoded 镜头元数据修正 M9 工具](uncoded镜头元数据修正.md) | M9 | 工具与修复 |
| [M9 卡上坏点表 + 增强固件（方法二）](卡上坏点表增强固件.md) | 跨机型（M9） | 工具与修复 |
| [M9 机内坏点修复：两种方法](机内坏点修复两种方法.md) | 跨机型（M9） | 工具与修复 |
| [godox-m6-ttl 胶片 M 工具](godox-m6-ttl.md) | 胶片 M | 工具与修复 |
| [leica-sl-shutter-counter SL 工具](leica-sl-shutter-counter.md) | SL | 工具与修复 |
| [Q3Looks Q 工具](q3looks.md) | Q | 工具与修复 |
| [Q3Remote Q 工具](q3remote.md) | Q | 工具与修复 |
| [leica-q3-profile-editor Q 工具](leica-q3-profile-editor.md) | Q | 工具与修复 |
| [（工具名）](模板-修复工具页.md) | 跨机型（模板） | 工具与修复 |

---


[返回首页](../README.md) ｜ 关键词：亮点修复、坏点、坏线、热像素、红点、竖线、屏蔽

照片里有固定位置的亮点、红点或竖线，多半是 CCD 坏点/坏线。
这里收录社区作者做的小工具，帮你处理这类问题。

## 先分清两类工具

| 类型 | 做什么 | 风险 |
|---|---|---|
| 后期修复工具 | 在电脑上处理已拍的 DNG/JPEG，把坏点/坏线修掉 | 低：不碰相机，先备份原图 |
| 机内屏蔽工具 | 把坏点坐标写进相机/固件，以后拍的照片自动避开 | 高：动相机内部数据，操作前看清说明与回滚方法 |

不确定自己是哪种问题：先看 [M9 家族 CCD 脱膜自查](../03-指南与自查/CCD脱膜自查.md)
区分脱膜斑点和坏点；固定位置的红/白亮点、高 ISO 更明显、甚至拖成竖线，
更像坏点/坏线。

## 重点条目

下表只列重点条目——工具全表见本页顶部表格。

| 工具 | 作者 | 类型 | 适用系统 | 下载 | 状态 |
|---|---|---|---|---|---|
| [机内坏点修复：两种方法（总览）](机内坏点修复两种方法.md) | 社区整理 | 机内屏蔽两条路线对比：固定表写入 vs 卡上坏点表+增强固件 | — | 见两法详情页 | 已收录 |
| ⭐ [板载法：M9 亮点、黑点、坏线修复工具](M9亮点黑点坏线修复工具.md) | @junpengxx | 机内屏蔽（板载法） | — | 已下架，见详情页 | 已下架 |
| [方法一：M9 亮点坏线简单修复工具](M9亮点坏线简单修复工具.md) | @达不溜先森（小红书） | 机内屏蔽（写坏点表，高风险） | Win/macOS/Linux 浏览器本地运行 | 🔴 **链接暂停（作者维护中）** · 🔴 **下载暂停（作者维护中）** | 暂停（链接/下载暂停，作者维护中） |
| [方法二：卡上坏点表 + 增强固件](卡上坏点表增强固件.md) | 社区整理 | 机内屏蔽（卡上坏点表，不动校准档案） | 增强固件机内菜单 | 见详情页说明 | 已收录 |
| [FixBadPixels 后期坏点修复](FixBadPixels后期修复.md) | Eric Chan | 后期修复（修已拍 DNG，低风险） | 仅 Mac（Intel 64 位，老系统时代测试，现代 macOS 待核） | 作者原链接：[文档 PDF](https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.pdf) · [下载 ZIP](https://people.csail.mit.edu/ericchan/tmp/FixBadPixels.zip) | 已收录 |
| [libgphoto2 联机库](libgphoto2联机库.md) | gphoto 项目 | 联机库（USB/PTP 传图遥控，支持 M9） | Unix 类系统（主要 Linux） | [GitHub 原仓库](https://github.com/gphoto/libgphoto2/) | 已收录 |
| [M9 USB-Tethertool 联机工具](M9-USB-Tethertool联机工具.md) | Tobias Spranger | 联机拍摄（Windows + Lightroom 组件） | Windows 11 | [作者原页面](https://tobiasspranger.substack.com/p/56-leica-m9-tethering-how-to-tether) | 已收录 |
| [CornerFix 广角偏色校正](CornerFix广角偏色校正.md) | Sandy McGuffog | 后期校正（广角边缘红青偏色，平场修正） | Windows / Mac（Intel） | [作者原页面](https://sites.google.com/site/cornerfix/) | 已收录 |
| [uncoded 镜头元数据修正](uncoded镜头元数据修正.md) | @arthursoares | 后期修正（改回借码写错的 DNG 镜头型号） | macOS 14+（M8/M9 未明说实测） | [GitHub 原仓库](https://github.com/arthursoares/uncoded) | 已收录 |

## 收录原则（版权）

- 每个工具一页：作者、原发布链接、版权声明、版本、文件大小、校验和、
  使用步骤（配图）、效果前后对比、已知问题。
- **声明版权不等于有转载权。** 文件转存到本仓库前，先取得作者明确同意；
  没联系上或未获同意的，只放介绍和作者原链接（包括百度网盘原链接），不搬运文件。
- 作者本人想认领、更新或下架自己的工具：开 issue 联系维护者，优先处理。

## 想投稿你的工具？

看 [投稿与纠错](../CONTRIBUTING.md)，或按
[模板-修复工具页](模板-修复工具页.md) 把信息发给维护者。
