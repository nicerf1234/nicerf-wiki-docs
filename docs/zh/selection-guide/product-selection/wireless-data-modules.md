---
title: "无线数传模块选型"
description: "比较 LoRa UART、FSK UART、Mesh 与星型组网等无线数传模块的选型条件与核对要点。"
seoTitle: ""
image: ""
---

:::caution[预览内容]
本页用于整理无线数传模块选型与比较条件，尚待工程审核。具体型号的无线功能、接口及组网能力以对应规格书和固件版本为准。
:::

LoRa 与 (G)FSK 描述无线调制方式；UART、RS-232、RS-485 等描述主机与模块之间的串行接口。选择无线数传模块时，需要分别确认无线链路、主机接口和组网协议。部分射频芯片可支持多种调制方式，但不能由芯片能力推断模块固件一定开放了这些功能。

| 选型维度 | 需要核对的内容 |
| --- | --- |
| 通信距离与可靠性 | 比较相同环境下的频段、发射功率、接收性能、天线、遮挡和干扰；用实际应用要求的成功接收比例测试，不只比较宣传的最远距离。 |
| 数据量与延迟 | 比较可配置空口速率、单包长度、发送间隔和重发方式；串口波特率不等于无线空口速率。 |
| 供电与功耗 | 对照各型号的供电范围、发送和接收电流、休眠条件与唤醒方式；记录测试电压和工作状态。 |
| 主机接口 | 核对实际订货版本使用的接口、电平、接线、串口参数及配置方式。TTL、RS-232、RS-485 或 USB 不能视作相同电气接口。 |
| 组网和互通 | 确认型号与固件是否支持所需的点对点、Mesh 或星型方式，以及地址、协议和配置限制；同为 LoRa 或 (G)FSK 不代表两个模块自动互通。 |
| 使用地区 | 按部署地和设备条件核对频率、功率及其他适用规定，不能将某个频段视为全球通用。 |

## 产品分类入口

- [LoRa 数传模块](/wiki/zh/product-documentation/wireless-uart/lora-uart/)
- [(G)FSK 数传模块](/wiki/zh/product-documentation/wireless-uart/fsk-uart/)
- [全双工无线数传模块](/wiki/zh/product-documentation/wireless-uart/special-uart/)
- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [星型组网模块](/wiki/zh/product-documentation/wireless-uart/star/)

## 选择和验证步骤

1. 先列出距离、遮挡、数据量、延迟、供电和地区要求，参考 [LoRa 与 (G)FSK 怎么选](/wiki/zh/selection-guide/comparison/lora-vs-fsk/) 与 [点对点、星型与 Mesh 组网怎么选](/wiki/zh/selection-guide/comparison/p2p-star-vs-mesh/)。
2. 按具体型号规格书核对接口（参考 [TTL、RS-232 与 RS-485 怎么选](/wiki/zh/selection-guide/comparison/ttl-rs232-vs-rs485/)）、无线参数和文件版本。
3. 使用同样的消息长度、发送间隔、安装条件和测试环境做[通信距离测试](/wiki/zh/technical-guides/testing/wireless-range-test/)，记录配置和发送、接收数量，再根据结果取舍。

参考：[Semtech SX1262 产品资料](https://www.semtech.com/products/wireless-rf/lora-connect/sx1262) · [Texas Instruments 无线基础资料](https://www.ti.com/lit/ml/slap127/slap127.pdf) · [SPI、UART 与无线 SoC 怎么选](/wiki/zh/selection-guide/comparison/spi-uart-vs-soc/)。
