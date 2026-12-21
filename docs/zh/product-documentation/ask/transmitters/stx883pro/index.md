---
title: "STX883Pro"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** STX883Pro

- 来源：[STX883Pro 产品页](https://www.nicerf.com/ask-modules/ask-transmitter-module-stx883pro.html)及[规格书 V1.3](https://www.nicerf.com/pdf/stx883pro-ce-fcc-certified-ask-transmitter-module-v1.3.pdf)。

## 型号与参数

| 项目 | STX883Pro |
| --- | --- |
| 工作电压 | 1.2–5 V，典型 3 V；第 4 页有 5.5 V 测试行，待核 |
| 功率示例 | 第 3 页：3.3 V 典型 10 dBm |
| 频段资料 | 第 3 页列 433 MHz |
| 输入 | 第 4 页列 DATA |

## 引脚与使用范围

规格书第 4 页列 1 GND、2 VCC、3 DATA、4 ANT；引脚顺序不同于 STX882 系列，替换设计前请核对封装与引脚定义。

## 待工程核对

- STX883Pro 第 3 页电源范围上限写 5 V，第 4 页电压功率表却含 5.5 V 数据；需确认适用版本与允许范围。
- 电源峰值、输入电平、天线、认证适用范围及与接收端的实际互通均需工程核对与实测。

## 相关内容

- [超外差接收模块（适用关系待核）](/wiki/zh/product-documentation/ask/receivers/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
