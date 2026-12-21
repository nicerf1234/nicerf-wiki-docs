---
title: "LoRa1278 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa1278、LoRa1278-C1、LoRa1278F30

- 来源：[LoRa1278 产品页](https://www.nicerf.com/lora-module/sx1278-wireless-module-lora1278.html)及[LoRa127X 规格书 V3.1](https://www.nicerf.com/pdf/lora127x-100mw-lora-wireless-transceiver-module-v3.1.pdf)；[LoRa1278-C1 产品页](https://www.nicerf.com/lora-module/sx1278-lora-module-lora1278-c1.html)及[LoRa127X-C1 规格书 V3.2](https://www.nicerf.com/pdf/lora127x-c1-100mw-lora-wireless-transceiver-module-v3.2.pdf)；[LoRa1278F30 产品页](https://www.nicerf.com/lora-module/sx1278-wireless-module-lora1278f30.html)及[F30 规格书 V3.2](https://www.nicerf.com/pdf/lora1278f30-1w-wireless-tranceiver-module-v3.2.pdf)。

## 适用型号与版本

本页分别整理 LoRa1278、LoRa1278-C1 和 LoRa1278F30。三份规格书描述 SX1278 与 SPI 接口；实际供电、频段、硬件版本、软件和互通条件仍需工程审核。

普通版规格书第 3、5 页区分 PCB V1.1 与 V2.0：前者使用模块 TXEN / RXEN 引脚控制天线开关，后者由芯片内部控制并有 ESD 保护。第 6 页引脚图标为 V2.0，不能在未确认版本时直接套用于 V1.1。

## 参数与频段

| 项目 | LoRa1278 普通版 | LoRa1278-C1 | LoRa1278F30 |
| --- | --- | --- | --- |
| 工作电压 | 1.8–3.7 V，典型 3.3 V | 1.8–3.7 V，典型 3.3 V | 3–6.5 V，典型 5 V |
| 发射功率 | 规格书第 4 页列最高 20 dBm | 规格书第 4 页列最高 20 dBm | 规格书第 4 页列典型 30 dBm、最大 30.5 dBm；标称 1 W |
| 发射电流 | 20 dBm 时典型 120 mA | 20 dBm 时典型 120 mA | 30 dBm 时典型 600 mA、最大 650 mA |
| 接收灵敏度 | 第 4 页列典型 −139 dBm，LoRa、BW 125 kHz、SF12、CR 4/5 | 第 4 页列典型 −139 dBm，LoRa、BW 125 kHz、SF12、CR 4/5 | 第 4 页列同一条件下典型 −139 dBm；第 5 页表格数值不同，待核 |

三份规格书均描述 433 / 470 MHz 版本，具体订货频段和射频匹配需核对。F30 第 3 页写 433–460 MHz，第 4 页的 433 MHz 参数行写 400–460 MHz；两处范围不同，需确认实物版本与测试条件。地区频率和功率限制需另行核实。

## SPI 引脚资料

以下摘自普通版 V2.0 图、C1 与 F30 各自规格书第 6 页；接线、电平和天线电路需按具体型号与 PCB 审核。

| 信号 | 普通版 V2.0 图 | C1 | F30 |
| --- | --- | --- | --- |
| VCC | 11 | 13 | 1 |
| SCK / MISO / MOSI / NSS | 4 / 5 / 6 / 7 | 4 / 2 / 3 / 5 | 9 / 10 / 11 / 7 |
| NRESET / DIO0 | 12 / 10 | 6 / 14 | 5 / 6 |
| ANT | 14 | 9 | 16；15 脚天线地接法待核 |

F30 第 6 页表格将 3、4 脚列为 DIO5、DIO3，第 5 页应用图却标为 NC；第 5 页将 15 脚接地，第 6 页注释又称天线地不要连接电源地。需核对实物、原理图和 PCB，不能自行按其中一处确定接法。

## 待工程核对

- 普通版 V1.1 / V2.0 的实际标识、天线开关控制和软件；各版本供电、引脚、电平与射频匹配。
- F30 第 4 页在 LoRa、BW 125 kHz、SF12、CR 4/5 条件下列 −139 dBm，第 5 页速率与灵敏度表在 125 kHz、SF12 行列 −136 dBm；需确认测试条件和适用值。
- 确认 F30 的 433 MHz 频段范围、3 / 4 脚和 15 脚接法，实测供电峰值、输出功率及配置。
- 官网或规格书中的认证描述需逐型号核验证书、地区、版本与有效性；不同系列之间的互通和配件关系尚未实测。

## 相关内容

- [LoRa1276 系列资料预览](/wiki/zh/product-documentation/lora/spi/lora1276-series/)
- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
