---
title: "SA356-TX"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA356-TX

- 来源：[SA356-TX 产品页](https://www.nicerf.com/wireless-audio/wireless-audio-transmitter-module-sa356-tx.html)及[规格书 V1.2](https://www.nicerf.com/pdf/sa356-tx-5w-high-fidelity-wireless-audio-module-v1.2.pdf)。

## 参数与接口

规格书第 3 页将 SA356-TX 描述为使用 SA316-TX 的 5 W 发射应用板，并提到可搭配 SA326-RX；具体版本、频段及实际互通尚未验证，本页只覆盖目录中的发射端。

| 项目 | 规格书第 4 页摘录 |
| --- | --- |
| 供电 | 9–30 V，典型 12 V |
| 工作频率 | 500.02–516.02 MHz；实际订货频点及地区允许范围需确认 |
| 发射功率 | @ 12 V 典型 37 dBm；电源、天线、散热与实际功率待核 |
| 发射电流 | 典型栏 <1.5 A，表中未在该行列测试电压；峰值需实测 |
| 音频延时 | 典型 49 ms；适用条件和接收端版本需确认 |
| 串口 | 规格书列 9600 bps；接口和软件版本需确认 |

第 4 页图片标有 9–30 V 电源接口、Micro USB、3.5 mm 音频接口、发射指示灯、16 信道开关和天线接口。外部电源极性、音频输入方式和接插件型号需按实物核对；不要把 SA316 裸模块或 SA326 板卡的供电范围直接套用到本设备。

## 待工程核对

- 核对实际频点、射频功率、供电峰值、散热、天线和地区认证。
- 核对 SA326-RX 与本型号的频段、固件及配对方式；麦克风、音频接口、USB 软件和传输质量均未实测。

## 相关内容

- [SA326 接收板资料预览（互通待核）](/wiki/zh/product-documentation/wireless-audio/hifi-audio/sa326-series/)
- [无线音频故障入口](/wiki/zh/troubleshooting/by-product/wireless-audio/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
