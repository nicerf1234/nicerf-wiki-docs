---
title: "LoRa2021 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa2021F33-2G4、LoRa2021

- 来源：[官网产品页](https://www.nicerf.com/lora-module/lora2021f33-2g4.html)和[LoRa2021F33-2G4 规格书 V1.3](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf)。
- 普通 LoRa2021 来源：[官网产品页](https://www.nicerf.com/lora-module/lora2021.html)及[规格书 V1.3](https://www.nicerf.com/pdf/lora2021-ce-fcc-certified-dual-band-lora-wireless-communication-module-v1.3.pdf)。

## LoRa2021F33-2G4：范围与版本

本节只适用于 LoRa2021F33-2G4，不能直接套用到普通 LoRa2021。规格书第 3 页描述 LR2021、Sub-GHz 和 1.9–2.5 GHz 射频，并提及多种物理层与第三方协议栈；实际芯片、软件、频段、协议许可和互通能力需逐项确认，不能据此认定所有协议已可直接使用。

## LoRa2021F33-2G4：参数与引脚资料

| 项目 | 规格书摘录 | 条件与来源 |
| --- | --- | --- |
| 工作电压 | 3.0–5.5 V，典型 5 V | 第 5 页；第 6 页 SPI 等信号列 0–3.3 V，CE 列 0–5.5 V。 |
| 发射功率 | 433 / 470 MHz 典型 33 dBm；1.9–2.5 GHz 典型 30 dBm | 第 5 页；实际频段、供电与设置需核对。 |
| 发射电流 | 表中列小于 900 mA | 第 5 页，2.4 GHz、5 V、1 W、TxPower=5；供电峰值和散热需实测。 |
| 射频端口 | 9 脚 ANT；10 脚 ANT-2G4 | 第 6 页分别列 Sub-GHz 和 2.4 GHz，需按实际版本核对天线。 |
| 控制与 SPI | 5 脚 CE；12–18 脚为 SCK、NSS、BUSY、MOSI、MISO、RESET、IRQ | 第 6 页；实际驱动和时序需验证。 |

第 6 页描述拉低 CE 进入断电休眠时，还需将与模块相连的 MCU 引脚置低以减少漏电；实际顺序、IO 状态与固件需工程验证。第 7 页提示 1.9–2.5 GHz 高功率设置可能增加电流、降低输出，长时间最大发射可能损坏功放；应核对配置、负载及散热。

## 普通 LoRa2021：参数与引脚

普通 LoRa2021 V1.3 第 4 页列 1.8–3.6 V、典型 3.3 V；Sub-GHz 最大发射功率 22 dBm，2.4 GHz 最大 12 dBm。它与 F33-2G4 的 3.0–5.5 V 电源和功率不同，不能互换电路或直接复用引脚说明。

第 6 页列 1 VCC、3 MISO、4 MOSI、5 SCK、6 NSS、7 BUSY、9 Sub-GHz ANT、10 2.4G / S 天线、13 VTCXO、14 RST。实际射频频段、晶振、接口电平、软件和天线仍需按实物及原图核对。

第 4 页在 433 MHz 发射电流行写典型栏 <120 mA；第 7 页 433 MHz、3.3 V 的功率档位表列最高档 128 mA。两处功率设置与测试条件需确认，不能将任一数值当作所有工况的峰值。第 8 页的演示板图片标有 LoRa1121，正文却介绍 LoRa2021 演示板，适用板卡与模块版本需核对。

规格书第 3 页提到不同物理层及需第三方协议栈的功能；具体协议栈、授权、频段和固件尚未验证，不代表开箱即可使用所列协议或卫星服务。

## 待工程核对

- LoRa1121F33-2G4 规格书所列第 9 / 10 脚射频用途与本型号相反；不能仅凭外形或名称复用接线。
- 第 3 页写 Sub-GHz 灵敏度最高 −144 dBm，第 5 页同条件表格写 −143 dBm；需确认指标及测试条件。第 5 页 2.4 GHz 灵敏度还区分 Bypass ON / OFF，实际配置需核对。
- 频段与天线匹配、协议栈授权和软件、休眠时 MCU 引脚状态、功放设置及实物性能尚未审核或验证。
- 普通 LoRa2021 的 433 MHz 发射电流表、演示板图片中的 LoRa1121 名称、认证及软件适用性需核对；两款电源、引脚和互通均未实测。

## 相关内容

- [LoRa1121F33-2G4 资料预览](/wiki/zh/product-documentation/lora/spi/lora1121-series/)
- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
