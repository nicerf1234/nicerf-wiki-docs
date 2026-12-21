---
title: "SV6500 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV6500、SV6500Pro

- 来源：[SV6500 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv6500.html)及[规格书 V5.2](https://www.nicerf.com/pdf/sv6500-5w-industrial-wireless-data-transceiver-module-v5.2.pdf)；[SV6500Pro 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv6500pro.html)及[规格书 V1.2](https://www.nicerf.com/pdf/sv6500pro-5w-high-rate-long-distance-wireless-transceiver-module-ver1.2.pdf)。

## 型号与参数

本页区分 SV6500 和 SV6500Pro。两份规格书均列 TTL / RS232 / RS485 接口选项，但空中速率、组网描述与 CS 功能不同；实际接口、固件和接线需分别确认。

| 项目 | SV6500 | SV6500Pro |
| --- | --- | --- |
| 电源 | 第 4 页：9–30 V，典型 12 V | 第 4 页：9–30 V，典型 12 V |
| 功率 | 第 3 页概述写 1 W，功能栏及第 4 页上限写 +37 dBm（约 5 W），待核 | 第 4 页上限 +37 dBm（约 5 W） |
| 发射电流 | 第 4 页典型栏列 <1.8 A @ +37 dBm | 第 4 页典型栏列 <2 A @ +37 dBm |
| 空中速率 | 第 4 页 GFSK，1.2–115.2 kbps | 第 4 页 FSK，1.2–1000 kbps；第 3 页也提 4FSK，具体条件待核 |
| 休眠资料 | 第 4 页 TTL 栏写 <5 mA；第 14 页定制版写 <5 μA，版本与条件待核 | 第 4 页 TTL 栏写 <5 mA；第 13 页列 CS 低电平休眠，实物待核 |

规格书各自列出 433 / 470 / 868 / 915 MHz 频段选项及相应范围；实际订货版本、地区允许频点、天线和功率须核对。SV6500 第 3 页列出 SV6500-TTL、SV6500-232、SV6500-485 接口名称；实际在售组合待确认。

## 接口与组网资料

SV6500 第 14 页和 SV6500Pro 第 13 页均列 1 VCC、2 TXD、3 RXD、4 GND、5 A+、6 B−、7 SET、8 CS；但 SV6500 的 8 脚标为 CS / NC，描述默认版悬空及定制休眠版。SV6500Pro 的 8 脚列为 CS。两份引脚表的 TXD / RXD 连接文字与各自示意图中的交叉连接不同，信号方向应按实际接口版本核对。

两份规格书第 4 页将 CS / SET 标为 3.3 V，TTL 版本 TXD / RXD 也为 3.3 V。不得将电源电压直接视为串口或控制脚电平；电源峰值、散热和电缆接口均需按实际设备验证。

SV6500Pro 第 3 页提到 Mesh，第 12 页列普通 / Mesh 模式及节点、路由、节点兼路由选项，并说明 Mesh 开关状态需一致。以上是原文件描述，不代表组网步骤、互通范围或与 SV-MESH 的兼容性已实测；SV6500 是否支持相同功能也未确认。

## 待工程核对

- SV6500 的概述 1 W 与参数上限 +37 dBm 不同；确认硬件版本、实测功率及测试条件。
- 确认 SV6500 的 <5 mA 与定制版 <5 μA 所对应的版本及条件；核对两款 CS、串口信号方向和接口电平。
- 确认 SV6500Pro 的 FSK / 4FSK、Mesh 功能、固件、与其他型号的互通、射频频段、散热和认证。两款均未进行实物接线或无线测试。

## 相关内容

- [SV6300 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv6300/)
- [SV-MESH 组网资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv-mesh-series/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
