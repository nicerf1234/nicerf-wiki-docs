---
title: "LoRa6102Pro"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa6102Pro

- 来源：[LoRa6102Pro 产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora6102pro.html)及[规格书 V4.2](https://www.nicerf.com/pdf/lora6102pro-1w-lora-wireless-transceiver-data-transmission-module-v4.2.pdf)。

## 参数与接口

规格书第 3 页列出 TTL、RS232、RS485 接口选项及 Mesh 工作模式。接口版本、固件、频段和组网模式需按实际订货设备核对；规格书兼容性描述尚未经过互通测试。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 4 页 3.3–6.5 V，典型 5 V |
| 频段 | 第 4 页分列 433 / 470 / 868 / 915 MHz 选项及对应范围 |
| 空中速率 | 第 4 页 LoRa，91–17353 bps |
| 功率 | 第 4 页分别按 5 V、433 / 470 MHz 和 868 / 915 MHz 给出不同功率范围，不能混用 |
| 发射电流 | 第 4 页典型栏列 <600 mA；表中电流条件标 5 V、TTL |
| 接收灵敏度 | 第 4 页典型 −139 dBm @ 91 bps |
| 休眠电流 | 第 4 页典型栏列 <250 μA，并另提 15 μA 定制版本；第 19 页另有版本与电平说明，待核 |

第 18–19 页图表列出 VCC、GND、TXD/A、RXD/B、SET、CS；具体接线、接口电平、外接电源及天线按版本和实物核对。第 4 页将 CS / SET 及 TXD / RXD 写为 3.3 V 电平，但型号也列 RS232 / RS485 选项，外部各接口电平不能直接据此推定。

## 待工程核对

- 第 19 页写默认版 CS 高电平或悬空通信、低电平休眠；低功耗版却写低电平通信、高电平或悬空休眠。两版识别和控制方式需核对；第 4 页和第 19 页的休眠电流数值及条件也不同。
- 确认接口类型、电源峰值、功率、天线、频段与认证；Mesh、配置指令和与其他 LoRa 数传产品的兼容性均未实测。

## 相关内容

- [LoRa6103Pro 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/lora-uart/lora6103pro/)
- [LoRa6200 系列资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/lora-uart/lora6200-series/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
