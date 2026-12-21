---
title: "LoRa 与 (G)FSK 怎么选"
description: "从通信距离、空口速率、功耗与抗干扰能力比较 LoRa 与 (G)FSK 调制方案。"
seoTitle: ""
image: ""
---

:::caution[预览内容]
本页用于整理调制与方案比较条件，尚待工程审核。具体型号支持的调制方式与参数以对应规格书及固件版本为准。
:::

LoRa 与 (G)FSK 属于不同的无线物理层调制方式。部分射频芯片硬件同时支持 LoRa 与 (G)FSK，但模块成品固件是否开放对应模式，需要逐型号核对规格书。

| 比较维度 | LoRa 方案 | (G)FSK 方案 |
| --- | --- | --- |
| 通信距离与抗干扰 | 扩频调制在较低速率下通常具备更高的接收灵敏度和链路预算，适合远距离或有遮挡场景 | 在中高数据速率下链路效率较高，适合中短距离或对吞吐量要求更高的场景 |
| 数据速率与延迟 | 低空口速率时单包空中传输时间较长，需核对包长与发送周期 | 往往可配置更高的空口速率，单包空中时间较短 |
| 供电与功耗 | 需结合空中时间、发射功率与休眠唤醒机制评估整机续航 | 需结合发包频率、工作电流与接收占空比评估功耗 |
| 典型产品形态 | [LoRa 模块](/wiki/zh/product-documentation/lora/)、[LoRa 数传模块](/wiki/zh/product-documentation/wireless-uart/lora-uart/) | [(G)FSK 与 DSSS 射频模块](/wiki/zh/product-documentation/fsk-dsss-rf/)、[(G)FSK 数传模块](/wiki/zh/product-documentation/wireless-uart/fsk-uart/) |

## 选型建议

1. 优先明确目标距离、单包数据量、传输周期、允许延迟与供电条件。
2. 若重点关注远距离与穿墙稳定性且数据量较小，优先评估 LoRa；若关注更高吞吐率、低空中延迟或与既有 (G)FSK 设备兼容，优先评估 (G)FSK。
3. 需确认通信两端使用相同调制方式、频段、频偏/带宽参数及协议格式，并在现场按[通信距离测试](/wiki/zh/technical-guides/testing/wireless-range-test/)验证。

相关入口：[无线数传模块选型](/wiki/zh/selection-guide/product-selection/wireless-data-modules/) · [LoRa 射频模块选型](/wiki/zh/selection-guide/product-selection/lora-rf-modules/) · [(G)FSK 射频模块选型](/wiki/zh/selection-guide/product-selection/fsk-rf-modules/)。
