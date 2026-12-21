---
title: "SA326 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA326、SA326F30

- 来源：[SA326 产品页](https://www.nicerf.com/wireless-audio/wireless-audio-module-sa326-low-latency.html)、[SA326F30 产品页](https://www.nicerf.com/wireless-audio/12763.html)及两页关联的[SA326 系列规格书 V1.7](https://www.nicerf.com/pdf/sa326-high-fidelity-wireless-audio-module-v1.7.pdf)。

## 型号与供电

规格书第 3 页将 SA326-TX、SA326F30-TX、SA326-RX 描述为 SA316 系列模块的应用板；官网目录列 SA326 和 SA326F30。目录字段对应的收发版本、销售组合和实际配套仍需确认。第 3 页功能栏还使用 SA326S-TX 名称，需核实与 SA326-TX 的关系。

第 5 页整体电气表列 3.3–5 V、典型 4.2 V；第 9 页 SA326-TX 的 VCC 引脚却写 3.3–6 V，第 10 页 SA326F30-TX 的 VCC 写 3.3–5 V。不同页面的上限和对应板卡版本需工程确认，不能把应用板供电直接套用于裸模块。

| 项目 | 规格书资料 |
| --- | --- |
| 频段 | 第 5 页列 UHF 500–980 MHz 和 VHF 160–270 MHz；订货版本及实际覆盖范围需确认 |
| 音频时延 | 第 5 页典型 49 ms，测试条件与版本需核对 |
| 发射电流 | 第 5 页 SA326-TX 发射时典型栏 <120 mA；SA326F30-TX 在 5 V、30 dBm 发射时典型栏 <700 mA |
| 发射功率 | 第 5 页 @ 4.2 V 典型 10 dBm、@ 5 V 典型 30 dBm；表中未在该行明确标注型号，适用版本待核 |
| 接收音频 | 第 5 页列差分输出典型 400 mVrms、600 Ω，以及耳机和扬声器驱动阻抗资料；具体接口按接收板原图核对 |

## 接口资料

第 9 页 SA326-TX 列 8 VCC、6 CS；第 10 页 SA326F30-TX 列 11 VCC、13 CS。两页均描述应用板 CS 拉低休眠，而 SA316S-TX / SA316F30 裸模块规格书分别将 CS 低电平描述为工作；功能经板卡电路转换的实际逻辑仍需核对。

第 4 页 SA326F30-TX 框图说明，外部 USB 供电时 8421 编码器的频率调节无效、插入 3.5 mm 插头时板载麦克风关闭；该说明的适用硬件及操作需实测。第 8 页 SA326-RX 图片说明扬声器与耳机分别使用不同接口，且不能同时连接，实际负载和接法需核对。

## 待工程核对

- 确认 SA326 / SA326F30 与 TX、RX 及 SA326S-TX 名称的对应关系，核对型号、频段、供电上限和功率表适用条件。
- 确认应用板与裸模块的 CS 电平、音频接口、USB 供电及软件配置；收发配对、互通、音质与散热尚未实测。

## 相关内容

- [SA316 / SA316F30 模块资料预览（适用关系待核）](/wiki/zh/product-documentation/wireless-audio/hifi-audio/sa316-series/)
- [无线音频故障入口](/wiki/zh/troubleshooting/by-product/wireless-audio/)
- [电脑或上位机连接异常](/wiki/zh/troubleshooting/by-symptom/pc-connection/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
