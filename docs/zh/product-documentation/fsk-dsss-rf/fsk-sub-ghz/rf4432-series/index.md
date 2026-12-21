---
title: "RF4432 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** RF4432、RF4432F27、RF4432PRO-433、RF4432PRO-868、RF4432PRO-915、RF4432X1

- 来源：[RF4432](https://www.nicerf.com/fsk-front-end-module/rf-transceiver-module-rf4432.html)、[RF4432PRO-433](https://www.nicerf.com/fsk-front-end-module/433mhz-rf-transmitter-and-receiver-module-rf4432pro.html)、[RF4432PRO-868](https://www.nicerf.com/fsk-front-end-module/rf-transceiver-module-rf4432pro.html)、[RF4432PRO-915](https://www.nicerf.com/fsk-front-end-module/si4432-wireless-module-rf4432pro.html)和 [RF4432X1](https://www.nicerf.com/fsk-front-end-module/rf-transmitter-and-receiver-rf4432x1.html) 官网产品页均关联[系列规格书 V3.2](https://www.nicerf.com/pdf/rf4432-series-100mw-industrial-grade-wireless-transceiver-module-v3.2.pdf)；[RF4432F27 官网产品页](https://www.nicerf.com/fsk-front-end-module/rf-transmitter-and-receiver-module-rf4432f27.html)关联[F27 规格书 V2.4](https://www.nicerf.com/pdf/rf4432f27-500mw-high-power-wireless-transceiver-module-v2.4.pdf)。

## 型号范围与差异

本页按两份规格书分别整理 RF4432、RF4432PRO-433 / 868 / 915、RF4432X1 和 RF4432F27。它们均涉及 Si4432 和 SPI，但供电、封装、引脚和功率有差异；实际版本、固件及互通性尚未实测。

| 项目 | RF4432 / RF4432PRO / RF4432X1 | RF4432F27 |
| --- | --- | --- |
| 工作电压 | 1.8–3.6 V，典型 3.3 V | 3.3–6 V，典型 5 V |
| 发射功率 | 系列规格书第 3–4 页列最高 20 dBm | F27 规格书第 3–4 页列 27 dBm |
| 发射电流 | 系列规格书第 4 页：20 dBm 时典型 85 mA | F27 第 4 页：27 dBm 时典型 350 mA；实际供电与峰值待核 |
| 接收灵敏度 | 系列规格书第 4 页：典型 −121 dBm，1.2 kbps | F27 第 4 页：典型 −122 dBm，1.2 kbps |
| 频段 | 系列规格书第 3 页列 315 / 433 / 470 / 868 / 915 MHz 和可定制范围；第 4 页按版本列参数 | F27 第 3、7 页列多个订货版本，第 4 页参数表只列 433 / 868 MHz |

具体频段取决于订货型号和射频匹配，不应将可定制范围当作每台模块可覆盖的频段。F27 规格书第 7 页列出 RF4432F27-433、RF4432F27-470、RF4432F27-868，以及写作 `RF4432F27--915` 的记录；双连字符是否为笔误及各版本参数待确认。

## SPI 与引脚资料

下表按规格书列出引脚名称，便于区分版本；实际电平、主机连接和射频布线须按原图及硬件核对。

| 信号 | RF4432 / RF4432PRO | RF4432X1 | RF4432F27 |
| --- | --- | --- | --- |
| 电源 | 5 VCC | 5 VCC | 1 VCC |
| SDO / SDI | 6 SDO、7 SDI | 10 SDO、11 SDI | 11 SDO、10 SDI；F27 第 5 页对 SDI 方向的文字待核 |
| SCLK / nSEL | 8 SCLK、9 nSEL | 12 SCLK、13 NSEL | 9 SCLK、7 nSEL |
| 中断 / 关断 | 10 nIRQ、11 SDN | 14 nIRQ、15 SDN | 6 nIRQ、5 SDN |
| 射频端 | 14 ANT | 1 ANT | 16 ANT；15 脚地线说明存在冲突 |

系列规格书第 5 页给出 RF4432 / RF4432PRO 引脚，第 6 页给出 X1 引脚；F27 使用独立规格书第 5 页。各型号天线、主机电平、SDN 状态和 GPIO 配置均需确认。

## 待工程核对

- RF4432X1 系列规格书第 6 页将 3 脚标为 RX_ANT、描述却写发射天线开关控制；4 脚标为 TX_ANT、描述却写接收控制。需确认实际收发控制方向后才能接线。
- F27 规格书第 5 页将 10 脚标为 SDI，但描述写串行数据输出；同页表格把 15 脚标为电源地，页下注释又称天线地不要连接电源地。需由工程师核实 SDI 方向、地连接和原理图，不能自行按其中一处推断接法。
- F27 的 470 / 915 MHz 订货版本在第 7 页列出，但第 4 页参数表未给出对应频段范围；核对实际匹配、输出功率、供电和地区使用条件。
- RF4432PRO 规格书和部分官网标题提及认证版本；具体型号、地区、证书版本和有效性尚未核验，不能视为所有型号均已认证。

## 相关内容

- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
