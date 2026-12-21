---
title: "LoRa1276 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa1276-868、LoRa1276-915、LoRa1276-C1-868、LoRa1276-C1-915、LoRa1276F30

- 来源：[LoRa1276-868](https://www.nicerf.com/lora-module/sx1276-lora-module-lora1276-1.html)和 [LoRa1276-915](https://www.nicerf.com/lora-module/sx1276-lora-module-lora1276.html) 关联[LoRa127X 规格书 V3.1](https://www.nicerf.com/pdf/lora127x-100mw-lora-wireless-transceiver-module-v3.1.pdf)；[LoRa1276-C1-868](https://www.nicerf.com/lora-module/long-range-lora-module-lora1276-c1.html)和 [LoRa1276-C1-915](https://www.nicerf.com/lora-module/sx1276-lora-module-lora1276-c1.html) 关联[LoRa127X-C1 规格书 V3.2](https://www.nicerf.com/pdf/lora127x-c1-100mw-lora-wireless-transceiver-module-v3.2.pdf)；[LoRa1276F30](https://www.nicerf.com/lora-module/high-power-lora-module-lora1276f30.html)关联[F30 规格书 V3.3](https://www.nicerf.com/pdf/lora1276f30-500mw-wireless-tranceiver-module-v3.3.pdf)。

## 适用型号与版本

本页分别整理上述五条目录记录。三份规格书均描述 SX1276、LoRa 及 SPI 射频模块，但供电、功率、天线开关和引脚不同；实际固件、频段、软件与互通条件尚未验证。

普通版规格书第 3、5 页区分 PCB V1.1 与 V2.0：前者使用模块 TXEN / RXEN 引脚控制天线开关，后者由芯片内部控制并有 ESD 保护。第 6 页引脚图标为 V2.0，不能在未确认硬件版本时直接套用到 V1.1。

## 供电与射频资料

下表摘自各规格书第 3–4 页，仍需按型号、射频版本和测试条件审核；实际频段与地区使用限制需确认。

| 项目 | LoRa1276-868 / 915 普通版 | LoRa1276-C1-868 / 915 | LoRa1276F30 |
| --- | --- | --- | --- |
| 工作电压 | 1.8–3.7 V，典型 3.3 V | 1.8–3.7 V，典型 3.3 V | 3–6.5 V，典型 5 V |
| 发射功率 | 规格书列最高 20 dBm | 规格书列最高 20 dBm | 规格书列最高 27 dBm、约 500 mW |
| 发射电流 | 20 dBm 时典型 120 mA | 20 dBm 时典型 120 mA | 868 MHz、27 dBm 时典型 400 mA、最大 450 mA |
| 接收灵敏度 | 典型 −139 dBm；LoRa、BW 125 kHz、SF12、CR 4/5 | 典型 −139 dBm；LoRa、BW 125 kHz、SF12、CR 4/5 | 典型 −139 dBm；LoRa、BW 62.5 kHz、SF12、CR 4/5 |

普通版及 C1 的订货型号分别标 868 / 915 MHz；F30 规格书列出两种频段版本。可定制频率不等于每台设备覆盖全部范围，也不等于每个地区都允许使用。

## SPI 引脚资料

以下按普通版 V2.0 图、C1 及 F30 规格书第 6 页列出引脚名称；接线前必须核对实际 PCB、主机电平及射频电路。

| 信号 | 普通版 V2.0 图 | C1 | F30 |
| --- | --- | --- | --- |
| VCC | 11 | 13 | 1 |
| SCK / MISO / MOSI / NSS | 4 / 5 / 6 / 7 | 4 / 2 / 3 / 5 | 9 / 10 / 11 / 7 |
| NRESET / DIO0 | 12 / 10 | 6 / 14 | 5 / 6 |
| ANT | 14 | 9 | 16；15 脚天线地的接法需核对 |

F30 的 3、4 脚在第 6 页表格分别列 DIO5、DIO3，第 5 页应用图却标为 NC；需确认实际 PCB 和图表适用版本。F30 第 5 页图中 15 脚接地，第 6 页注释又称天线地不要连接电源地；需由工程师核对原理图及 PCB，不能仅凭其中一处选择接法。

## 待工程核对

- 普通版 V1.1 / V2.0 的实际标识、天线开关引脚和软件控制；C1 与 F30 的供电、电平、引脚及射频匹配。
- F30 第 3 页将 LoRa 数据速率上限写为 37.5 kbps，第 4 页参数表写 17.353 kbps；需确认调制设置、表格范围及实际测试条件。
- F30 的 3、4 脚和 15 脚接地说明存在上述图表差异，必须按实物和原理图确认。三份规格书均有功率放大配置说明，寄存器设置及允许发射功率需要按型号、地区和硬件验证。
- 官网或规格书中的 CE / FCC / IC 描述只作为来源线索；具体型号、证书版本、地区及有效性尚未审核，不能认定整个系列已获认证。

## 相关内容

- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
