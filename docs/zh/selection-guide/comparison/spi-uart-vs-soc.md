---
title: "SPI、UART 与无线 SoC 怎么选"
description: "从主机接口、硬件集成度、固件开发成本与调试重点比较 SPI 射频模块、UART 数传模块与无线 SoC 模块。"
seoTitle: ""
image: ""
---

:::caution[预览内容]
具体型号的接口电平、供电和功能须核对其规格书；本页尚待工程审核。
:::

| 需要确认的问题 | SPI 射频模块 | UART 数传模块 | 无线 SoC 模块 |
| --- | --- | --- | --- |
| 主机与架构 | 由外部主机 MCU 通过时钟、数据和片选信号控制射频芯片 | 内部已集成协议与 MCU，主机通过异步串口收发数据或指令 | 模块内部集成可编程 MCU 与射频前端，可直接运行用户应用固件 |
| 软件开发工作 | 需在主机侧实现驱动、初始化、寄存器/命令与收发控制 | 按模块提供的透传方式、AT 指令或上位机工具完成配置，开发周期短 | 需在芯片原厂 SDK 环境下开发应用逻辑与无线协议，可省去外部主控 MCU |
| 调试与集成重点 | 电平、接线、时钟模式、时序及射频状态机 | 电气接口标准（TTL / RS-232 / RS-485 / USB）、波特率、帧格式与参数配置 | 芯片工具链、Flash/RAM 资源、低功耗睡眠唤醒、外设引脚与烧录调试接口 |

SPI、UART 与无线 SoC 反映的是硬件架构与集成方式，本身不决定无线调制方式、频段或组网能力。

:::specs[ceshi]
- adada: sadadas
- sadad: asdasdf
- weqew: wewqewqew
- wqewq: wqewqeqweq
- [full] qewqewqewqdsadsaZC: ewqewqewqadaqeadnawnlweqnnalsnladlwnnnncalnlsalndlwneleqnwi2p1jpjwqepqwjeqmasdmacpnnaf
:::

1. 明确系统是否已有主控 MCU、可用接口类型以及允许的软件开发与维护成本。
2. 对照目标型号规格书核对供电范围、IO 电平、外设资源及所需控制引脚。
3. 按距离、速率、功耗和组网需求筛选具体产品，并在样机上完成实测验证。

相关入口：[LoRa SPI 射频模块](/wiki/zh/product-documentation/lora/spi/) · [LoRa SoC 模块](/wiki/zh/product-documentation/lora/soc/) · [无线 SoC 模块（非 LoRa）](/wiki/zh/product-documentation/fsk-dsss-rf/soc/) · [无线数传模块](/wiki/zh/product-documentation/wireless-uart/) · [通用开发教程](/wiki/zh/technical-guides/development/)。
