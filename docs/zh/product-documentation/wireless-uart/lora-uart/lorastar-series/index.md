---
title: "LoRaStar 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理范围：** LoRaStar 系列资料；原 CMS 型号字段为 SX_TEST，真实型号待确认。

- 来源：[官网产品页](https://www.nicerf.com/lora-modulation/uart-lora-module-lorastar-series.html)和[LoRaStar 系列规格书 V1.4](https://www.nicerf.com/pdf/lorastar-series-star-network-serial-wireless-transmission-module-v1.4.pdf)。

## 适用范围与组网

官网目录该记录的型号字段为 `SX_TEST`，不是已确认的产品型号。官网标题及规格书使用 LoRaStar 系列名称；本页只整理该份系列资料，具体在售型号、硬件与固件版本需由 NiceRF Team 确认。

规格书第 3、7 页描述星型网络，并列中心、节点、路由和节点加路由四种工作模式；中心与节点通信，路由用于转发。不要据此推断与其他 LoRa、LoRaWAN 或 Mesh 产品互通；实际拓扑、跳数和配置条件仍需验证。

## 规格书所列型号差异

第 4–6、25 页列出下列型号和选项。不同频段、接口需分别订货；表中数据不能当作所有版本同时具备，电源和频段以实际型号为准。

| 型号 | 规格书列出的工作电压 | 第 25 页列出的频段选项 | 接口选项 |
| --- | --- | --- | --- |
| LoRaStar610 | 3.3–6.5 V | 433 / 470 / 868 / 915 MHz | TTL |
| LoRaStar611 | 3.3–6.5 V | 433 / 470 / 868 / 915 MHz | TTL / RS232 / RS485 |
| LoRaStar6100、LoRaStar6102 | 3.3–6.5 V | 433 / 470 / 868 / 915 MHz | TTL / RS232 / RS485 |
| LoRaStar6200 | 9–30 V | 433 / 470 MHz | TTL / RS232 / RS485 |
| LoRaStar6500 | 9–30 V | 433 / 470 MHz | TTL / RS232 / RS485 |

第 6 页注释列 CS、SET 与 TTL TXD / RXD 为 3.3 V 电平；接口版本和实际引脚仍需核对。第 19–20 页分别给出型号图与引脚表，不能将一种型号的接线套到另一种。

## 通信资料与待核事项

- 第 7–8 页的数据格式表写节点 Payload 为 225 字节、中心端包含 2 字节 ID 和 225 字节 Payload；这些长度是上限还是固定长度，以及实际帧格式和固件版本需确认。
- 第 20 页将 LoRaStar6200 与其他型号放在同一引脚表，并注明典型电源 5 V；第 5 页却将 LoRaStar6200 的工作电源列为 9–30 V。应按具体硬件核对，不能直接套用引脚表的 5 V。
- 第 19 页 LoRaStar610 配图的板面文字为 LoRa610PRO；图片和引脚定义是否适用于该型号需确认。第 20 页 LoRaStar6500 的 TXD / RXD 对接描述也需按接口和实物核对。
- 文件页脚和文件名为 V1.4，第 2 页修订记录的最后一项却标 V1.1；需确认修订记录、频段表和当前发布版本。
- 官网目录记录的真实型号、各选项、组网能力、配件和软件适用性均未完成工程审核或实测。

## 相关内容

- [星型组网模块](/wiki/zh/product-documentation/wireless-uart/star/)
- [UART 调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
