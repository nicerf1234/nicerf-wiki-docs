---
title: "LoRa611 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa611Pro

- 来源：[官网产品页](https://www.nicerf.com/uart-transceiver-module/lora-rf-module-lora611pro.html)和[LoRa611Pro 规格书 V4.2](https://www.nicerf.com/pdf/lora611pro-100mw-lora-wireless-transceiver-data-transmission-module-v4.2.pdf)。

## 范围与组网

本页仅整理 LoRa611Pro。另一条目录记录的型号字段为 LoRa611PRODZ、官网标题为 LORA611DZ，其型号和资料对应关系尚待核对，不自动套用本页参数。

规格书第 3、7 页描述 LoRa 数传与 Mesh，并列节点、路由和节点加路由模式；TTL、RS232、RS485 为不同接口选项。不同设备的版本、频段、跳数和互通条件需实测。

| 项目 | 规格书摘录 | 来源与条件 |
| --- | --- | --- |
| 工作电压 | 3.3–6.5 V，典型 5 V | 第 4 页；具体接口和供电能力需核对。 |
| 发射功率 | 最高 +20 dBm，约 100 mW | 第 3–4 页。 |
| 接收灵敏度 | 典型 −139 dBm | 第 4 页，91 bps；不能当作所有速率的指标。 |
| 控制与接口 | CS / SET、TTL TXD / RXD 列为 3.3 V | 第 4 页；不同接口版本不能混接。 |

## 待工程核对

- 第 18 页将默认版与低功耗定制版的 CS 工作 / 休眠电平写为相反；第 4 页另列 15 μA 低功耗版本。需先识别实物版本并确认接线与休眠电流。
- 第 18 页列 TXD、RXD、SET、CS 等引脚，第 19 页给出应用图；实际接口、固件和连接未经过验证。
- 原目录 LoRa611PRODZ 与官网标题 LORA611DZ 的对应关系、功率和协议需单独审核；不凭名称确认兼容。

## 其他相关型号

以下型号尚未完成差异和资料审核，本页的具体参数及接线说明不自动适用于这些型号。

- [LoRa611II 官网产品页](https://www.nicerf.com/uart-transceiver-module/llcc68-lora-module-lora611ii.html)
- [LoRa611II-DZ 官网产品页](https://www.nicerf.com/uart-transceiver-module/lora-wireless-networking-module.html)
- [LoRa611PRODZ 官网产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora611dz.html)

## 相关内容

- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [UART 调试](/wiki/zh/technical-guides/development/uart-debugging/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
