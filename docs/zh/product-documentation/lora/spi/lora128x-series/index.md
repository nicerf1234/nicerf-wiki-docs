---
title: "LoRa1280 / LoRa1281 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa128X-C1

- 来源：[官网产品页](https://www.nicerf.com/lora-module/lora-wireless-transceiver-module.html)和[LoRa128X-C1 规格书 V1.0](https://www.nicerf.com/pdf/lora128x-c1-2.4ghz-long-distance-lora-wireless-transceiver-module-v1.0.pdf)。

## 适用范围与版本

本页仅整理官网 LoRa128X-C1 记录及其规格书，不能直接套用到 LoRa1280、LoRa1281 或其他 LoRa128x 记录。第 3 页列出四种子型号；晶振、天线和实际订货版本需要核对。

| 规格书所列型号 | 天线 | 规格书所列晶振 |
| --- | --- | --- |
| LoRa128X-C1-TIP | IPEX 接口 | 0.5 ppm TCXO |
| LoRa128X-C1-TA | 板载 PCB 天线 | 0.5 ppm TCXO |
| LoRa128X-C1-IP | IPEX 接口 | 10 ppm 晶振 |
| LoRa128X-C1-A | 板载 PCB 天线 | 10 ppm 晶振 |

第 3 页描述 SX1280 / SX1281、LoRa、FLRC、FSK 和测距功能；具体芯片、调制与测距能力需按实际子型号、固件和应用验证，不能据此认为与其他设备互通。

## 参数和接口资料

| 项目 | 规格书摘录 | 条件与来源 |
| --- | --- | --- |
| 工作频率 | 2400–2500 MHz | 第 4 页；实际频点和本地法规需核对。 |
| 工作电压 | 1.8–3.7 V，典型 3.3 V | 第 4 页。 |
| 发射功率 | −18 至 12.5 dBm | 第 4 页，VCC 3.3 V；具体配置和测量条件见原文。 |
| 接收灵敏度 | 典型 −132 dBm | 第 4 页，LoRa、0.476 kbps。 |
| MCU 接口 | SPI：NSS、SCK、MOSI、MISO | 第 6 页；BUSY、NRESET、DIO 的控制及驱动需按具体芯片和固件核对。 |

规格书第 6 页注明 TCXO 版本需控制 `TCXOEN` 并等待启动；普通晶振版本该脚悬空。第 7 页针对不同晶振版本分别给出示意电路。引脚、电平、时序和电源设计应与订货版本和实物核对后使用。

## 待工程核对

- 第 6 页将 1 脚列为 ANT 并描述 50 Ω 天线，第 3 页又区分 IPEX 和板载 PCB 天线；不同版本的射频连接与匹配方式需确认。
- 第 9 页说明所示普通演示板不提供测距功能，并引用另一个测距演示板文件；演示板型号、测距程序及适用性尚未核实。
- 不同晶振版本的 TCXOEN 控制、芯片型号、测距能力、驱动、天线与实际软件版本均未实测。

## 其他相关型号

以下型号尚未完成差异和资料审核，本页的具体参数及接线说明不自动适用于这些型号。

- [LoRa1280-T 官网产品页](https://www.nicerf.com/lora-module/12238.html)
- [LoRa1280/ LoRa1281 官网产品页](https://www.nicerf.com/lora-module/lora-module-lora128x.html)
- [LoRa1280F27 官网产品页](https://www.nicerf.com/lora-module/sx1280-lora-module-lora1280f27.html)
- [LoRa1280F27-TCXO 官网产品页](https://www.nicerf.com/lora-module/2-4ghz-rf-module-lora1280f27-tcxo.html)
- [LoRa1281-T 官网产品页](https://www.nicerf.com/lora-module/3391.html)
- [LoRa1281F27 官网产品页](https://www.nicerf.com/lora-module/2-4ghz-lora-module-lora1281f27.html)
- [LoRa128X-T 官网产品页](https://www.nicerf.com/lora-module/2-4-ghz-transmitter-and-receiver-lora1281-tcxo.html)

## 相关内容

- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
