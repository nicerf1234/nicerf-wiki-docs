---
title: "LoRa6103Pro"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa6103Pro

- 来源：[LoRa6103Pro 产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora6103pro.html)及[规格书 V4.2](https://www.nicerf.com/pdf/lora6103pro-1w-usb-lora-wireless-transceiver-data-transmission-module-v4.2.pdf)。

## 参数与接口

规格书第 3、19 页列 USB 接口，第 19 页图示 Mini USB、设置按钮、状态灯及天线接口；具体接口和配件以实物为准。第 3 页提到 Mesh 工作模式，软件、驱动、固件和实际互通均未实测。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 4 页 4.5–5.5 V，典型 5 V；第 5 页又提 4.2 V 电池，适用条件待核 |
| 频段 | 第 4 页分列 433 / 470 / 868 / 915 MHz 选项及对应范围 |
| 空中速率 | 第 4 页 LoRa，91–17353 bps |
| 功率 | 第 4 页按 433 / 470 MHz 和 868 / 915 MHz 分列范围；不同订货版本需确认 |
| 发射电流 | 第 4 页典型栏列 <600 mA @ +30 dBm；USB 供电能力和峰值需验证 |
| 接收灵敏度 | 第 4 页典型 −139 dBm @ 91 bps |

## 待工程核对

- 第 4 页供电下限为 4.5 V，第 5 页却称 4.2 V 电池适用；不能依据后者直接选择电源，需确认实物及适用范围。
- 第 3 页按原文写 `500mW/1W（+30/+27dBm）`，功率与 dBm 的排列不对应；需确认订货版本及各频段的实际输出功率。
- 确认 USB 供电峰值、驱动、设置按钮、频段和天线；Mesh 路由及与 LoRa6102Pro 或其他产品的兼容性尚未实测。

## 相关内容

- [LoRa6102Pro 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/lora-uart/lora6102pro/)
- [电脑无法连接](/wiki/zh/troubleshooting/by-symptom/pc-connection/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
