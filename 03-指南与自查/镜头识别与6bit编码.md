<p align="center">🇨🇳 中文 | <a href="../en/03-guides-troubleshooting/lens-detection-6bit.md">🇬🇧 English</a> | <a href="../es/03-guias-diagnostico/deteccion-objetivo-6bit.md">🇪🇸 Español</a></p>

# M9 家族镜头识别与 6-bit 编码

[返回首页](../README.md) ｜ 关键词：6-bit 编码、镜头识别、手动选镜头、暗角、UV/IR

> **适用机型：M9 / M9-P / M-E / M Monochrom（CCD 版）。** 四台都有 6-bit 识别和 Auto / Manual / Off 设置，选法相同。差异：M Monochrom 没有彩色滤镜，识别信息只用来修正暗角（另加 EXIF 记录和闪光灯联动），没有边缘偏色可修——下文凡讲偏色、红移、UV/IR 滤镜致偏色的段落，只适用于彩色三台（M9 / M9-P / M-E）；M Monochrom 不要为了偏色去装 UV/IR 滤镜。

**一句话结论：有编码的镜头设 Auto；没编码的老镜头手动选型号，
广角选错会暗角和偏色一起错。**

## 背景：这是干什么的

现代 M 镜头卡口上有 6 个黑白小格（6-bit 编码），机身卡口里
有传感器读出这组黑白图案，再结合镜头拨动的取景框线，
就知道装的是哪支镜头。机身用这个信息做三件事：

1. **修正暗角和边缘偏色**：广角镜头大光圈时最明显。
   注意机身不知道你实际用了多大光圈（M 镜头光圈是手动的），
   所以修正是按镜头型号做的近似修正，不是精确测量。
2. **写入 EXIF**：照片信息里会记录镜头焦段，INFO 界面也显示。
3. **联动专用闪光灯**：比如 SF 58 的灯头变焦自动跟焦段走。

老镜头（约 2006 年 6 月前）和多数副厂镜头没有编码，
机身读不到，就需要你手动告诉它。没编码不影响对焦和拍摄，
只是没有自动修正和 EXIF 记录。

## 编码长什么样

拆下镜头看卡口面：靠近机身传感器位置有一排 6 个小凹坑，
填黑漆或白漆，黑白组合就是编码。自己数编码意义不大，
知道「有这排黑白格 = 有编码」即可。社区有人给老镜头
手工描编码（描黑/描白），能骗过机身识别，但漆会磨损、
描错会误识别，新手不建议折腾；手动选型号效果一样
（社区经验）。

## 怎么设

1. 按 **MENU**，第一项就是 **Lens Detection（镜头识别）**。
2. 有编码镜头选 **Auto**。
3. 没编码选 **Manual**，在列表里选对应镜头。列表带产品
   编号，很多镜头编号刻在景深标尺对面，对着编号选最准。
4. 完全不想修正选 **Off**。
5. 换镜头后记得改回来；手动选的型号不会随换镜头自动变，
   这是最常见的翻车点。

说明书的两个提醒：

- 手动列表只包含当年无编码版本的老镜头；2006 年 6 月之后
  新出的镜头只有编码版，不在手动列表里——这类镜头本来
  就有编码，用 Auto 即可。
- 用没编码的镜头时不要留在 Auto：银色卡口可能反射出
  错误信号，让机身误认成别的镜头。要么 Manual 选对型号，
  要么 Off。

两个三焦段镜头的特殊情况（说明书）：Tri-Elmar-M
16-18-21mm 的焦段不会传给机身，想记录 EXIF 就手动选
对应焦段；Tri-Elmar-M 28-35-50mm 有机械联动，机身能
自动知道焦段，菜单里只显示一个编号 11 625，
另外两个版本（11 890、11 894）同样适用。

## 选错的后果

- 选了比实际更广的型号：修正过头，边角被提亮、偏色。
- 选了更窄的型号或 Off：广角暗角不修正，边缘出现红/青
  偏色（见 [M9 / M9-P / M-E 红移与广角偏色](红移与广角偏色.md)）。
- EXIF 里的焦段也会跟着错，后期整理照片时容易混淆。

## 哪些焦段最需要选对

- **28mm 及以下（尤其 21mm、18mm、16mm）**：暗角和边缘
  偏色最重，必须选对，选错一眼能看出来。
- **35mm**：大光圈时有可见暗角，选对有帮助。
- **50mm 及以上**：影响小，主要是 EXIF 记录和闪光灯联动；
  但大光圈全开时手动选对仍能减少一点暗角（社区实测）。

## 副厂镜头怎么办

副厂镜头一般不在手动列表里，做法是选焦段和结构最接近的
原厂型号试（社区经验）。社区整理的一些常见对应
（来自 La Vida Leica 的编码表，仅供参考，效果自己实拍验证）：

- Voigtländer 15mm f/4.5 → 选 16-18-21mm 的 16mm 档；
- Zeiss Distagon 18mm f/4 ZM → 选 Super-Elmar-M 18mm f/3.8；
- Zeiss Biogon 21mm f/2.8 ZM、Voigtländer 21mm f/4 →
  选 Elmarit-M 21mm f/2.8 ASPH（另一编码表对蔡司 21mm 建议
  非 ASPH 版 Elmarit-M 21mm f/2.8，两表不一致，待核，
  两个都试拍白墙再定）；
- Zeiss Biogon 25mm f/2.8 ZM → 选 Elmarit-M 24mm f/2.8 ASPH
  （仅限已改 35mm 框线型的版本；28mm 框线型对应型号不同）。

验证方法：对着白墙或均匀天空拍一张，看四角亮度和颜色
是否均匀；过头或不足就换相邻型号再试。35mm 及以上的
副厂镜头，选同焦段原厂型号即可，影响不大。

## UV/IR 滤镜：M9 不用，M8 要用

M8 的传感器红外截止弱，黑色织物会拍成紫色，必须在镜头前
加 UV/IR 滤镜，机身的修正也按「装了滤镜」来算。
M9 换了更厚的盖板玻璃、内置红外截止更强，官方说法是不再
需要外置 UV/IR 滤镜。徕卡 FAQ 对双机共用镜头的说法是：
35mm 及更长焦段可以留着滤镜不摘；比 35mm 更广则不建议，
滤镜会让边角出现偏色。普通的 UV 保护镜
和 UV/IR 滤镜不是一回事，M9 上装不装保护镜看个人习惯。

## 注意事项

- 换镜头 = 检查一次 Lens Detection，养成习惯。
- 买二手现代镜头时确认卡口编码完好，漆面脱落可能导致
  识别错误。
- 固件越新，识别的新镜头越多（见
  [M9 / M Monochrom 固件升级步骤](固件升级步骤.md) 的版本表）；新镜头
  Auto 识别不出来时，先想想固件是不是太旧。

## 常见误区

- 「没编码的镜头不能用」——能用，手动选型号或 Off 即可，
  对焦和曝光不受影响。
- 「编码能让机身知道光圈」——不能，机身不知道实际光圈，
  暗角修正是近似的。
- 「选 Off 画质更原汁原味」——广角选 Off 会留下暗角和
  边缘偏色，后期不一定补得回来；一般建议选对型号。
- 「M8 的 UV/IR 滤镜装 M9 上更保险」——M9 本来不需要；
  35mm 及更长留着无妨，比 35mm 更广会引入边角偏色。

## 不能装的镜头（说明书明文）

多数 M 卡口镜头都能装，但说明书列明例外：Hologon 15mm f/8、带近摄档的 Summicron 50mm f/2、1954–1968 年伸缩式 Elmar 90mm f/4 不能用；伸缩镜头在机身上绝不能缩回（现行 Macro-Elmar-M 90mm f/4 除外），会损坏机身。


## 常见镜头 6-bit 编码表

黑=1、白=0，编码区在 12 点位置顺时针读。完整表见 La Vida Leica（来源节）。

| 镜头 | 编码 | 黑白格 | 可借码副厂镜头 |
|---|---|---|---|
| Elmarit-M 21 f/2.8 ASPH | 011000 | ⬜⬛⬛⬜⬜⬜ | Voigtländer 21 f/4、Zeiss Biogon 21 f/2.8 |
| Elmarit-M 24 f/2.8 ASPH | 011001 | ⬜⬛⬛⬜⬜⬛ | Zeiss Biogon 25 f/2.8 |
| Elmarit-M 28 f/2.8 ASPH | 011100 | ⬜⬛⬛⬛⬜⬜ | Zeiss Biogon 28 f/2.8 |
| Summicron-M 28 f/2 ASPH | 011010 | ⬜⬛⬛⬜⬛⬜ | Voigtländer 28 f/1.9 / f/3.5 |
| Summicron-M 35 f/2 IV | 000110 | ⬜⬜⬜⬛⬛⬜ | Zeiss Biogon 35 f/2 |
| Summicron-M 35 f/2 ASPH | 011110 | ⬜⬛⬛⬛⬛⬜ | Voigtländer 35 f/1.7 Ultron |
| Summilux-M 35 f/1.4 ASPH | 011101 | ⬜⬛⬛⬛⬜⬛ | Voigtländer 40 f/1.4 Nokton |
| Summarit-M 35 f/2.5 | 101011 | ⬛⬜⬛⬜⬛⬛ | Voigtländer 35 f/2.5 |
| Summicron-M 50 f/2 IV/V | 100001 | ⬛⬜⬜⬜⬜⬛ | Zeiss Planar 50 f/2 |
| Summilux-M 50 f/1.4 ASPH | 100000 | ⬛⬜⬜⬜⬜⬜ | Voigtländer 50 f/1.5 Nokton、Zeiss C Sonnar 50 f/1.5 |
| Summarit-M 50 f/2.5 | 101100 | ⬛⬜⬛⬛⬜⬜ | Voigtländer 50 f/2.5 |
| Noctilux-M 50 f/0.95 ASPH | 110001 | ⬛⬛⬜⬜⬜⬛ | — |
| APO-Summicron-M 75 f/2 ASPH | 100100 | ⬛⬜⬜⬛⬜⬜ | — |
| Summilux-M 75 f/1.4 | 100011 | ⬛⬜⬜⬜⬛⬛ | — |
| APO-Summicron-M 90 f/2 ASPH | 100101 | ⬛⬜⬜⬛⬜⬛ | — |
| Elmarit-M 90 f/2.8 | 100110 | ⬛⬜⬜⬛⬛⬜ | — |

借码只影响机身修正与 EXIF，不改变光学；效果实拍白墙验证。完整表可以看这里：[全部镜头 6-bit 编码表](全部镜头6bit编码表.md)

## 来源

- M9/M9-P 说明书「镜头识别」一节（Auto/Manual/Off、
  手动列表范围、三焦段镜头说明）：
  https://www.libble.eu/leica-m9p/online-manual-692091/?page=0128
- La Vida Leica：Leica Lens Codes（编码表与副厂镜头对应）：
  https://lavidaleica.com/content/leica-lens-codes
- Ken Rockwell：Leica M9 Lens Compatibility（手动列表与
  编码作用说明）：
  https://www.kenrockwell.com/leica/m9/lens-compatibility.htm
- Chuck Hawks M9/M9-P 评测（手动选镜头前后暗角实测）：
  https://chuckhawks.com/leicaM9_camera.htm
- yukosteel：6-bit 编码 3D 打印模板（STL）与原理综述：
  https://www.printables.com/model/857677-leica-m-mount-6bit-lens-coding-template/files
- 本站收录：[uncoded 镜头元数据修正](../02-工具与修复/uncoded镜头元数据修正.md)（改回借码写错的 DNG 镜头型号）
- M Monochrom 说明书（菜单含 Lens detection、6-bit 编码识别）：https://manualmachine.com/leica/10771/1339199-user-manual/

