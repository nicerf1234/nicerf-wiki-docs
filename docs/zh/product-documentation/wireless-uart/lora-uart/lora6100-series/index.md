---
title: "LoRa6100 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa6100Pro

- 本页仅适用于 LoRa6100Pro，不代表同系列所有型号支持相同接口或组网功能。
- 来源：[LoRa6100Pro V4.2 规格书](https://www.nicerf.com/pdf/lora6100pro-1w-lora-wireless-transceiver-data-transmission-module-v4.2.pdf)及[官网产品页](https://www.nicerf.com/uart-transceiver-module/lora-module-lora6100pro.html)。

## 概述与参数

规格书第 3 页列出透传、Mesh、AES128 和 TTL/RS232/RS485 等说明；应根据实际订货版本确认接口。第 4 页给出电源范围 3.3–6.5 V、典型 5.0 V；同页说明 CS、SET、TXD 和 RXD 为 3.3 V 电平。第 4 页在 5 V、TTL 条件下列出发送电流 `<600 mA`，不能将这一测试值当作所有版本、条件下的绝对上限。

## 硬件与配置

规格书第 5–10 页描述工作模式，第 10–18 页描述设置，第 18–19 页给出引脚和参考电路。连接前须确认所用电平版本、供电能力、天线和地线，并按该版本说明配置。

### 规格书参数摘录

以下来自 V4.2 第 4 页，不代表所有订货版本或实际测试结果。规格书第 3 页列出 TTL、RS-232 和 RS-485 选项，必须先确认实物接口；第 4 页对 CS、SET、TXD 和 RXD 的 3.3 V 说明不能简单替代对各接口版本的核对。

| 项目 | 规格书所列值 | 条件或说明 |
| --- | --- | --- |
| 供电 | 3.3–6.5 V，典型 5 V | 模块内部有 3.3 V 稳压；外部供电和信号接口须分别核对。 |
| 接收电流 | 小于 16 mA | 5 V、TTL 条件。 |
| 发射电流 | 小于 600 mA | 5 V、TTL 条件；电源设计还需核对实际峰值。 |
| 输出功率 | 433/470 MHz：最小 24、典型大于 29.5、最大 31 dBm | 表中条件为 5 V；适用频点和测试条件仍需核实。 |
| 输出功率 | 868/915 MHz：最小 21、典型大于 27、最大 28.5 dBm | 表中条件为 5 V；不能把 433/470 MHz 的功率直接套用。 |
| 灵敏度 | 典型 −139 dBm | 表中条件为 91 bps，其他速率不得直接套用。 |

### 引脚及休眠版本

第 18 页列 VCC、GND、TXD/A、RXD/B、SET 和 CS。TXD/A、RXD/B 的实际用途取决于订货接口，RS-485 的 A/B、TTL 和 RS-232 不能混接；SET 与 CS 的电平还须按实物版本核对。

**同一规格书第 18 页给出的 CS 逻辑在两个版本中相反：**默认版本为 CS 拉高或悬空时正常通信、拉低时休眠；低功耗版本为 CS 拉低时正常通信、拉高或悬空时休眠。不能在不知道所购版本时统一使用其中一种接法。第 18 页分别标注默认版本休眠电流 `<200 μA` 和低功耗版本 `<15 μA`；第 4 页却列 `<250 μA`、可定制 `<5 μA`，并在备注中提到 15 μA 版本，具体对应关系需工程师确认。

第 3、5–6 页描述可配置的透传、加密和 Mesh 模式；第 10–18 页给出配置指令。不同模式的参数、组网及兼容范围应按实际固件和配套产品验证，不能将宣传距离或覆盖范围当成实测结果。

## 待工程核对

- 第 4 页对低休眠电流定制版本分别出现 15 μA 和 `<5 μA` 的说法，需工程师澄清适用版本。
- 核对系列其他型号、实际组网和命令，完成接线与首次通信实测。
- 确认第 18 页所列默认版与低功耗版相反的 CS 逻辑、实际硬件识别方式及休眠电流指标；核对 TTL、RS-232、RS-485 各版本的引脚和电平。

## 其他相关型号

以下型号尚未完成差异和资料审核，本页的具体参数及接线说明不自动适用于这些型号。

- [LoRa6100DZ 官网产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora6100dz.html)
- [LoRa6100II-1W 官网产品页](https://www.nicerf.com/uart-transceiver-module/12888.html)
- [LoRa6100II-2W 官网产品页](https://www.nicerf.com/uart-transceiver-module/llcc68-lora-module-lora6100ii.html)
- [LoRa6100Pro-mini 官网产品页](https://www.nicerf.com/uart-transceiver-module/lora6100pro-mini.html)

## 相关内容

- [UART 调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [丢包与通信不稳定](/wiki/zh/troubleshooting/by-symptom/packet-loss/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
