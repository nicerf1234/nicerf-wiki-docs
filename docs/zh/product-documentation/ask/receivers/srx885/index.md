---
title: "SRX885"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SRX885

- 来源：[SRX885 产品页](https://www.nicerf.com/ask-modules/ask-receiver-module-srx885.html)及[规格书](https://www.nicerf.com/pdf/srx885-ask-multi-function-decoding-receiver-module-v1.0.pdf)。SRX885 文件名标 V1.0，正文页脚标 V2.2，版本待核。

## 型号与频段范围

规格书描述 315 / 433 MHz 版本与多功能解码特性；实际订货频率、编码方式及与发射端的互通需按实物核对。

| 项目 | SRX885 |
| --- | --- |
| 工作电压 | 2.8–5.5 V，典型 3 V |
| 灵敏度摘录 | −115 dBm，1 kbps（规格书第 3–4 页） |
| 输出 | D0–D3，D3 可作串口输出 |

## 引脚与控制说明

规格书第 4 页列 1 VCC、3 / 4 / 6 / 7 为 D2 / D3 / D1 / D0、5 PAIR、9 ANT；其解码、学习及输出模式需按实际编码器验证。规格书第 3 页描述多种解码和输出模式，但不代表与所有遥控器或 ASK 发射器兼容。

## 待工程核对

- SRX885 文件名标 V1.0，正文页脚为 V2.2；需确认正式文件版本、配对方式、输出模式及适用发射端。
- 核对供电、引脚电平及与 STX885 等编码发射模块的实际兼容性。

## 相关内容

- [STX885 发射模块（适用关系待核）](/wiki/zh/product-documentation/ask/transmitters/stx885/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
