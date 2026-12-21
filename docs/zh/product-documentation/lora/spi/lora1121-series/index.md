---
title: "LoRa1121 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa1121F33-2G4

- 来源：[官网产品页](https://www.nicerf.com/lora-module/lora-1121f33-2g4.html)和[LoRa1121F33-2G4 规格书 V1.3](https://www.nicerf.com/pdf/lora1121f33-2g4-2w-high-power-lr1121-module-v1.3.pdf)。

## 范围与版本

本页仅整理 LoRa1121F33-2G4，不能直接套用到 LoRa1121 或 LoRa1121F33-1G9。规格书第 3 页描述 Sub-GHz 和 2.4 GHz 射频及 LR1121 芯片；实际订货频段、协议、固件和天线均需核对，支持某种物理层不等于已完成协议栈或平台接入。

## 参数与引脚资料

| 项目 | 规格书摘录 | 条件与来源 |
| --- | --- | --- |
| 工作电压 | 3.0–5.5 V，典型 5 V | 第 4 页；第 5 页 SPI 等信号列 0–3.3 V，CE 列 0–5.5 V。 |
| 发射功率 | 433 MHz 最大 33 dBm；2.4 GHz 最大 30 dBm | 第 4 页；不同频段及实际供电条件不能混用。 |
| 发射电流 | 表中列小于 1200 mA | 第 4 页，2.4 GHz、5 V、1 W、TxPower=5；供电峰值和散热需实测。 |
| 射频端口 | 9 脚 ANT_2G4；10 脚 ANT | 第 5 页分别列 2.4 GHz 和 Sub-GHz，均需按实际版本核对天线。 |
| 控制与 SPI | 5 脚 CE；12–18 脚为 SCK、NSS、BUSY、MOSI、MISO、RESET、IRQ | 第 5 页；实际驱动、状态与复位时序需验证。 |

规格书第 5–6 页列 2.4 GHz 功率和电流随寄存器设置的变化；第 6 页提醒过高的设置及长时间最大发射可能损坏功放。实际发射配置、散热、负载与法规限制需要工程核对。

## 待工程核对

- 同为 F33-2G4 的 LoRa2021F33-2G4，规格书所列第 9 / 10 脚射频用途与本型号相反；不能仅凭外形或名称复用接线。
- 第 3 页 Sub-GHz 灵敏度写 −144 dBm，第 4 页同条件表格写 −142 dBm；需确认测试条件与指标。
- Sub-GHz 定制频率、不同频段功率、天线、供电和固件协议栈的适用范围均未经过工程审核或实测。

## 其他相关型号

以下型号尚未完成差异和资料审核，本页的具体参数及接线说明不自动适用于这些型号。

- [LoRa1121 官网产品页](https://www.nicerf.com/lora-module/lora1121-module.html)
- [LoRa1121F33-1G9 官网产品页](https://www.nicerf.com/lora-module/lora-1121f33-1g9.html)

## 相关内容

- [LoRa2021F33-2G4 资料预览](/wiki/zh/product-documentation/lora/spi/lora2021-series/)
- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
