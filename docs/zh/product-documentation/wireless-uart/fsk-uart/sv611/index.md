---
title: "SV611"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV611

- 来源：[SV611 产品页](https://www.nicerf.com/uart-transceiver-module/rf-module-sv611.html)及[规格书 V5.1](https://www.nicerf.com/pdf/sv611-100mw-industrial-wireless-data-transceiver-module-v5.1.pdf)。

## 型号与参数

规格书第 3 页列出 SV611-TTL、SV611-232 和 SV611-485 接口版本，订货时需确认实际接口；本页不将 TTL、RS232、RS485 的电气电平视为相同。第 4 页注明 CS / SET 为 3.3 V 接口，SV611-TTL 的 TXD / RXD 也为 3.3 V。

| 项目 | 规格书摘录 |
| --- | --- |
| 供电 | 第 4 页：3.3–7.0 V，典型 5 V |
| 调制和速率 | 第 4 页：GFSK，空中速率 1.2–115.2 kbps |
| 频段 | 第 3–4 页列 433 / 470 / 868 / 915 MHz 选项及各自范围；实际订货版本需确认 |
| 发射功率及电流 | 第 4 页功率上限 +20 dBm；发射电流典型 95 mA @ +20 dBm |
| 接收灵敏度 | 第 4 页典型 −121 dBm @ 1.2 kbps |
| 休眠电流 | 第 4 页 <5 μA 的条件是定制低功耗版本，不是默认版本的已验证指标 |

## 接口与控制资料

规格书第 13 页列出 1 VCC、2 GND、3 TXD、4 RXD、5 SET、6 CS / NC；对应电平、接口版本和实物方向应按原图核对。第 4 页说默认版本不支持休眠；第 13 页写默认版的 6 脚悬空，定制休眠版不含自复位功能。第 5 页则有通用的 CS 低电平休眠说明，须确认具体硬件和固件后才能使用该功能。

接入前应核对接口版本、电源能力、天线、频段、信道和双方配置。规格书描述的设置步骤、上位机及配套板未在本次开发中实测；目录中 SV611 / SV651 开发板的实际适用性仍待确认。

## 待工程核对

- 确认默认版和定制版的识别方法、CS / NC 功能、自复位能力及休眠电流测试条件。
- 核对 TTL / RS232 / RS485 的具体接线、电平、固件和配件；与 SV610、SV65x 或其他模块的通信兼容性尚未验证。

## 相关内容

- [SV610 / SV610PRO 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv610-series/)
- [SV611 / SV651 开发板资料（适用关系待核）](/wiki/zh/antennas-accessories/demo-kits/wireless-uart/#demo-demo-board-for-uart-rf-module)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
