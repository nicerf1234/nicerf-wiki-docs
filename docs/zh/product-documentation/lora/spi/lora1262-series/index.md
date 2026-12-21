---
title: "LoRa1262 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa1262-868、LoRa1262-915、LoRa1262F30

- 本页分别整理 LoRa1262-868、LoRa1262-915 和 LoRa1262F30，不能把普通版的硬件连接套用于 F30。
- 来源：[LoRa126X V2.3 规格书](https://www.nicerf.com/pdf/lora126x-160mw-low-power-consumption-wireless-transceiver-module-v2.3.pdf)、[868 产品页](https://www.nicerf.com/lora-module/868mhz-sx1262-lora-module-lora1262.html)、[915 产品页](https://www.nicerf.com/lora-module/915mhz-lora-module-lora1262.html)；[LoRa1262F30 产品页](https://www.nicerf.com/lora-module/sx1262-lora-module-lora1262f30.html)及[LoRa126XF30 V2.5 规格书](https://www.nicerf.com/pdf/lora126xf30-2w-high-power-wireless-transceiver-module-v2.5.pdf)。

## LoRa1262-868 / 915：概述与参数

规格书第 3 页列出 SX1262、868/915 MHz 型号和 22 dBm 最大输出功率。第 4 页给出工作电压 1.8–3.7 V、典型 3.3 V；所列电气测试条件为 VCC 3.3 V、天线端接 50 Ω 负载。具体频段范围与订货版本需参照第 3–4 页。

## LoRa1262-868 / 915：硬件与开发

第 4 页有参考电路，第 7–8 页有引脚表。DIO3 在 TCXO 版本中用于 TCXO 控制；使用 SPI 驱动前应核对芯片资料、模块版本及实际引脚。不要将本规格书的供电和引脚要求直接套用于 LoRa1262F30。

### 规格书参数摘录

以下来自 LoRa126X V2.3 第 3–4 页，仅用于核对，不代替实物和工程审核。电流及灵敏度表的总体测试条件为 VCC = 3.3 V、天线端连接 50 Ω 负载。

| 项目 | 规格书所列值 | 条件或说明 |
| --- | --- | --- |
| 供电 | 1.8–3.7 V，典型 3.3 V | 第 4 页；接线前核对实际版本的电平及供电要求。 |
| 868 型号频率范围 | 848–888 MHz，中心 868 MHz | 第 4 页对应 868 MHz 版本。 |
| 915 型号频率范围 | 900–940 MHz，中心 915 MHz | 第 4 页对应 915 MHz 版本。 |
| 发射电流 | 小于 130 mA | 表中条件为 868 MHz 或 915 MHz；实际供电还需考虑瞬态。 |
| 接收灵敏度 | 典型 −133 dBm | LoRa、BW 125 kHz、SF10、CR 4/5；不能作为所有配置的灵敏度。 |
| 输出功率 | 最大 22 dBm | 发射配置和使用地区限制须另行确认。 |

第 3 页还列出 150–960 MHz 的可定制选项；不能因此认定默认出厂的 868 或 915 MHz 模块无需定制即可覆盖全部范围。规格书对认证的描述也需与实际型号、版本和证书核对。

### 硬件连接要点

VCC 为 13 脚，GND 为 1、8、10 脚，ANT 为 9 脚。TCXO 版本使用 DIO3 控制 TCXO；同封装模块也可能存在引脚差异。完整引脚、参考电源电路及接线注意事项见下方“引脚与硬件连接”。SPI 时序、初始化及收发代码尚未完成验证。

## LoRa1262F30：参数与版本

F30 使用不同规格书和封装。LoRa126XF30 V2.5 第 4 页列供电 3.0–6.5 V、典型 5 V；第 8 页将 1 脚列为 VCC、16 脚列为 ANT。普通 LoRa1262 的 VCC 和 ANT 分别为 13、9 脚，电源及引脚不能互换。

F30 第 4 页按频段列发射功率和电流：在 5 V、30 dBm 条件下，433 / 470 MHz 行电流为 500–600 mA，868 / 915 MHz 行为 600–700 mA；第 5–6 页不同功率及电压条件有其他测试值。第 3 页功能栏写最大 33 dBm @ 6 V，第 4 页 150 / 315 MHz 行上限写 34 dBm @ 5 V，适用版本与测试条件待核。

第 9 页列出以下订货名称：

| 普通晶振版本 | TCXO 版本 |
| --- | --- |
| LoRa1262F30-150 | LoRa1262F30-150-T |
| 未列普通晶振 240 MHz 型号 | LoRa1262F30-240-T |
| LoRa1262F30-315 | LoRa1262F30-315-T |
| 未列普通晶振 380 MHz 型号 | LoRa1262F30-380-T |
| LoRa1262F30-433 | LoRa1262F30-433-T |
| LoRa1262F30-470 | LoRa1262F30-470-T |
| LoRa1262F30-868 | LoRa1262F30-868-T |
| LoRa1262F30-915 | LoRa1262F30-915-T |

这些名称是规格书中的订货资料，实际在售组合和版本需确认；频段选项不表示单台设备覆盖全部范围。第 3 页在 TCXO 型号说明中写 230 MHz，第 9 页订货表写 240 MHz，需确认对应关系。第 8 页将 5 脚命名 NRESET，描述却写电源地；引脚功能尚未确认，不能直接按该描述接线。

## 待工程核对

- 核对 F30 的电源、功率、NRESET 描述、230 / 240 MHz 订货差异及实际型号；确认系列合写方式。
- 实测快速上手、驱动、接线及兼容配件；由 NiceRF Team 审核并确认维护分工。
- 确认默认 868/915 MHz 版本与可定制频率范围的关系、TCXO 配置，以及认证文件对应的实际硬件版本。

## 相关内容

- [引脚与硬件连接（仅 LoRa1262-868 / 915）](/wiki/zh/product-documentation/lora/spi/lora1262-series/pinout-and-hardware/)
- [LoRa1262 开发板资料（适用型号待核）](/wiki/zh/antennas-accessories/demo-kits/lora/#demo-demo-board-for-lora-module-lora1262)
- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
