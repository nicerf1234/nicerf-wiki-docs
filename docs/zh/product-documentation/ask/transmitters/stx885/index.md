---
title: "STX885"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** STX885

- 来源：[STX885 产品页](https://www.nicerf.com/ask-modules/ask-transmitter-module-stx885.html)及[规格书 V1.1](https://www.nicerf.com/pdf/stx885-ask-with-coded-transmitter-module-v1.1.pdf)。

## 型号与参数

| 项目 | STX885 |
| --- | --- |
| 工作电压 | 2–3.6 V，典型 3 V |
| 功率示例 | 第 4 页：3.3 V 典型 15 dBm |
| 频段资料 | 第 3 页概述提 315 / 433 MHz，但功能及第 4 页参数只列 433 MHz，待核 |
| 输入 | 第 3–5 页描述 EV1527 编码及按键输入 |

## 引脚与使用范围

规格书第 4–5 页列 1 VCC、2 / 9 GND、3–8 按键输入、10 ANT；编码和按键组合需按原手册及实物核对。

STX885 规格书描述 EV1527 编码功能；SRX885 规格书也提到部分编码方式，但具体版本、配对、频点和输出模式尚未做互通测试，不能据此承诺兼容。

## 待工程核对

- STX885 第 3 页概述提及 315 / 433 MHz，功能栏及第 4 页参数只列 433 MHz；需确认 315 MHz 版本及其参数。
- 电源峰值、输入电平、编码格式、天线及与接收端的实际互通均需工程核对。

## 相关内容

- [SRX885 接收模块（适用关系待核）](/wiki/zh/product-documentation/ask/receivers/srx885/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
