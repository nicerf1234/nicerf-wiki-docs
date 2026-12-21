---
title: "DMR858S / DMR858M 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** DMR858M、DMR858S

- 来源：[DMR858M 官网产品页](https://www.nicerf.com/walkie-talkie-module/dmr858m.html)、[DMR858M 规格书 V1.2](https://www.nicerf.com/pdf/dmr858m-5w-digital-walkie-talkie-module-v1.2.pdf)、[DMR858S 官网产品页](https://www.nicerf.com/walkie-talkie-module/walkie-talkie-module-dmr858s-1.html)和[DMR858S 规格书 V1.1](https://www.nicerf.com/pdf/dmr858s-5w-all-in-one-walkie-talkie-module-datasheet-v1.1.pdf)。

## 适用范围与差异

本页分别摘录 DMR858M 和 DMR858S 两份规格书，不能将其中一款的供电、低功率档或连接方式直接套用到另一款。两份规格书均描述 DMR Tier II 和模拟对讲功能；具体频段、协议、固件和通信对象仍需核对与实测。

| 项目 | DMR858M | DMR858S | 来源与条件 |
| --- | --- | --- | --- |
| 工作电压 | 3.7–8.5 V，典型 8.0 V | 3.6–8.4 V，典型 4.0 V | 两份规格书均为第 5 页。 |
| 高 / 低功率档 | 5 W / 2 W | 5 W / 1 W | 两份规格书第 3 页；输出随电压、模式等条件变化。 |
| 频段版本 | UHF 400–470、VHF 134–174、350 频段 320–400 MHz | 同列三种可选频段 | 两份规格书第 3、5 页；不表示单台覆盖所有频段。 |
| 串口速率 | 57600 bps | 57600 bps | 两份规格书第 5 页；电平和协议版本待核。 |
| 结构描述 | 集成射频与音频功放等，框图含 DMR818S-5W 模块 | 板上集成 PTT、麦克风、信道和音量控件 | M 第 3–4 页、S 第 3、6 页；接口和实际配置需确认。 |

## 待工程核对

- DMR858M 第 5 页两处在 −117 dBm 条件下分别列 5% 和 4% 的数字接收 BER；同页高、低功率各有两行电流值，但未注明两行分别对应的模式。需确认测试条件和适用值。
- DMR858S 第 3 页写 −117 dBm 时 BER 小于 2%，第 6 页参数表同一接收电平列 4%；需确认指标和测试条件。
- DMR858M 第 4 页列出数字模式下不同电压的输出功率，DMR858S 第 5 页按模式和电压分别列出发射电流；实际供电峰值、散热、天线负载及可用功率档需核实。
- 两款的频段版本、配件、接线、协议与实物兼容性均未验证；不能因为同属 DMR858 就认定可以互换。

## 相关内容

- [DMR818S-5W 资料预览](/wiki/zh/product-documentation/walkie-talkie/dmr/dmr818s-series/)
- [通信距离测试](/wiki/zh/technical-guides/testing/wireless-range-test/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
