---
title: "SV65x 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SV650、SV651、SV652、SV653、SV654

- 来源：[SV650 产品页](https://www.nicerf.com/uart-transceiver-module/rf-transceiver-module-sv650.html)及[规格书 V5.1](https://www.nicerf.com/pdf/sv650-500mw-industrial-wireless-data-transceiver-module-v5.1.pdf)；[SV651 产品页](https://www.nicerf.com/uart-transceiver-module/uart-rf-module-sv651.html)及[规格书 V6.1](https://www.nicerf.com/pdf/sv651-500mw-industrial-wireless-data-transceiver-module-v6.1.pdf)；[SV652 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv652.html)及[规格书 V5.1](https://www.nicerf.com/pdf/sv652-500mw-industrial-wireless-data-transceiver-module-v5.1.pdf)；[SV653 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv653.html)及[规格书 V6.1](https://www.nicerf.com/pdf/sv653-700mw-industrial-wireless-data-transceiver-module-v6.1.pdf)；[SV654 产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-sv654.html)及[规格书 V5.1](https://www.nicerf.com/pdf/sv654-500mw-industrial-wireless-data-transceiver-module-v5.1.pdf)。

## 型号、接口与供电

本页分别整理五条官网目录记录。每款的接口、供电、频段和固件版本需按订货资料核对，不能把一种接口的接线方法套用于另一种接口。下表为各规格书第 3–4 页的资料摘录，不代表实测结果。

| 型号 | 规格书所列接口 | 工作电压 | 功率及发射电流资料 |
| --- | --- | --- | --- |
| SV650 | TTL 或 RS485，按版本选择 | 3.3–6.5 V | 第 4 页上限 +27 dBm；典型 350 mA @ +27 dBm。第 12 页功率表另列至 +28 dBm，待核。 |
| SV651 | TTL、RS232 或 RS485，按版本选择 | 4.0–6.5 V | 官网标题和第 3 页概述写 500 mW；第 3 页功能及第 4 页上限写 +30 dBm（1 W），典型 730 mA @ +30 dBm，功率待核。 |
| SV652 | TTL、RS232 或 RS485，按版本选择 | 3.3–6.5 V | 第 4 页上限 +27 dBm；典型 350 mA @ +27 dBm。第 12 页功率表另列至 +28 dBm，待核。 |
| SV653 | USB；第 12 页图示 Micro USB | 4.5–5.5 V | 第 4 页上限 +28 dBm；典型 750 mA @ +28 dBm。 |
| SV654 | RS232；第 12 页图示外接电源和 RS232 线 | 3.3–6.5 V | 第 4 页上限 +27 dBm；典型 350 mA **@ +20 dBm**，不能当作 +27 dBm 电流。 |

五份规格书第 3–4 页列出 GFSK 和 433 / 470 / 868 / 915 MHz 频段选项；第 4 页按不同订货频段列出相应频率范围。不能推定单台设备覆盖全部频段或允许在任意地区使用全部频点。各文件第 4 页列出的空中速率范围为 1.2–115.2 kbps，实际配置和无线互通需按频段、固件及设置核验。

SV650 规格书第 3 页列出 SV650-TTL、SV650-485；SV651 列出 SV651-TTL、SV651-232、SV651-485；SV652 列出 SV652-TTL、SV652-232、SV652-485。这些是规格书中的接口版本名称，实际订货组合待核对。

## 接口资料与使用准备

- SV650 第 4 页写 CS / SET 为 3.3 V 接口，TTL 版本的 TXD / RXD 也为 3.3 V；第 13 页列出该型号引脚，实际引脚和电平仍需按接口版本核对。
- SV651 第 4 页的 TXD / RXD 电平注释写的是 **SV611-TTL**；不能据此直接确认 SV651-TTL 的电平。SV651 和 SV652 第 13 页分别列出接口引脚及 CS / NC 的版本说明，接线前需核对实物及原图。
- SV653 和 SV654 的第 12 页分别画出 USB 或 RS232 外部接口；第 4 页却都有通用的 CS 引脚休眠叙述。外部是否可控制 CS、连接方式及休眠功能均需确认，不能直接套用通用示意图。
- 接入前核对供电能力、接口类型与电平、天线、频段及双方无线参数；SV653 规格书所列发射电流为典型值，USB 主机或供电设备是否能满足实际峰值需另行验证。

## 待工程核对

- SV651 的 500 mW 与 +30 dBm（1 W）资料冲突；确认实际硬件版本、发射功率、测试条件及订货参数。
- SV650 和 SV652 第 4 页上限为 +27 dBm，第 12 页设置功率表出现 +28 dBm；确认表格和适用版本。
- SV651 第 4、13 页将休眠描述为定制版本；SV652 第 4 页列出 TTL 休眠电流，第 13 页却写默认版本 CS / NC 悬空、定制休眠版本不含自复位功能。确认各版本能否休眠及其控制方式。
- 五款的固件参数、接口引脚、电源峰值、认证、配件和彼此互通均未实测；SV-MESH 是另列的组网版本，不能据此假设与本页设备互通。

## 相关内容

- [SV-MESH 组网资料预览（不同版本，互通待核）](/wiki/zh/product-documentation/wireless-uart/fsk-uart/sv-mesh-series/)
- [SV611 / SV651 开发板资料（适用关系待核）](/wiki/zh/antennas-accessories/demo-kits/wireless-uart/#demo-demo-board-for-uart-rf-module)
- [串口调试](/wiki/zh/technical-guides/development/uart-debugging/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
