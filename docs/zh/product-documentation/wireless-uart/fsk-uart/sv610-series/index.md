---
title: "SV610 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV610、SV610PRO

- 来源：[SV610 产品页](https://www.nicerf.com/gfsk-modulation/rf-transmitter-and-receiver-sv610.html)及[规格书 V5.1](https://www.nicerf.com/pdf/sv610-100mw-industrial-wireless-data-transceiver-module-v5.1.pdf)；[SV610PRO 产品页](https://www.nicerf.com/uart-transceiver-module/wireless-transmission-module-sv610pro.html)及[规格书](https://www.nicerf.com/pdf/sv610pro-low-power-high-speed-mesh-wireless-data-transceiver-v1.0.pdf)。SV610PRO 文件名及修订记录为 V1.0，正文页脚为 Rev 5.0，文件版本待核。

## 型号与参数

本页区分 SV610 和 SV610PRO（规格书正文写 SV610Pro）。两款电源范围、引脚和空中速率不同；相似名称不表示引脚或固件可以直接替换，也不表示相互兼容。

| 项目 | SV610 | SV610PRO |
| --- | --- | --- |
| 接口 | 第 3–4 页列 TTL，TXD / RXD、CS / SET 为 3.3 V 电平 | 第 3–4 页列 TTL，TXD / RXD、CS / SET 为 3.3 V 电平 |
| 电源 | 第 4 页：3.3–7.0 V | 第 4 页：3.3–6.0 V |
| 发射功率 | 第 4 页上限 +20 dBm | 第 5 页上限 +20 dBm |
| 发射电流 | 第 4 页：典型 95 mA @ +20 dBm | 第 5 页：典型栏列 <95 mA，未在该行写功率条件 |
| 空中速率 | 第 4 页：GFSK，1.2–115.2 kbps | 第 5 页：FSK，1.2–1000 kbps |
| 灵敏度 | 第 4 页：典型 −121 dBm @ 1.2 kbps | 第 5 页：典型 −123 dBm @ 1.2 kbps |

两份规格书各自列有 433 / 470 / 868 / 915 MHz 的频段选项；实际范围和可使用频点应按订货版本与当地规定核对，不能假定单台模块覆盖全部频段。SV610PRO 第 17 页列出 SV610Pro-433、SV610Pro-470、SV610Pro-868、SV610Pro-915 订货名称；实际在售型号与组合需确认。

## 引脚资料

| 信号 | SV610：规格书第 14 页 | SV610PRO：规格书第 15 页 |
| --- | --- | --- |
| 电源 / 地 | 1 VCC、2 GND | 11 VCC；1、10、12、13、15 GND |
| 串口 | 3 TXD、4 RXD | 8 RXD、9 TXD |
| 控制 | 5 SET、6 CS | 7 SET、6 CS；CS 说明含 Reserved，实际休眠功能待核 |
| 天线 | 7 天线地、8 ANT | 14 ANT |

SV610 第 5、14 页将 CS 低电平描述为休眠；SV610PRO 第 15 页的 CS 同时写低电平休眠和 Reserved，不能据此假定所有 PRO 版本提供休眠。接线前核对实物版本、原图、外接电平和电源能力。

## 待工程核对

- SV610PRO 的 PDF 文件名含 `mesh`，但本次所查第 5–6 页描述点对点和点对多点透明传输；Mesh 路由能力及与 SV610、SV-MESH 的互通均未验证。
- SV610PRO 第 6 页给出默认串口 9600 bps、8 数据位、1 停止位、无校验；默认值、配置指令和实际固件版本尚未实测，不能套用到 SV610。
- 确认 SV610PRO 文件版本、CS 功能、频段、功率及电流测试条件；两款引脚、电源、天线和软件适用性均需实物核对。

## 相关内容

- [SV611 资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv611/)
- [SV-MESH 组网资料预览（互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv-mesh-series/)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
