---
title: "DMR828S"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** DMR828S

- 来源：[DMR828S 产品页](https://www.nicerf.com/walkie-talkie-module/walkie-talkie-module-dmr828s.html)、[规格书 V1.2](https://www.nicerf.com/pdf/dmr828s-2w-all-in-one-walkie-talkie-module-datasheet-v1.2.pdf)及[DMR828S / DMR828 差异资料](https://www.nicerf.com/pdf/comparison-of-dmr828s-and-dmr828.pdf)。

## 模式与参数

规格书第 3 页描述模拟对讲及 DMR Tier II、数字语音和短信；第 7 页描述 16 个预设信道。频段、信道配置、固件、加密与第三方设备的实际互通尚未实测，不应仅凭产品名称认定兼容。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 5 页 3.3–4.5 V，典型 4.0 V；第 11 页 VCC 引脚描述 3–5 V，待核 |
| 频段 | 第 3、5 页列 UHF 400–470 MHz、VHF 134–174 MHz、350 段 320–400 MHz 选项，按订货版本核对 |
| 功率 | 第 3 页描述高功率 2 W、低功率 0.5 W；实际功率、频段和地区要求待核 |
| 发射电流 | 第 5 页 @ 4.2 V、2 W：DMR 高功率行列 400–1200 mA，模拟高功率行列 <1300 mA；峰值和条件需确认 |
| 串口 | 第 5 页列 57600 bps；固件、协议和接口电平需确认 |
| 接收指标 | 第 3 页称 BER <2% @ −117 dBm，第 6 页 DMR 参数表同一接收电平列典型 4%；条件和数值待核 |

第 7 页图片标有天线、信道旋钮、PTT、USB、麦克风和音量调节，但图片中的内部模块文字标为 DMR818S，实际板卡和适用关系需确认。第 11 页列 1 VCC、3 CS、5 PTT、6 LINE_OUT、11 / 12 SPK、18 / 19 串口；接线、电平和音频负载须按实物及原图核对。

## 版本差异与待工程核对

- DMR828S / DMR828 差异资料第 2–3 页列出扫描、RSSI、短信及加密模式差异，并写两型号在加密下不能互通；这些是文件描述，具体固件、设置和互通尚未实测。
- 核对规格书第 5 页 3.3–4.5 V 与第 11 页 3–5 V 的差异，以及 DMR 接收 BER、板卡图片中的型号名称和实际硬件。
- 确认频段、供电峰值、天线、散热、音频连接、软件协议和认证；数字、模拟及短信功能均未进行硬件验收。

## 相关内容

- [DMR818S-5W 资料预览（互通待核）](/wiki/zh/product-documentation/walkie-talkie/dmr/dmr818s-series/)
- [对讲机故障入口](/wiki/zh/troubleshooting/by-product/walkie-talkie/)
- [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
