---
title: "LoRa6200 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa6200II、LoRa6200Pro

- 来源：[LoRa6200II 产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora6200ii.html)及[规格书 V1.2](https://www.nicerf.com/pdf/lora6200ii-2w-high-rate-lora-uart-module-v1.2.pdf)；[LoRa6200Pro 产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora6200pro.html)及[规格书 V2.2](https://www.nicerf.com/pdf/lora6200pro-2w-small-size-wide-voltage-serial-port-lora-wireless-networking-module-v2.2.pdf)。

## 型号与参数

本页区分 LoRa6200II 与 LoRa6200Pro。两份规格书都列 TTL / RS232 / RS485 接口选项和 Mesh 模式，但频段、速率、休眠电流及固件描述不同；不能默认互换或互通。

| 项目 | LoRa6200II | LoRa6200Pro |
| --- | --- | --- |
| 电源 | 第 4 页 9–30 V，典型 12 V | 第 4 页 9–30 V，典型 12 V |
| 频段资料 | 第 4 页列 433 / 470 / 868 / 915 MHz 选项 | 第 5 页列 433 / 470 MHz 选项 |
| 空中速率 | 第 4 页 LoRa，1312–62500 bps | 第 5 页 LoRa，91–17353 bps |
| 功率 | 第 4 页上限 +33 dBm | 第 5 页上限 +33 dBm @ 12 V、433 / 470 MHz |
| 发射电流 | 第 4 页典型栏列 <1.2 A @ 12 V、+33 dBm | 第 5 页典型栏列 <500 mA @ 12 V、+33 dBm |
| 休眠电流 | 第 4 页典型栏列 <240 μA，条件为 TTL / RS232 | 第 5 页典型栏列 <7 mA |
| 接收灵敏度 | 第 4 页典型 −129 dBm @ 1.3 kbps | 第 5 页典型 −139 dBm @ 91 bps |

各频段为订货选项，实际设备、天线和地区允许频率需核对。电流是规格书表中数值，实际峰值和散热条件尚未测试。

## 接口与控制资料

LoRa6200II 第 17 页、LoRa6200Pro 第 18 页均列出 1 VCC、2 GND、3 TXD/A、4 RXD/B、5 SET、6 CS。TTL、RS232 和 RS485 的电气电平不同；具体版本和端子方向应按原图与实物核对。LoRa6200Pro 第 4 页将 CS / SET 及 TXD / RXD 写为 3.3 V，但未在该句区分外部 RS232 / RS485 选项，适用范围待核。

两份规格书均描述普通模式和 Mesh 组网资料；网络模式、配置、固件版本及实际互通尚未验证，不能仅凭名称认定兼容。

## 待工程核对

- LoRa6200II 第 7 页写 CS 高电平休眠，第 17 页引脚表却写低电平休眠；须确认实际版本和控制逻辑后才能接线。
- 确认 LoRa6200II 和 LoRa6200Pro 的接口电平、频段、供电峰值、散热及休眠测试条件；两款的接线和参数不能互相套用。
- 确认 Mesh 模式、固件、配置软件和与其他 LoRa 数传设备的互通；本次未做硬件或无线测试。

## 相关内容

- [LoRa6102Pro 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/lora-uart/lora6102pro/)
- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
