---
title: "SA878"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA878

- 来源：[SA878 产品页](https://www.nicerf.com/walkie-talkie-module/walkie-talkie-module-sa878.html)及[规格书 V1.5](https://www.nicerf.com/pdf/sa878-2w-embedded-small-size-walkie-talkie-module-v1.5.pdf)。

## 参数与接口

规格书第 3–4 页列 UHF 400–480 MHz、12.5 kHz 带宽；本文件未在相应参数表列 VHF 选项，实际订货频段和地区使用要求需核对。第 3 页说明需要外接音频功放、麦克风及扬声器。

| 项目 | 规格书摘录 |
| --- | --- |
| 供电 | 第 4 页 3.3–5.5 V，典型 4.2 V |
| 发射功率 | 第 4 页 @ 4 V 高功率典型 32.5 dBm、低功率典型 25 dBm；第 3 页高 / 低功率说明写 1.6 W / 1.8 W，对应关系待核 |
| 发射电流 | 第 4 页高功率典型 900 mA、最大 950 mA；该行未写供电条件 |
| 接收灵敏度 | 第 4 页典型 −124 dBm，表中注明 13 dB 输出语音信号条件 |
| 音频输出 | 第 4 页列典型幅度 700 mV、输出阻抗 200 Ω；功放适配待核 |

第 9 页列 1 MIC_IN、2 TXD、3 RXD、7 ANT、11 VCC、12 H/L、13 CS、14 PTT、15 +3.3 V、16 LINE_OUT、18 SPKEN。SPKEN 说明为高电平有效；H/L 引脚说明禁止连接 VDD 或 CMOS 高电平。其引脚编号及功放控制逻辑不同于 SA868S，接线需分别核对。

## 待工程核对

- 第 3 页的 1.6 W / 1.8 W 与第 4 页高、低功率 dBm 数值的对应关系需确认；核对电源峰值、散热和实际射频功率。
- 核对 PTT、CS、音频功放、+3.3 V 输出、串口电平和固件；与 SA868S 或其他对讲设备的互通尚未实测。

## 相关内容

- [SA868S 资料预览（互通待核）](/wiki/zh/product-documentation/walkie-talkie/analog/sa868s/)
- [对讲机故障入口](/wiki/zh/troubleshooting/by-product/walkie-talkie/)
- [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
