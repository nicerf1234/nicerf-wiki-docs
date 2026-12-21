---
title: "STX882 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** STX882、STX882PRO

- 来源：[STX882 产品页](https://www.nicerf.com/ask-modules/433mhz-ask-transmitter-module-stx882.html)及[规格书 V2.1](https://www.nicerf.com/pdf/stx882-100mw-high-power-ask-transmitter-module-v2.1.pdf)；[STX882PRO 产品页](https://www.nicerf.com/ask-modules/ask-transmitter-module-stx882pro.html)及[规格书 V1.1](https://www.nicerf.com/pdf/stx882pro-100mw-ultra-thin-ask-transmitter-module-v1.1.pdf)。

## 型号与参数

本页整理 STX882 与 STX882PRO。频段、供电与接收端兼容性需按具体订货版本核对，不能认为同系列模块的外形或版本可以直接互换。

| 项目 | STX882 | STX882PRO |
| --- | --- | --- |
| 工作电压 | 1.2–6 V，典型 3 V | 1.2–6 V，典型 3 V |
| 功率示例 | 第 3 页：3 V 典型 15 dBm，5 V 典型 20 dBm | 第 3 页：3 V 典型 15 dBm，5 V 典型 20 dBm |
| 频段资料 | 第 3、5 页列 315 / 433 MHz 订货版本 | 第 3、5 页列 315 / 433 MHz 订货版本 |
| 输入 | 第 4 页列 DATA | 第 4 页列 DATA |

STX882 规格书第 5 页列出 STX882-315、STX882-433；STX882PRO 第 5 页列出 STX882PRO-315、STX882PRO-433。各频段为订货版本，实际发射频率、功率、电源与地区要求仍需确认。

## 引脚与使用范围

STX882 与 STX882PRO 各自规格书第 4 页均列 1 ANT、2 DATA、3 VCC、4 GND；具体外形尺寸与订货版本需分别核对。

## 待工程核对

- STX882 / STX882PRO 的发射功率随供电电压变化，不能将 5 V 测试值套用至其他电压；电源峰值、输入电平、天线及发射设置均未实测。
- 官网与规格书中的认证及配套描述需逐型号核对；与各接收器的频点、协议及实际互通尚未验证。

## 相关内容

- [超外差接收模块（适用关系待核）](/wiki/zh/product-documentation/ask/receivers/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
