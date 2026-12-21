---
title: "SRX882S"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SRX882S

- 来源：[SRX882S 产品页](https://www.nicerf.com/ask-modules/superheterodyne-receiver-srx882s.html)及[规格书 V1.0](https://www.nicerf.com/pdf/srx882s-micropower-superheterodyne-receiver-module-v1.0.pdf)。

## 型号与频段范围

规格书第 5 页列出 SRX882S-315、SRX882S-433。实际订货频率、编码方式和与发射端的互通尚未实测，不能假设单台模块自动覆盖两个频段。

| 项目 | SRX882S |
| --- | --- |
| 工作电压 | 2.0–5.5 V，典型 3 V |
| 灵敏度摘录 | −107 dBm，1 kbps（规格书第 3–4 页） |
| 输出 | DATA |

## 引脚与控制说明

规格书第 4 页列 3 VCC、4 CS、5 DATA；CS 高电平工作、低电平休眠。1、7 脚均标 ANT，具体使用方式待核。

注意：SRX882S 的 CS 使能电平说明与 SRX883Pro / SRX887 相反，不能直接照搬控制程序。

## 待工程核对

- SRX882S 规格书页眉和文件名为 SRX882S，第 3 页概述却写 SRX882；需确认文件适用型号，以及第 4 页两处 ANT 引脚的实际用途。
- 供电、CS 逻辑、信号电平、实际频段及与发射端互通均需实测核对。

## 相关内容

- [ASK 发射模块（适用关系待核）](/wiki/zh/product-documentation/ask/transmitters/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
