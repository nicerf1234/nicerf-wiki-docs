---
title: "SRX887"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SRX887

- 来源：[SRX887 产品页](https://www.nicerf.com/ask-modules/ask-receiver-module-srx887.html)及[规格书 V3.0](https://www.nicerf.com/pdf/srx887-micropower-superheterodyne-receiver-v3.0.pdf)。

## 型号与频段范围

规格书第 5 页列出 SRX887-315、SRX887-433。具体实物与订货频点需核对。

| 项目 | SRX887 |
| --- | --- |
| 工作电压 | 3.0–5.5 V，典型 5 V |
| 灵敏度摘录 | 表中列 −107 / −110 dBm，1 kbps；列序待核（规格书第 3–4 页） |
| 输出 | DATA |

## 引脚与控制说明

规格书第 4 页列 3 VCC、4 CS、5 DATA、1 ANT；CS 低电平工作、高电平休眠（与 SRX882S 逻辑相反）。

## 待工程核对

- SRX887 第 4 页灵敏度行的典型值和最大值列序需核对。
- 供电、CS 控制逻辑、信号电平、实际频段及与发射端互通均需实测核对。

## 相关内容

- [ASK 发射模块（适用关系待核）](/wiki/zh/product-documentation/ask/transmitters/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
