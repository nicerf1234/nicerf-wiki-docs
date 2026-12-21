---
title: "NR61"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** NR61

- 来源：[NR61 产品页](https://www.nicerf.com/wireless-audio/nr61-echo-cancellation-noise-reduction-audio-processing-module.html)及[规格书 V1.1](https://www.nicerf.com/pdf/nr61-echo-cancellation-noise-reduction-audio-processing-module-v1.1.pdf)。以下页码按 PDF 实际顺序，正文页脚编号从物理第 2 页开始。

## 功能与参数

PDF 第 3 页描述近场降噪和自适应声学回声消除，列出麦克风距离小于 10 cm 的使用条件；实际噪声、语音和播放环境会影响结果，本次未测效果。

| 项目 | 规格书摘录 |
| --- | --- |
| 供电 | PDF 第 4 页 3.3–5.5 V |
| 工作电流 | 第 4 页典型 30 mA |
| 采样 | 第 3 页 16 kHz、16 bit |
| 延时 | 第 3–4 页列 MIC 输入到 HPOUT 输出 84 ms |
| 串口 | 第 5 页列 921600 bps、8 数据位、1 停止位、无校验；配置后需重新上电，实际固件待核 |

PDF 第 7 页列 1 / 4 GND、2 RXD、3 TXD、5 VCC、6 HPOUT、7 SPK、8 NC、9 MIC−、10 MIC+。其中 7 脚表述为参考音频输入，不是扬声器功率输出；参考信号电平、极性和接法应按实际设备核对。

PDF 第 6 页提供降噪、回声消除及 SA618F22 应用示意图，具体板卡版本、接口与音频效果尚未实测。第 4 页给出多种噪声环境的信噪比示例，但测试方法和条件未在本页完整列出，不能将示例数值直接当作任何现场的保证值。

## 待工程核对

- 确认参考音频的电平、连接和 AEC 条件，以及 NR61 与 SA618F22 各版本的实际配套。
- 确认串口波特率、增益命令、上电生效方式、输入输出电平、延时与降噪效果；本次未连接实物。

## 相关内容

- [NR60 资料预览（接法不同）](/wiki/zh/product-documentation/wireless-audio/noise-reduction/nr60/)
- [SA618F22 资料预览（配套待核）](/wiki/zh/product-documentation/wireless-audio/full-duplex-voice/sa618-series/)
- [无线音频故障入口](/wiki/zh/troubleshooting/by-product/wireless-audio/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
