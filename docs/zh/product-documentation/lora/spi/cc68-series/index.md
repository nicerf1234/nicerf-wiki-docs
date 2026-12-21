---
title: "LoRa-CC68 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** CC68-C1、CC68-C1-868/915、LoRa-CC68、LoRa-CC68-868、LoRa-CC68-868-T、LoRa-CC68-915、LoRa-CC68-915-T、LoRa-CC68-X1

- 来源：以下八个官网产品页均关联同一份 [LoRaCC68 系列规格书 V3.1](https://www.nicerf.com/pdf/loracc68-series-160mw-low-power-consumption-wireless-transceiver-module-v3.1.pdf)。

## 型号范围

| 目录型号与官网产品页 | 目录或规格书说明 | 待核事项 |
| --- | --- | --- |
| [CC68-C1](https://www.nicerf.com/lora-module/llcc68-lora-module-cc68-c1.html) | 规格书第 3 页按 433、470、868 等订货版本列出 C1。 | 此目录记录未写具体频段；按实物和订货资料确认。 |
| [CC68-C1-868/915](https://www.nicerf.com/lora-module/3438.html) | 规格书第 3 页的 CC68-C1-868 行描述 868 与 915 共用版本。 | 核对目录字段与规格书订货名称、实际射频配置及认证范围。 |
| [LoRa-CC68](https://www.nicerf.com/lora-module/3401.html) | 官网标题列 433 / 470 / 490 MHz；规格书第 3 页列出多个中心频率及可定制范围。 | 确认具体频段和实际订货版本，不假设单台覆盖所有频段。 |
| [LoRa-CC68-868](https://www.nicerf.com/lora-module/3400.html) | 官网标题标 868 MHz。 | 确认晶振、具体订货名称及认证资料。 |
| [LoRa-CC68-868-T](https://www.nicerf.com/lora-module/3403.html) | 官网标题提及 TCXO；规格书第 3 页列有 LoRa-CC68-868-TCXO。 | 确认 `-T` 与规格书 `-TCXO` 的对应、硬件和认证范围。 |
| [LoRa-CC68-915](https://www.nicerf.com/lora-module/llcc68-lora-module-lora-cc68.html) | 官网标题标 915 MHz。 | 确认晶振、具体订货名称及认证资料。 |
| [LoRa-CC68-915-T](https://www.nicerf.com/lora-module/wireless-transceiver-module.html) | 官网标题提及 TCXO；规格书第 3 页列有 LoRa-CC68-915-TCXO。 | 确认 `-T` 与规格书 `-TCXO` 的对应、硬件和认证范围。 |
| [LoRa-CC68-X1](https://www.nicerf.com/lora-module/llcc68-wireless-module-lora-cc68-x1.html) | 规格书第 3 页标示无屏蔽、小尺寸；第 9 页引脚表不同于 C1 和标准版。 | 按实际频段、硬件及引脚表核对。 |

规格书第 3 页的 C1-470 行名称含 470，但同一行写中心频率 490 MHz；具体标记和测试条件需工程确认。第 3 页分别提及 410–810 MHz 和 150–960 MHz 的可定制范围，不能将其当作每台设备的已验证频段或可合法使用范围。

## 规格书参数摘录

以下为 V3.1 第 3–4 页内容，尚未经过工程审核；第 4 页参数表的总条件为 VCC 3.3 V、50 Ω 负载。

| 项目 | 规格书摘录 | 条件 |
| --- | --- | --- |
| 工作电压 | 1.8–3.7 V，典型 3.3 V | 第 4 页。 |
| 射频范围 | 433 版本 400–450 MHz；470 版本 470–510 MHz；868 版本 848–888 MHz；915 版本 900–940 MHz | 第 4 页按版本列出；实际订货、匹配网络和地区规则仍需核对。 |
| 发射功率 | 规格书第 3 页写最大 22 dBm；第 4 页在典型值列标 22 dBm | 工作频段、供电、设置和测量条件待核。 |
| 接收电流 | 普通晶振小于 5 mA；TCXO 小于 6.5 mA | 第 4 页；对应晶振及测试条件需核对。 |
| 接收灵敏度 | 典型 −129 dBm | 第 4 页，LoRa、BW 250 kHz、SF10、CR 4/5。 |
| 接口 | SPI、BUSY、DIO1、复位 | 第 8–9 页；按具体型号使用不同引脚表。 |

## 引脚与硬件差异

规格书第 8 页将 CC68-C1 与 LoRa-CC68 列为同尺寸、同引脚定义，第 9 页另列 X1；实际版本和电路仍需逐项确认。

| 信号 | C1 / LoRa-CC68 表 | LoRa-CC68-X1 表 |
| --- | --- | --- |
| 电源 | 13 脚 VCC，1、8、10 脚 GND | 11 脚 VCC，5、6、7、9 脚 GND |
| SPI | 2 MISO、3 MOSI、4 SCK、5 NSS | 1 MISO、2 MOSI、3 SCK、4 NSS |
| 复位 / 状态 | 6 NRESET、15 DIO1、16 BUSY | 14 NRESET、12 DIO1、13 BUSY |
| 射频 | 9 ANT，规格书要求 50 Ω 天线 | 8 ANT，规格书要求 50 Ω 天线 |

第 8 页注明 C1 / 标准版的 11 脚 DIO3 在使用 TCXO 时可用于控制 TCXO；第 9 页 X1 引脚表没有列出该脚。晶振驱动、启动等待、未用脚、电平与射频布局需按实际硬件及芯片资料核对，不直接套用其他 LoRa 模块的接线。

## 待工程核对

- 逐条确认八个目录型号与 V3.1 规格书订货型号、晶振、频段、屏蔽结构及引脚的对应关系，特别是 `-T` 与 `-TCXO`、C1-470 与 490 MHz 的标示。
- 官网标题和规格书提及的 CE / FCC 适用型号、地区、频段、证书版本及有效性均尚未核验，不能直接认定整个系列已获认证。
- 核对实际发射功率、供电及射频匹配、SPI 驱动、TCXO 控制、固件和地区使用限制；通信、开发板与天线兼容性尚未实测。

## 相关内容

- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
