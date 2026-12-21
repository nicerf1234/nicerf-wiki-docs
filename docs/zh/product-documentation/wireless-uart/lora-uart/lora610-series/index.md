---
title: "LoRa610 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa610II、LoRa610Pro

- 来源：[官网产品页](https://www.nicerf.com/uart-transceiver-module/llcc68-lora-module-lora610ii.html)和[LoRa610II 规格书 V1.7](https://www.nicerf.com/pdf/lora610ii-160mw-low-current-lora-uart-module-v1.7.pdf)。
- LoRa610Pro 来源：[官网产品页](https://www.nicerf.com/uart-transceiver-module/uart-lora-module-lora610pro.html)及[规格书 V4.3](https://www.nicerf.com/pdf/lora610pro-100mw-lora-wireless-transceiver-data-transmission-module-v4.3.pdf)。

## LoRa610II：范围与组网

本节只适用于 LoRa610II，不能直接套用到 LoRa610Pro。规格书第 6–7 页描述非 Mesh 和 Mesh 工作模式，Mesh 中可设置节点、路由或节点加路由；实际固件、跳数和与其他型号的互通条件需确认。

规格书第 19 页列出 LoRa610II-433、LoRa610II-470、LoRa610II-868、LoRa610II-915 四种 TTL 频段版本，需按订货版本核对，不表示一台模块覆盖全部频段。

| 项目 | 规格书摘录 | 来源与条件 |
| --- | --- | --- |
| 工作电压 | 1.8–3.7 V，典型 3.3 V | 第 4、18 页。 |
| 最大发射功率 | +22 dBm，约 160 mW | 第 3–4 页；具体频段、供电及配置需核对。 |
| 无线速率 | 1312–62500 bps | 第 4 页，LoRa；配置和适用条件需核对。 |
| 串口与天线 | TTL；3 / 4 脚 TXD / RXD，9 脚 ANT | 第 3、18 页；连接与电平需实测。 |

## LoRa610Pro：参数与接口

LoRa610Pro 第 4 页列电源 3.3–6.5 V、典型 5 V，空中速率 91–17353 bps、最大发射功率 +20 dBm；与 LoRa610II 的供电、速率和功率不同。第 3–4 页列 433 / 470 / 868 / 915 MHz 频段选项，具体订货版本和互通需确认。

第 19 页列 3 CS、4 RXD、5 TXD、8 ANT、14 VCC；LoRa610II 的串口、天线和电源位置不同，不能按相同编号接线。第 19 页写默认版 CS 高电平或悬空通信、低电平休眠，低功耗版却相反；实际版本、控制逻辑和电流需核对。

第 22 页列出 LoRa610Pro-433、LoRa610Pro-470、LoRa610Pro-868、LoRa610Pro-915 订货名称；实际在售组合及固件适用性待确认。

## 待工程核对

- 第 18 页将 CS 写为低电平工作、高电平或悬空休眠；第 6 页及第 19 页 FAQ 却描述 CS 高电平或悬空用于通信。第 18 页 SET 的使能条件也需与 CS 状态一起确认，不据此给出接线指令。
- 第 4 页休眠电流表写小于 5 μA，备注却将 15 μA 版本称为更低功耗；需确认版本和测试条件。
- 第 7 页描述跳数为 0 与大于 0 的设备不能互通，并另述兼容旧版本的设置；实际固件、跳数、节点 ID 和兼容条件尚未实测。
- LoRa610Pro 默认版与低功耗版的 CS 控制相反；确认版本识别、供电、天线和与 LoRa610II 的互通。

## 相关内容

- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [UART 调试](/wiki/zh/technical-guides/development/uart-debugging/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
