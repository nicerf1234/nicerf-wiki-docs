---
title: "SA628 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA628F22、SA628F22Pro、SA628F30、SA628F39

- 来源：[SA628F22 官网产品页](https://www.nicerf.com/wireless-audio/wireless-audio-module-sa628f22.html)、[SA628F22Pro 官网产品页](https://www.nicerf.com/wireless-audio/sa628f22pro-noise-reduction-full-duplex-audio-module.html)和两页均关联的[规格书 V2.0](https://www.nicerf.com/pdf/sa628f22-easy-to-use-full-duplex-wireless-audio-module-v2.0.pdf)。
- 其他版本来源：[SA628F30 产品页](https://www.nicerf.com/wireless-audio/wireless-audio-module-sa628f30.html)及[规格书 V1.3](https://www.nicerf.com/pdf/sa628f30-1w-long-range-full-duplex-wireless-audio-module-v1.3.pdf)；[SA628F39 产品页](https://www.nicerf.com/wireless-audio/sa628f39.html)及[规格书 V1.2](https://www.nicerf.com/pdf/sa628f39-8w-full-duplex-wireless-voice-data-module-v1.2.pdf)。

## SA628F22 / F22Pro：适用范围与功能

本节只适用于 SA628F22 和 SA628F22Pro，不自动适用于 F30、F39 等其他版本。规格书第 3 页描述全双工语音、数据、Mesh、USB 和上位机配置，并称 Pro 增加降噪模块；固件、连接方法和设备间互通尚未实测。

| 项目 | 规格书摘录 | 来源与条件 |
| --- | --- | --- |
| 电源 | 参数表 3.5–5.5 V，典型 4 V | 第 5 页；引脚表与应用图下限写 3.3 V，须先核对。 |
| 频率 | UHF 420–510 MHz；150–960 MHz 为可定制范围 | 第 3、5 页；按订货版本确认实际频段。 |
| 发射功率 | 最高 22 dBm | 第 5 页；供电、频率和设置条件待核。 |
| 接收电流 | F22 典型 53 mA；F22Pro 典型 76 mA | 第 5 页；实际音频负载与测试条件待核。 |
| 音频 | MIC、I2S、LINE 和 SPK 接口 | 第 5–6 页；扬声器示例负载 8 Ω、2 W。 |

## SA628F30 / F39：供电、频段和接口

| 项目 | SA628F30 | SA628F39 |
| --- | --- | --- |
| 电源 | 第 5 页 3.3–5.5 V，典型 4 V | 第 4 页 9–25 V，典型 12 V；第 5–6 页接口图片标 9–24 V，待核 |
| 频段 | 第 5 页 UHF 410–480 MHz；另列可定制范围 | 第 4 页 UHF 400–470 MHz |
| 功率 | 第 5 页典型 30 dBm、最大 32 dBm；表中另写默认 32 dBm，条件待核 | 第 4 页 @ 12 V、440 MHz 典型 39 dBm、最大 40 dBm |
| 发射电流 | 第 5 页 @ 4.2 V、30 dBm 典型 450 mA | 第 4 页 @ 12 V、39 dBm 分别列两人通信 1200 mA、八人通信 370 mA；占空比、峰值及测量条件待核 |

F30 第 6 页列 13 VCC、20 PTT、22 CS、1 / 2 SPKOUT、3 / 4 MIC；PTT 和 CS 的实际控制电平、音频负载及 PCB 版本仍需核对。F39 为高功率设备，第 4–5 页说明散热底座和外部散热，实际安装、供电峰值与发射温度尚未测试。

F39 规格书第 6 页写上位机修改参数时只通过 USB 供电，不应同时接外部 9–24 V 电源，否则软件无法连接；还写 USB 配置时功率较低、信道旋钮无效。这些是原文件的使用说明，适用版本和实际行为需核对。第 7 页建议 BLG-UHF40 和 SW-UHF390 两款天线；具体版本、接口、频段及承受功率仍需确认。

## 待工程核对

- 第 5 页参数表将供电下限写为 3.5 V，同页应用图和第 6 页 VCC 引脚表写 3.3 V；实际可用范围和供电裕量需确认。
- 第 6 页将 10 脚 CS 写为低电平休眠、高电平工作；12 脚 PTT 则写低电平接收、高电平发射且内部上拉。需确认实际按钮、引脚电平和固件行为，不能直接套用其他型号的控制逻辑。
- 核对 F22 与 F22Pro 降噪配置、接口、频段及固件后，再实测音频、数据、Mesh、上位机和配件兼容性。
- 核对 F30 的供电峰值、PTT 和音频接口；核对 F39 的 25 V 参数上限与 24 V 接口标识、不同并发数的发射电流条件、散热及 USB 配置方式。
- 四款的频段、天线、固件、组网模式与相互兼容性均未实测，不能把某一型号的电源或接线直接套用于其他型号。

## 相关内容

- [SA618 系列资料预览（互通待核）](/wiki/zh/product-documentation/wireless-audio/full-duplex-voice/sa618-series/)
- [SW-UHF390 天线资料（配套待核）](/wiki/zh/antennas-accessories/antennas/catalog/#antenna-sw-uhf390)
- [电脑或上位机连接异常](/wiki/zh/troubleshooting/by-symptom/pc-connection/)
- [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
