<p align="center">🇨🇳 中文 | <a href="../en/04-research/leica-m240-shutter-count-investigation.md">🇬🇧 English</a> | <a href="../es/04-investigacion/leica-m240-shutter-count-investigation.md">🇪🇸 Español</a></p>

# M240 快门计数调查 [M240 研究]

> 机型：M240 ｜ 类型：研究与逆向

[返回研究项目列表](../全项目索引.md) ｜ [返回首页](../README.md)

一句话特点：一篇实测调查——M240 到底有没有可读的终身快门计数，附 M240/M10/M11 隐藏调试菜单的按键组合（作者实机验证）。

| 项目 | 内容 |
|---|---|
| 作者 | @sawysockii |
| 原仓库 | https://github.com/sawysockii/leica-m240-shutter-count |
| 许可 | 原仓库未标注许可（只介绍并链接，不搬运） |
| 适用机型 | Leica M（Typ 240）为主；按键组合另含 M10/M10R、M11（作者称均实机验证可用） |
| 版本 | 2026-12-25 发布（2026-12-31 核查） |

## 简单介绍

作者买了二手 M240，想知道它拍过多少张，于是把固件逐块拆开找计数器：主处理器闪存整份导出（67 MB）里没有终身快门计数；DNG 厂商注释里有个随拍摄递增的数字，但会跳变、回绕，不是终身计数；真正的释放/上弦计数日志在机身控制器自己的存储里，普通用户读不到。仓库附数据、图表、Jupyter 笔记本和固件函数图谱。

对普通用户最有用的是隐藏调试菜单按键组合（作者实机验证）：M240 在 Reset 菜单停在「Reset camera settings?」不要确认，按住 DEL 依次按 ↑→↓←↑，松开再按住 DEL 按 ↑←↓→↑；M10/M11 在主菜单 Camera Information → Regulatory Information 里按住 PLAY 做同样两组（PLAY 每次要长按）。M10/M11 另有 DEBUG Service Menu 组合，见原仓库表格。

## 它能做什么 / 注意事项

- 能做什么：说清 M240 快门计数为什么查不到、各个数字分别是什么；给出 M240/M10/M11 调试菜单入口。
- 注意事项：调试菜单里只看不改，改错设置可能让相机异常，见[服务菜单只看不改](../03-指南与自查/服务菜单只看不改.md)；二手 M240 的真实快门数仍只能靠徕卡售后读取。

## 相关项目

- [leica-m240-shutter-counter](../02-工具与修复/leica-m240-shutter-counter.md)：USB 读快门数工具（作者自述未真机测试）
- [LeicaHacks](leicahacks.md)：M240 固件容器与调试接口逆向，本调查的出发点

---

去原仓库点个 Star 支持作者：https://github.com/sawysockii/leica-m240-shutter-count
