---
title: "SV6202"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV6202

- 来源：[SV6202 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv6202.html)及[规格书 V5.2](https://www.nicerf.com/pdf/sv6202-2w-industrial-wireless-data-transceiver-module-v5.2.pdf)。

## 接口、供电与射频参数

规格书第 3 页列出 SV6202-TTL、SV6202-232、SV6202-485 接口版本；各版本的电气电平与接线需分别确认。第 4 页注明 CS / SET 为 3.3 V，但 TXD / RXD 的 3.3 V 注释写的是 **SV611-TTL**，不能直接据此确认 SV6202-TTL。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 4 页 4.5–6.5 V，典型 5 V |
| 频段 | 第 3–4 页列 433 / 470 / 868 / 915 MHz 选项，按订货版本核对 |
| 空中速率 | 第 4 页 GFSK，1.2–115.2 kbps |
| 功率 | 第 3 页概述写 1 W，功能栏与第 4 页参数表上限写 +33 dBm（约 2 W），实际值待核 |
| 发射电流 | 第 4 页典型 900 mA @ +33 dBm，实际峰值与供电能力需验证 |
| 接收灵敏度 | 第 4 页典型 −121 dBm @ 1.2 kbps |

第 13 页列出 1 VCC、2 GND、3 TXD、4 RXD、5 SET、6 CS / NC。引脚图适用版本、电平和接线需核对原图与实物；不能把电源范围套用于其他 SV 系列。

## 待工程核对

- 功率的 1 W 与 +33 dBm 描述不同；确认适用版本、测试条件和订货功率。
- 第 4 页称默认版不支持休眠，第 13 页写默认版 CS / NC 悬空、定制休眠版不含自复位功能；确认具体版本的识别、休眠和电流。
- 确认 TTL 的 TXD / RXD 电平、RS232 / RS485 接口、天线、散热、频段、认证和实测互通；所列频段为不同选项，不表示每台设备覆盖全部频段。

## 相关内容

- [SV6300 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv6300/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
