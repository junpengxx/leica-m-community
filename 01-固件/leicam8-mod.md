<p align="center">🇨🇳 中文 | <a href="../en/01-firmware/leicam8-mod.md">🇬🇧 English</a> | <a href="../es/01-firmware/leicam8-mod.md">🇪🇸 Español</a></p>

# LeicaM8-mod [M8 固件]

> 机型：M8 ｜ 类型：固件 ｜ 标签：社区

[返回研究项目列表](../全项目索引.md) ｜ [返回首页](../README.md)

**一句话特点：给徕卡 M8 的机内 JPG 加上 Kodachrome 64 和 Portra 160 两种胶片外观，拍完不用修图就带胶片味。**

| 项目 | 内容 |
|---|---|
| 作者 | @lukebaze |
| 原仓库 | [lukebaze/LeicaM8-mod](https://github.com/lukebaze/LeicaM8-mod) |
| 许可 | MIT（原仓库徽章标注） |
| 适用机型 | 徕卡 M8，固件 2.014（作者在一台 M8 上实测；M8.2 是否适用，原仓库未说明） |

## 简单介绍

M8 直出的 JPG 颜色是徕卡原厂那一套。这个项目改的是相机内部生成 JPG 时用的色彩表，把其中两个色彩空间档位换成胶片外观：选 Adobe RGB 出 Kodachrome 64（柯达经典反转片，颜色浓郁），选 ECI RGB 出 Portra 160（柯达人像负片，肤色柔和），选 sRGB 还是徕卡原厂颜色，sRGB 再把饱和度调到低就是黑白。两种胶片外观是作者按柯达官方数据表建模算出来的，不是凭感觉调的滤镜。

它还能和 14-bit DNG 补丁合并刷入。14-bit DNG 就是记录更多明暗层次的原始文件（16384 级，而 M8 原厂 DNG 只有 256 级），后期拉暗部、压高光时更不容易断层。合并后一次刷机同时得到：两种胶片 JPG、徕卡原厂颜色、黑白，以及 14-bit 原始文件。

适合谁：喜欢 M8 直出、又想要胶片感、不想每张都进 Lightroom 调色的人。不适合完全不想碰刷机的人——这毕竟是往相机里刷非官方固件。

## 它能做什么

- 机内 JPG 三种外观切换：徕卡原厂（sRGB）、Kodachrome 64（Adobe RGB）、Portra 160（ECI RGB），外加黑白（sRGB + 低饱和度）。
- 可与 gasdevmco 的 14-bit DNG 补丁合并：每张同时出 JPG 和 14-bit 原始文件（.RAW，Lightroom 可直接打开，其他软件改后缀为 .DNG）。
- 用户预设 1–3 可以分别存好三种外观和曝光补偿，拍摄时一键切换（预设 0 是出厂默认，存不了）。
- 还能从 SD 卡加载更多外观文件（.LUT），关机后失效，Kodachrome / Portra / 黑白不受影响。

注意：胶片外观只在 JPG 里，原始文件还是原始数据。Adobe RGB 和 ECI RGB 的 JPG 要用支持色彩管理的软件看（Lightroom、系统相册、浏览器都可以）；发到不支持的 App 前先转成 sRGB，不然颜色会发灰。

## 怎么用与注意事项

开始之前要准备：M8 一台（固件 2.014）、官方 2.014 固件文件（原仓库不附带徕卡固件，需要自己备）、电脑上能运行 Python 3（用来把补丁打进官方文件、生成刷机文件）。具体构建命令和预设参数见原仓库 README，照着抄即可，不需要会编程。

刷机风险与回滚（重要）：

- 这是实验性固件，作者明确写了风险自担，目前只在一台 M8 上实测过。
- 刷之前单独准备一张只放官方 `m8-2_014.upd` 的卡，专门用来刷回原厂——这就是回滚办法。
- 电池充满再刷；刷机约 3 分钟，进度条在 60% 附近会停一会儿，期间不要碰开关、电池和卡。
- 刷完所有设置会被重置，预设要重新存一遍。
- 出问题时先拔电池（不要用开关关机、不要拔卡），开机后把压缩格式设为 JPG fine，再用救援卡刷回官方固件。

## 相关项目

- [m8-firmware-refresh 整合补丁](m8-firmware-refresh.md)：整合补丁已把胶片外观等功能合到一起
- [leica-m8-firmware 14-bit DNG 补丁](leica-m8-firmware.md)：14-bit DNG 补丁，可与胶片外观合并刷入
- [Leica-M-FilmLab 胶片风格固件 [M9/MM 固件]](Leica-M-FilmLab-胶片固件.md)：M9 上的同类胶片风格固件

## 支持作者

觉得有用，去原仓库给作者点个 Star：[lukebaze/LeicaM8-mod](https://github.com/lukebaze/LeicaM8-mod)
