---
title: "SA618 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA618F22、SA618F22-C1、SA618F30、SA618F30-C1、SA618F30-DZ

- 来源：[SA618F22 官网产品页](https://www.nicerf.com/wireless-audio/160mw-full-duplex-wireless-audio-transceiver-module-sa618f22.html)和[SA618F22 规格书 V1.3](https://www.nicerf.com/pdf/sa618f22-160mw-full-duplex-wireless-audio-datasheet-v1.3.pdf)。
- 其他版本来源：[SA618F22-C1 产品页](https://www.nicerf.com/wireless-audio/sa618f22-c1.html)及[规格书 V1.3](https://www.nicerf.com/pdf/sa618f22-c1-160mw-mesh-network-full-duplex-wireless-digital-audio-module-fcc-ce-certified-v1.3.pdf)；[SA618F30 产品页](https://www.nicerf.com/wireless-audio/1w-long-range-full-duplex-wireless-audio-datasheet-sa618f30.html)及[规格书 V1.1](https://www.nicerf.com/pdf/sa618f30-1w-long-range-full-duplex-wireless-audio-datasheet-v1.1.pdf)；[SA618F30-C1 产品页](https://www.nicerf.com/wireless-audio/sa618F30-c1.html)及[规格书 V1.2](https://www.nicerf.com/pdf/sa618f30-c1-high-quality-1w-full-duplex-audio-transmission-modulev1.2.pdf)；[SA618F30-DZ 产品页](https://www.nicerf.com/wireless-audio/transmission-sa618f30-dz-audio-module.html)及[规格书 V1.1](https://www.nicerf.com/pdf/sa618f30-dz-1w-dual-antenna-long-range-full-duplex-wireless-data-audio-module-v1.1.pdf)。

## SA618F22：适用范围与功能

本节只适用 SA618F22，不能直接用于 F30、C1、DZ 等其他版本。规格书第 3 页描述全双工语音和数据、串口、模拟音频、I2S 及 Mesh 中继；并发设备数、不同固件及设备的互通条件尚未实测。

| 项目 | 规格书摘录 | 来源与条件 |
| --- | --- | --- |
| 电源 | 2.3–3.6 V，典型 3.3 V | 第 4、7 页；电源能力和接线待核。 |
| 频率 | UHF 420–510 MHz；150–960 MHz 为可定制范围 | 第 3–4 页；不能将定制范围当作每台设备的实际覆盖范围。 |
| 发射功率 | 最高 22 dBm | 第 4 页；频率、供电与设置条件待核。 |
| 串口 | 9 脚 TXD、10 脚 RXD | 第 7 页；电平和配置协议需核对。 |
| 音频接口 | I2S、MIC、LINE IN / OUT 和 SPK | 第 7 页；按硬件版本及应用电路选择负载。 |

## 其他型号：供电、频段和接口

以下分别摘自各型号规格书第 3–4 页；可定制范围不代表每台设备覆盖全部频段，也不能据此推定各版本互通。

| 型号 | 电源及频段资料 | 发射与接收资料 |
| --- | --- | --- |
| SA618F22-C1 | 2.3–3.6 V；UHF 420–510 MHz，另列可定制范围 | 第 4 页上限 22 dBm；平均发射电流典型 60 mA @ 22 dBm；接收灵敏度典型 −104 dBm。 |
| SA618F30 | 3.3–5.5 V；UHF 410–480 MHz，另列可定制范围 | 第 4 页 @ 4 V、30 dBm 典型 450 mA、最大 550 mA；接收灵敏度典型 −117 dBm。 |
| SA618F30-C1 | 3.3–5.5 V；UHF 410–480 MHz，另列可定制范围 | 第 4 页 @ 4 V、30 dBm 写典型 160 mA；该电流与功率的测量条件需核对，不能直接用于电源预算。接收灵敏度典型 −104 dBm。 |
| SA618F30-DZ | 3.3–5.5 V；UHF 410–480 MHz，另列可定制范围 | 第 4 页 @ 4 V、30 dBm 典型 450 mA、最大 550 mA；第 3 页描述收发分离天线及 TXEN。 |

SA618F22-C1 第 6–7 页列 1 电源、9 TXD、10 RXD、13 CS、24 PTT、26 ANT；第 7 页对 21 脚列 Reserved 和 SPKIN，需先确认 PCB 版本。SA618F30 第 5 页列 14 VCC、13 ANT、21 PTT、22 TXD、23 RXD、26 CS，与 F22 引脚位置不同。SA618F30-C1 第 8 页将 9 脚列为 Reserved / SPKIN，具体用途取决于 PCB 版本。

SA618F30-DZ 第 8 页将 10 脚列为 TXEN、11 脚列为 RXANT、13 脚列为 TXANT、14 脚列为 VCC；同一地引脚行却也包含 10、14，且 RXANT 的 I/O 栏写 O。引脚定义存在冲突，不能直接据此接线或外接功放。

## 待工程核对

- 第 3、5–7 页区分 PCB V2.2 和 V3.0：21 脚在前者为保留测试脚，在后者为回声消除采样输入；先确认实际 PCB 版本再核对相应应用电路。
- 第 7 页列出 13 脚 CS 和 24 脚 PTT 的控制电平，实际硬件、固件及音频接法需经工程审核，不直接套用于 SA628 或其他型号。
- 频段版本、可用信道、并发数、延迟和 Mesh 中继条件需结合订货资料、固件与实测确认；此页不表示已验证与其他设备兼容。
- 核对 SA618F22-C1 的 21 脚和 SA618F30-C1 的 9 脚随 PCB 版本变化的用途；SA618F30-C1 的发射电流、占空比及功率测试条件需确认。
- 核对 SA618F30-DZ 的 TXEN、VCC、地脚及 RXANT 方向冲突，分别确认电源、天线和功放电路；上述型号的固件及彼此互通均未实测。

## 相关内容

- [SA628 系列资料预览（互通待核）](/wiki/zh/product-documentation/wireless-audio/full-duplex-voice/sa628-series/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
