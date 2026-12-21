---
title: "EFR32"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** EFR32

- 来源：[官网产品页](https://www.nicerf.com/soc-transceiver-module/soc-transceiver-module-efr32.html)和[EFR32 规格书 V1.0](https://www.nicerf.com/pdf/efr32-soc-arm-cortex-4-amp-high-sensitivity-dsss-transceiver-module-v1.0.pdf)。

## 范围与选型

本页仅对应官网型号字段 EFR32 的资料。第 3 页描述基于 EFR32FG14 的射频 SoC 和 DSSS 等调制，适合按 SoC 方式开发；射频能力、软件协议栈和无线互通条件仍需按实际固件确认。

规格书第 7 页列出 EFR32-433、EFR32-490、EFR32-868、EFR32-915 四种中心频段订货型号；这不是单个设备同时覆盖四个频段的证明。实际在售版本、天线与射频参数需要核对。

## 参数与引脚资料

| 项目 | 规格书摘录 | 条件与来源 |
| --- | --- | --- |
| 工作电压 | 1.8–3.6 V，典型 3.3 V | 第 4 页；第 3 页写 1.8–3.8 V，两处范围需确认。 |
| 发射功率 | −43.5 至 22.9 dBm，典型 19 dBm | 第 4 页，1.2 kbps、DSSS、868 MHz、VCC 3.3 V。 |
| 接收灵敏度 | 典型 −128 dBm | 第 4 页，1.2 kbps、DSSS、868 MHz、VCC 3.3 V。 |
| 天线 | 50 Ω | 第 5 页 ANT 引脚；具体频段、接口和适配天线待核。 |
| 电源与复位 | 24 脚 VCC，7 脚 RESET | 第 5 页；原文写 RESET 低电平有效。 |
| 射频与特殊脚 | 13 脚 ANT；20 脚 PB13 | 第 5 页写无线工作时 PB13 不可用，需按实际硬件确认。 |

## 待工程核对

- 第 3 页写供电上限 3.8 V，第 4 页表格写 3.6 V；应确认适用的硬件版本和电源限制。
- 第 5 页将 6 脚 PF3 标注为 GPIO / TCXO，第 6 页框图在 TCXO 处标 PF4；晶振连接和该引脚是否可作普通 GPIO 需确认。
- 第 3 页列 128 KB Flash、16 KB RAM，第 6 页框图写最高 256 KB / 32 KB；需区分实际芯片配置与通用框图，不把上限当作该模块实际容量。
- 第 3 页将 DSSS、GFSK 等能力与具体无线协议混合描述；可用调制、协议栈、开发工具、示例及实际固件需分别确认。引脚和无线配置未经过硬件实测。

## 相关内容

- [通用开发教程](/wiki/zh/technical-guides/development/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
