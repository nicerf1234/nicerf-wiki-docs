---
title: "SA316 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA316、SA316F30

- 来源：[SA316 产品页](https://www.nicerf.com/wireless-audio/wireless-audio-module-sa316.html)、[SA316F30 产品页](https://www.nicerf.com/wireless-audio/sa316f30.html)及两页关联的[SA316 系列规格书 V1.9](https://www.nicerf.com/pdf/sa316s-high-fidelity-wireless-audio-module-v1.9.pdf)。

## 型号与供电

官网目录列 SA316 和 SA316F30。规格书第 3 页分别提到 SA316S-TX、SA316F30 发射模块和 SA316-RX 接收模块；目录字段与各收发版本及销售组合的对应关系需确认，不能假定每条目录记录同时包含收发两端。

| 规格书所列版本 | 供电及射频资料 | 接口资料 |
| --- | --- | --- |
| SA316S-TX | 第 4 页 2.8–3.6 V，典型 3.3 V；第 5 页 @ 3.3 V 发射功率典型 10 dBm | 第 10 页列 11 VCC、1 ANT、8 MIC_N、9 MIC_P、13 TXD、14 RXD、16 CS |
| SA316F30-TX | 第 4 页 3.3–5.0 V，典型 4.0 V；第 5 页 @ 5 V 发射功率典型 30 dBm | 第 11 页列 11 VCC、7 ANT、16 MIC_N、17 MIC_P、1 TXD、2 RXD、4 CS |
| SA316-RX | 第 4 页 2.8–3.6 V，典型 3.3 V；第 5 页接收灵敏度典型 −96 dBm | 第 11–12 页列接收端引脚，音频输出及外接电路需按原图核对 |

三款供电和引脚不同，不能直接互换。第 5 页列 SA316F30-TX 在 5 V 发射时典型栏 <700 mA；第 4 页提示频繁发射时的散热和中断安排，具体固件行为、峰值及散热条件尚未实测。

第 3 页功能栏写 UHF 450–980 MHz，第 4 页参数表按 UHF 500–540、800–890、890–980 MHz 及 VHF 160–270 MHz 列范围；实际订货频段及各版本适用范围需确认，不能推定覆盖全部区间。第 3 页灵敏度写 `96 dBm`，第 5 页接收参数写 `−96 dBm`，需核对测试条件和正确符号。

## 待工程核对

- 确认 SA316、SA316F30 与规格书中 SA316S-TX、SA316F30-TX、SA316-RX 的具体对应关系和收发配套；无线互通未实测。
- 确认供电、频段、音频输入、引脚和 CS 逻辑；SA316S-TX 第 10 页、SA316F30 第 11 页分别写 CS 低电平工作、高电平休眠，不能套用到应用板。
- 确认 F30 连续发射时的散热及中断逻辑、PCM / I2S 配置、软件与认证；本次未进行硬件或音频测试。

## 相关内容

- [SA326 / SA326F30 应用板资料预览（适用关系待核）](/wiki/zh/product-documentation/wireless-audio/hifi-audio/sa326-series/)
- [无线音频故障入口](/wiki/zh/troubleshooting/by-product/wireless-audio/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
