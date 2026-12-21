---
title: "SV-MESH 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV-MESH

- 来源：[官网产品页](https://www.nicerf.com/gfsk-modulation/uart-rf-modules-sv-mesh-series.html)和[SV-MESH 系列规格书 V2.1](https://www.nicerf.com/pdf/sv-mesh-series-mesh-network-modules-v2.1.pdf)。

## 型号范围与组网

官网目录型号字段为 SV-MESH。规格书第 3、6–8 页描述 GFSK 数传、节点和路由工作方式；路由模式用于转发同网络数据。具体型号、固件的组网限制、串口接口和兼容关系尚未实测，不能把系列所有选项视为同一设备同时具备。

规格书第 26 页列出的系列名称和选项如下；这是文件中的订货资料，实际在售型号及订货组合待核对。

| 规格书所列型号 | 标称功率 | 规格书列出的接口选项 |
| --- | --- | --- |
| SV610-MESH | 100 mW | TTL |
| SV611-MESH、SV612-MESH | 100 mW | TTL / RS232 / RS485 |
| SV613-MESH；SV614-MESH | 100 mW | 分别为 USB、RS232 |
| SV650-MESH | 500 mW | TTL / RS485 |
| SV651-MESH、SV652-MESH | 500 mW | TTL / RS232 / RS485 |
| SV653-MESH；SV654-MESH | 500 mW | 分别为 USB、RS232 |
| SV6202-MESH；SV6300-MESH；SV6500-MESH | 分别为 2 W、3 W、5 W | TTL / RS232 / RS485 |

## 电源与接口

规格书第 4 页按功率列出不同电压范围：100 mW 和 500 mW 为 3.3–6.5 V，2 W 为 4.5–6.5 V，3 W 为 9–18 V，5 W 为 9–30 V；USB 接口另列 4.5–5.5 V。需要先核对具体版本、供电能力和接口，不能对所有型号使用相同电源。

第 4 页注明 CS / SET 为 3.3 V，TTL 的 TXD / RXD 也为 3.3 V。第 16–21 页分别列出不同型号的引脚或接头；TTL、RS232、RS485 和 USB 为不同选项，实际接线必须查对应订货版本及原图。

## 通信资料与待核事项

- 规格书第 3、5 页列 433 / 470 / 868 / 915 MHz 为不同频段选项和 GFSK 空中速率；具体频率范围、功率和天线应按实际版本核对，不表示每台设备覆盖全部频段。
- 第 7 页写默认串口为 9600 bps、8N1，并要求通信双方核对频段、信道、网络 ID 和无线参数；该页还写单包不超过 56 字节。这些内容需按实际固件和接口验证。
- 第 16 页通用接线图写 12 V，但第 4 页中低功率型号允许范围最高为 6.5 V；不能将示意图电源直接用于全部型号。第 21 页 6500 的 TXD / RXD 对接文字与第 16 页交叉连接说明不同，需确认该版本实际接口和接线。
- 第 7 页延时表中，56 字节在 57600 bps 的数值高于 38400 bps 所列值；测试条件或表格数据需核对。

## 相关内容

- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [UART 调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
