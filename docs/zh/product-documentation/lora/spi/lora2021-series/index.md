---
title: "LoRa2021 系列"
description: "对比 LoRa2021 与 LoRa2021F33-2G4 的频段、发射功率和供电，查阅接线、调试和测试方法。"
---

LoRa2021 和 LoRa2021F33-2G4 都使用 Semtech LR2021，通过 SPI 接入主控。两款模块的供电、SPI 引脚位置和发射功率不同。画原理图前，先核对模块丝印和对应的引脚图。

:::gallery[2]
![LoRa2021 模块](/wiki/media/lora2021-module-v13.webp)
![LoRa2021F33-2G4 模块](/wiki/media/lora2021f33-2g4-module-v13.webp)
:::

## 型号对比

| 项目 | [LoRa2021](#lora2021) | [LoRa2021F33-2G4](#lora2021f33-2g4) |
| --- | --- | --- |
| Sub-GHz 版本 | 433、470、868、915 MHz | 433、470、868、915 MHz |
| 高频段 | 支持 2.4 GHz，其他频段按订货版本核对 | 规格书列出 1.9–2.5 GHz |
| Sub-GHz 发射功率 | 最大 22 dBm | 433 / 470 MHz 典型 33 dBm，868 / 915 MHz 典型 30 dBm |
| 高频段发射功率 | 2.4 GHz 最大 12 dBm | 1.9–2.5 GHz 典型 30 dBm |
| 工作电压 | 1.8–3.6 V，典型 3.3 V | 3.0–5.5 V，典型 5 V |

功率口径按各自 V1.3 规格书的电气特性表填写。F33-2G4 的输出随供电电压变化。频率配置应与实物版本、天线和使用地的频段条件匹配。:ref[base]:ref[f33]

## LoRa2021

普通款使用 1.8–3.6 V 供电，典型值为 3.3 V。选天线和核对认证资料时，请使用模块的完整频段型号。

- [引脚图与接线说明](/wiki/zh/product-documentation/lora/spi/lora2021-series/pinout-and-hardware/#lora2021)
- [LoRa2021 资料下载](/wiki/zh/downloads/#lora2021)

## LoRa2021F33-2G4

高功率款的典型供电为 5 V，SPI 信号仍按 3.3 V 逻辑电平处理。低功耗设计还需核对 CE 拉低后主控引脚的状态。

- [引脚图、接线与 CE 控制](/wiki/zh/product-documentation/lora/spi/lora2021-series/pinout-and-hardware/#lora2021f33-2g4)
- [LoRa2021F33-2G4 资料下载](/wiki/zh/downloads/#lora2021f33-2g4)

## 接线与调试

:::related{layout="3"}
::article[product-documentation/lora/spi/lora2021-series/pinout-and-hardware]
::article[product-documentation/lora/spi/lora2021-series/quick-start]
::article[product-documentation/lora/spi/lora2021-series/testing]
:::

::::references
:::ref[base]
[LoRa2021 规格书 V1.3，第 4 页](https://www.nicerf.com/pdf/lora2021-ce-fcc-certified-dual-band-lora-wireless-communication-module-v1.3.pdf#page=4)
:::
:::ref[f33]
[LoRa2021F33-2G4 规格书 V1.3，第 5、8 页](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf#page=5)
:::
::::
