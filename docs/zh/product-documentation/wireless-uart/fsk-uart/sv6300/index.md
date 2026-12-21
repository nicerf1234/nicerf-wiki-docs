---
title: "SV6300"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV6300

- 来源：[SV6300 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv6300.html)及[规格书 V5.1](https://www.nicerf.com/pdf/sv6300-3w-industrial-wireless-data-transceiver-module-v5.1.pdf)。

## 接口、供电与射频参数

规格书第 3 页列出 SV6300-TTL、SV6300-232、SV6300-485 接口版本。不同接口的电平和接线需分别确认；本页不将其视为可直接互换。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 4 页 9–18 V，典型 12 V |
| 频段 | 第 3–4 页列 433 / 470 MHz 选项及各自范围 |
| 空中速率 | 第 4 页 GFSK，1.2–115.2 kbps |
| 功率 | 第 3 页概述写 1 W，功能栏及第 4 页上限写 +35 dBm（约 3 W），实际值待核 |
| 发射电流 | 第 4 页典型栏列 <600 mA @ +34.7 dBm，实际峰值与供电能力需验证 |
| 接收灵敏度 | 第 4 页典型 −121 dBm @ 1.2 kbps |

第 4 页注明 CS / SET 为 3.3 V，SV6300-TTL 的 TXD / RXD 也为 3.3 V。第 13 页列出七个信号端子：TXD、RXD、GND、A+、B−、SET、CS；电源、接口和实物端子方向须按对应版本核对。SV6300 第 1 号端子是 TXD，不能把 SV6500 的八端子编号套用到本型号。

## 待工程核对

- 第 3 页的 1 W 与 +35 dBm 描述不同；确认适用版本、测试条件和实际功率。
- 第 13 页对 TXD / RXD 的连接文字与第 12 页示意图的交叉连接不同，需确认不同接口版本的信号方向与接线。
- 确认 CS 休眠、接口电平、供电峰值、散热、天线、频段及认证；模块与其他型号的协议和互通均未实测。

## 相关内容

- [SV6202 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv6202/)
- [SV6500 / SV6500Pro 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv6500-series/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
