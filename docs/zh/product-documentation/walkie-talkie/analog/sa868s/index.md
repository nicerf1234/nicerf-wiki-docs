---
title: "SA868S"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA868S

- 来源：[SA868S 产品页](https://www.nicerf.com/walkie-talkie-module/2w-embedded-walkie-talkie-module-sa868.html)及[规格书 V1.7](https://www.nicerf.com/pdf/sa868s-2w-embedded-walkie-talkie-modulev1.7.pdf)。

## 参数与接口

规格书第 3–4 页列 UHF 400–480 MHz、VHF 134–174 MHz 频段选项、12.5 kHz 带宽；实际设备的频段和地区使用要求需核对。第 3 页说明需要外接音频功放、麦克风及扬声器，不应把音频信号输出直接当作扬声器功率输出。

| 项目 | 规格书摘录 |
| --- | --- |
| 供电 | 第 4 页 3.3–5.5 V，典型 4.2 V |
| 发射功率 | 第 4 页 @ 4 V 高功率典型 32.5 dBm、低功率典型 25 dBm；第 3 页高 / 低功率说明写 1.6 W / 1.8 W，对应关系待核 |
| 发射电流 | 第 4 页高功率典型 900 mA、最大 1000 mA；该行未写供电条件 |
| 接收灵敏度 | 第 4 页典型 −124 dBm，表中注明 13 dB 输出语音信号条件 |
| 音频输出 | 第 4 页列典型幅度 700 mV、输出阻抗 200 Ω；功放适配待核 |

第 9 页列 1 Audio ON、3 AF_OUT、5 PTT、6 PD、7 H/L、8 VBAT、12 ANT、16 RXD、17 TXD、18 MIC_IN。Audio ON 的说明为低电平开启外部功放、高电平关闭；H/L 引脚说明禁止连接 VDD 或 CMOS 高电平。具体电路和电平需按实物及规格书核对。

## 待工程核对

- 第 3 页的 1.6 W / 1.8 W 与第 4 页高、低功率 dBm 数值的对应关系需确认；核对电源峰值、散热和实际射频功率。
- 核对频段版本、PTT、音频功放、串口电平及固件；与 SA878 或其他对讲设备的互通尚未实测。

## 相关内容

- [SA878 资料预览（互通待核）](/wiki/zh/product-documentation/walkie-talkie/analog/sa878/)
- [SA828 / SA828Pro 资料预览（互通待核）](/wiki/zh/product-documentation/walkie-talkie/analog/sa828-series/)
- [对讲机故障入口](/wiki/zh/troubleshooting/by-product/walkie-talkie/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
