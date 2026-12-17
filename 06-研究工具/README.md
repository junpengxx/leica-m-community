<p align="center">🇨🇳 中文 | <a href="../en/06-research/README.md">🇬🇧 English</a> | <a href="../es/06-investigacion/README.md">🇪🇸 Español</a></p>

# 06 · 研究项目收录

[返回首页](../README.md) ｜ 关键词：研究、逆向、固件结构、色彩科学、LUT、DCP、开源项目

社区对 M9 的好研究收录在这里：固件逆向、色彩还原、风格 LUT。
都是链接到作者原项目，去原仓库点 Star 支持作者。

## 固件与机身内部研究

| 项目 | 作者 | 是什么 | 做什么 |
| --- | --- | --- | --- |
| <a id="leica-m9-firmware"></a>[leica-m9-firmware](leica-m9-firmware.md) | @jacobjuul | 固件拆解 | ⭐ 目前最完整的 M9 固件拆解：PWAD 容器、1021 字节 XOR 表、CRC-32、20 组色彩矩阵与色调曲线、58 支镜头识别表、双处理器维修控制台；附解包/校验/替换工具与参考显影实现（MIT） |
| <a id="leica-bedrock"></a>[leica-bedrock](leica-bedrock.md) | @DujDDx | M9 模拟器 | ⭐ M9 模拟器：在电脑上运行原厂 1.216 主处理器固件（BF547），带屏幕/按键/虚拟 SD 卡/USB，供维修与保存研究，目标是重建 CCD 坏点重映射等维修知识；不含徕卡固件，需用户自备 1.216 文件（SHA-256 与本仓存档一致）；非商业许可 PolyForm Noncommercial 1.0.0（patches 为 GPL-3.0+）；2026-12-10 创建，中英双语 README。⚠️ 警告：实验用的 `M9DbgCmd.ini` 绝不能插进真机 |
| <a id="leicahacks"></a>[LeicaHacks](leicahacks.md) | @alexhude | 固件解包工具 | 早期 M 固件逆向工具集：`pwadsplit` 解包 M8/M9 固件包，`xortool` 处理 M9 固件 XOR 加密 |
| <a id="leica-m9-research-public"></a>[leica-m9-research-public](leica-m9-research-public.md) | @saramhs5-art | 机身内部研究 | M9/M9-P 1.216 机身内部研究笔记：USB/PTP、维修初始化、存储与 FIS/NOR、常驻接口；只发研究结论与离线工具，不含固件与反汇编 |

## 色彩研究与还原

| 项目 | 作者 | 是什么 | 做什么 |
| --- | --- | --- | --- |
| <a id="offline-m9"></a>[OffLineM9](anycam-offlinem9.md) | @benbaobaoshigemi | RAW 渲染复刻 | 逆向小米 17 Ultra「徕卡一瞬 · M9」的离线 RAW 渲染复刻，含 M9 风格分析与节点核对表 |
| <a id="anycam"></a>[AnyCam](anycam-offlinem9.md) | @benbaobaoshigemi | 色彩移植工具 | 虚拟传感器色彩移植：把 M9 CCD 色彩与黑白、富士胶片模拟等管线移植到任意 RAW（GPL-3.0-or-later） |
| <a id="leica-m9-style-lut"></a>[leica-m9-style-lut](leica-m9-style-lut.md) | @LaowuENT | 色彩 LUT | 从 M9 固件（1.210/1.216）提取的风格 LUT：Capture One ICC、通用 .cube、Lightroom XMP，黑白/老照片/彩色 |
| <a id="leica-m-darkroom"></a>[leica-m-darkroom](leica-m-darkroom.md) | @marvinsir | 手机暗房 App | Android 离线暗房 App：M9 CCD 色彩模型在手机本地显影 RAW，含胶片负片显影与 LUT |
| <a id="m9-simulation"></a>[m9-simulation](m9-simulation.md) | @Starship111-dyx | 色彩模拟 LUT | M9 色彩科学模拟：STD 33 点 .cube LUT（Rec.709）与网页演示 |
| [rangefinder](rangefinder.md) | @yaakovgamliel | 研究资料 | M8 及其他 M 胶片机研究资料集 |

## M10 研究

| 项目 | 作者 | 是什么 | 做什么 |
| --- | --- | --- | --- |
| <a id="leica-m10-toolkit"></a>[leica-m10-toolkit](leica-m10-toolkit.md) | @Issue421 | M10 固件分析工具链 | 只读分析：固件包编解码与离线检查、XPan 画幅、ASC/胶片滤镜、屏幕触控研究；没有固件写入器、不刷机（MIT） |
| <a id="leica-m10-shutter-counter"></a>[leica-m10-shutter-counter](leica-m10-shutter-counter.md) | @diogodh | M10 快门计数工具 | Wi-Fi 只读快门数/序列号/固件/电量；计数不含 Live View 快门动作（MIT） |

## M240 研究

| 项目 | 作者 | 是什么 | 做什么 |
| --- | --- | --- | --- |
| <a id="leica-m240-shutter-counter"></a>[leica-m240-shutter-counter](leica-m240-shutter-counter.md) | @diogodh | M240 快门计数工具 | USB 只读快门数；作者自述未真机测试（MIT） |

## M11 研究

| 项目 | 作者 | 是什么 | 做什么 |
| --- | --- | --- | --- |
| <a id="m11-firmware-notes"></a>[m11-firmware-notes](m11-firmware-notes.md) | @matnetik | M11 固件逆向 | .FW 容器、完整性校验、JPEG 色彩管线表与重打包工具；不含固件二进制，改版刷机有变砖/保修风险（MIT） |
| <a id="msetter"></a>[msetter](msetter.md) | @timoarnall | M11 配置工具 | 大屏配置用户预设并导出 settings.lcse；导入前备份原配置（MIT） |
| <a id="m11-shutter-count"></a>[M11ShutterCount](m11-shutter-count.md) | @halftruths | M11 快门计数工具 | USB-C 只读快门与使用计数；作者实测范围有限（MIT） |
| <a id="leica-m11-ev-lock"></a>[leica-m11-ev-lock](leica-m11-ev-lock.md) | @diversario | M11 AE 锁定补丁研究 | M11-D 曝光锁定时序分析+补丁记录；🔴 改版固件强风险、不推荐普通用户尝试（MIT） |

## 姊妹机型 M8（方法可借鉴）

| 项目 | 作者 | 是什么 | 做什么 |
| --- | --- | --- | --- |
| <a id="leica-m8-atelier"></a>[leica-m8-atelier](leica-m8-atelier.md) | @Metalheadache | M8 固件整合版 | INFO 胶片预设、自动白平衡三档、机身统计、Quick RAW、拨轮 EV/ISO；只链接仓库不镜像完整 UPD（MIT） |
| <a id="leicam8-mod"></a>[LeicaM8-mod](leicam8-mod.md) | @lukebaze | M8 胶片固件 | 给 M8 JPG 管线做 Kodachrome 64 / Portra 160 胶片外观（柯达数据表建模），可与 14-bit DNG 补丁合并刷入 |
| <a id="leica-m8-firmware"></a>[leica-m8-firmware](leica-m8-firmware.md) | @gasdevmco | M8 固件补丁 | M8 社区固件补丁：14-bit DNG、INFO 机身统计、拨轮 EV/ISO 等；不附带徕卡固件、用户自备原厂文件打补丁的模式值得 M9 借鉴 |
| <a id="m8-firmware-refresh"></a>[m8-firmware-refresh](m8-firmware-refresh.md) | @WarsawYing | M8 整合补丁 | M8 2.014 整合补丁：方向键 ISO/白平衡偏移、A/B 双 JPG 外观切换、14-bit DNG，整合 gasdevmco 与 lukebaze 的工作（中英双语文档） |
| <a id="m8raw2dng2"></a>[m8raw2dng2](m8raw2dng2.md) | @botrx555 | RAW 转 DNG 工具 | 净室重写的 Python 工具：把 M8 诊断模式 RAW 转储转成 DNG |
| <a id="m8raw2dng"></a>[m8raw2dng](m8raw2dng.md) | @BlackCursive | RAW 转 DNG 工具 | M8 RAW 转 DNG 工具（早期实现） |

## 相关但不是 M9（防混淆）

- <a id="open-camera-firmware"></a>[open-camera-firmware](https://github.com/iampaulc/open-camera-firmware)（@iampaulc）：
  徕卡支持是 D-Lux / V-Lux / C-Lux 类 Venus 引擎机器及 Q（.quf），与 M9 无关。
- libgphoto2：M9 在 USB/PTP 控制支持列表内（传文件/遥控，不刷机）。

## 收录标准

与 M9 直接相关、有公开成果（代码、文档或数据）、作者可署名。
想推荐项目：开 issue 给链接和一句话理由，见 [投稿与纠错](../CONTRIBUTING.md)。
