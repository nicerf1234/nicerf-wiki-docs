---
title: "LoRa600Pro"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa600Pro

- 来源：[LoRa600Pro 产品页](https://www.nicerf.com/lora-modulation/lora-uart-rf-module-lora600pro.html)及[规格书](https://www.nicerf.com/pdf/lora600pro100mw-lora-wireless-transceiver-data-transmission-module-v4.2.pdf)。文件名、修订记录及第 3 页页脚为 V4.2，第 4–5、20 页页脚为 V4.1，实际文件版本待核。

## 参数与接口

规格书第 3–4 页描述 TTL 接口和收发分离的双天线设计，并提到 Mesh 模式。固件、具体天线、组网和互通均未实测。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 4 页 3.3–6.5 V，典型 5 V |
| 接口电平 | 第 4 页称 CS / SET 与 TXD / RXD 为 3.3 V |
| 频段 | 第 4 页分列 433 / 470 / 868 / 915 MHz 选项及对应范围 |
| 空中速率 | 第 4 页 LoRa，91–17353 bps |
| 发射功率 | 第 4 页上限 +20 dBm |
| 发射电流 | 第 4 页典型栏列 <130 mA，实际测试条件和峰值需确认 |
| 灵敏度 | 第 5 页典型 −139 dBm @ 91 bps |
| 休眠电流 | 第 4 页典型栏列 <200 μA，第 5 页另提 15 μA 定制版 |

第 20 页列 8 RX ANT、9 TX ANT、14 VCC、15 RXD、16 TXD、2 CS；两个射频端口的连接和实物引脚应逐项核对，不能按普通单天线模块接线。频段为订货选项，不表示单台覆盖全部频段。

## 待工程核对

- 第 20 页写默认版 CS 高电平或悬空通信、低电平休眠；低功耗版相反。需核对实物版本、引脚电平及休眠电流。
- 规格书 V4.2 与部分页面 Rev 4.1 混用，需确认适用硬件和固件；TX / RX 天线、供电峰值、Mesh 配置及与其他型号的互通均未实测。

## 相关内容

- [LoRa610II 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/lora-uart/lora610-series/)
- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
