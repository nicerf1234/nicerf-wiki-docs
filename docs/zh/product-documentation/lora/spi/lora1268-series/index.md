---
title: "LoRa1268 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa1268、LoRa1268F30、LoRa1268F30-Mini

- 来源：[LoRa1268 产品页](https://www.nicerf.com/lora-module/sx1268-wireless-module-lora1268.html)及[LoRa126X 规格书 V2.3](https://www.nicerf.com/pdf/lora126x-160mw-low-power-consumption-wireless-transceiver-module-v2.3.pdf)；[LoRa1268F30 产品页](https://www.nicerf.com/lora-module/sx1268-wireless-module-lora1268f30.html)及[LoRa126XF30 规格书 V2.5](https://www.nicerf.com/pdf/lora126xf30-2w-high-power-wireless-transceiver-module-v2.5.pdf)；[LoRa1268F30-Mini 产品页](https://www.nicerf.com/lora-module/lora1268F30-Mini.html)及[Mini 规格书 V2.2](https://www.nicerf.com/pdf/lora1268f30-mini-high-performance-small-size-1w-lora-module-v2.2.pdf)。

## 范围与型号差异

本页分别整理 LoRa1268、LoRa1268F30 和 LoRa1268F30-Mini；三款的供电、功率、引脚和射频版本不同，不能按同一电路直接替换。具体订货、固件和互通条件尚未实测。

标准版规格书第 3 页列出 LoRa1268-433 和 LoRa1268-470；F30 规格书第 3 页另列 LoRa1268F30 与 LoRa1268F30-T，分别描述普通晶振与 TCXO。型号后缀、实际晶振和频段需按订货版本确认，不能推断每台设备覆盖全部可定制范围。

| 项目 | LoRa1268 | LoRa1268F30 | LoRa1268F30-Mini |
| --- | --- | --- | --- |
| 规格书供电 | 第 4 页：1.8–3.7 V，典型 3.3 V | 第 4 页：3–6.5 V，典型 5 V | 第 4 页分别列 VCC 3–4.2 V、`+3.3V` 1.8–3.5 V；第 7 页对 VCC 下限另写 3.7 V，待核 |
| 功率 | 第 3 页列最高 22 dBm | 第 3–4 页列高功率版本；433 / 470 MHz 在 5 V 条件下表列 31–33 dBm | 第 3–4 页列 4 V 条件下最高 30 dBm；功率档和供电待核 |
| 频率资料 | 第 3 页列 433 / 470 MHz 版本；第 4 页分别给出版本参数 | 第 3 页列 433 / 470 MHz 版本及可定制范围 | 第 4 页区分无滤波和加滤波的接收频率范围 |
| 代表性发射电流 | 第 4 页在 433 / 470 MHz 列小于 110 mA | 第 4 页在 5 V、30 dBm、433 / 470 MHz 列 500–600 mA | 第 4 页在 4 V、30 dBm 条件下写小于 1000 mA，同页功率表部分值更高，待核 |

三份规格书列出 LoRa 与 (G)FSK 功能；频段、功率和地区使用限制必须按实际版本与当地要求核对，不将宣传参数当作现场实测结果。

## 引脚资料

以下是各规格书引脚表的名称摘录，**不是接线指令**；实际电源、方向、时序和外部电路需工程确认。

| 信号 | LoRa1268 | LoRa1268F30 | LoRa1268F30-Mini |
| --- | --- | --- | --- |
| 电源 | 第 7 页：13 VCC | 第 8 页：1 VCC | 第 7 页：11 VCC 与 5 `+3.3V`；两处说明待核 |
| SCK / MISO / MOSI / NSS | 第 7 页：4 / 2 / 3 / 5 | 第 8 页：9 / 10 / 11 / 7 | 第 7 页：16 / 14 / 15 / 17；SCK 方向标注待核 |
| NRESET / BUSY | 第 7 页：6 / 16 | 第 8 页：5 / 6；NRESET 描述待核 | 第 7 页：18 / 8 |
| ANT | 第 7 页：9 | 第 8 页：16 | 第 7 页：1 |

## 待工程核对

- LoRa126X 规格书第 3 页对 LoRa1268-433 / 470 列 10 ppm 普通晶振，第 4 页总注释却称默认发货为 TCXO；需确认实际订货晶振、DIO3 用途和启动控制。
- F30 规格书第 8 页将 5 脚命名为 NRESET，描述却写电源地；必须核对实物及原理图，不能按错误描述接线。
- Mini 第 4 页写功放 VCC 为 3–4.2 V，第 7 页 VCC 引脚写 3.7–4.2 V；5 脚 `+3.3V` 的 I/O 列标 O，描述却称射频芯片电源输入，16 脚 SCK 的 I/O 列也标 O。实际电源、电平和引脚方向须先确认。
- Mini 第 4 页在 4 V、30 dBm 条件下写发射电流小于 1000 mA，同页不同功率档表列出 1000、1040 和 1080 mA，并建议最高使用档位 6；需按实际档位、波形和供电能力复核。
- 核对三款的频段、射频功率、天线、驱动和认证适用范围；LoRa1268F30-Mini 的高灵敏度宣传值与第 4 页表格使用条件也需说明，现场效果尚未实测。

## 相关内容

- [LoRa1262 资料预览](/wiki/zh/product-documentation/lora/spi/lora1262-series/)
- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
