---
title: "UWB650 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** UWB650、UWB650Pro、UWB653Pro

- 来源：UWB650 的[官网产品页](https://www.nicerf.com/uwb/uwb650-module.html)及[规格书 V2.2](https://www.nicerf.com/pdf/uwb650-serial-ranging-communication-and-positioning-module-v2.2.pdf)；UWB650Pro 的[官网产品页](https://www.nicerf.com/uwb/uwb650pro-uwb-module.html)及[规格书 V1.2](https://www.nicerf.com/pdf/uwb650pro-serial-ranging-communication-and-positioning-module-v1.2.pdf)；UWB653Pro 的[官网产品页](https://www.nicerf.com/uwb/uwb653pro-usb-interface-ranging-positioning-module.html)及[规格书 V1.0](https://www.nicerf.com/pdf/uwb653pro-usb-interface-ranging-positioning-module-v1.0.pdf)。三个官网页面均关联[UWB650 上位机手册](https://www.nicerf.com/pdf/uwb650-pc-software-user-manual.pdf)。

## 范围与功能

本页分别摘录 UWB650、UWB650Pro 和 UWB653Pro 资料。三份规格书第 3 页描述数据通信、双向测距及定位功能；实际固件、组网、测距精度、软件和设备之间的兼容性尚未实测，不将宣传距离或精度作为使用保证。

三份规格书第 3–4 页列出 CH5 中心频率 6489.6 MHz、空中速率 850 kbps 和 6.8 Mbps，以及 5 V 条件下最高 27 dBm 发射功率。具体设置、功率条件及当地使用要求需核对；不据此推断适用其他信道或地区。

## 供电与接口差异

下表均摘自对应规格书第 4–5 页，不能互换型号接线；上电前仍须由工程师确认实际版本及供电能力。

| 型号 | 供电说明 | 接口与引脚 | 休眠电流摘录 |
| --- | --- | --- | --- |
| UWB650 | 3.0–5.5 V，典型 4.2 V | 第 5 页：15 脚 RXD、16 脚 TXD、13 脚 CS；信号表标 0–3.3 V | 第 4 页标小于 2.3 mA。 |
| UWB650Pro | 3.0–5.5 V，典型 4.2 V | 第 5 页：8 脚 TXD、9 脚 RXD、3 脚 CS；信号表标 0–3.3 V | 第 4 页标小于 210 μA。 |
| UWB653Pro | 第 4 页典型 5.0 V、最大 5.5 V，最小值未填写 | 第 3–5 页描述 USB 接口及模式切换按钮；实际接口和供电条件待核 | 第 4 页标小于 100 μA。 |

UWB650 与 UWB650Pro 的规格书第 5 页都描述 CS 低电平进入休眠，但引脚号不同。各表格的供电电压不能直接当作串口信号电平；外接主机的共地、交叉连接与电平兼容性需要按实物确认。

## 配置和使用资料

- 三份规格书描述不同工作模式与地址设置；UWB650 和 UWB650Pro 的第 6 页以各自型号为例说明 PAN ID 与地址，具体固件和通信设置须按相应手册复核。
- UWB653Pro 第 4–5 页描述上电后的标准工作模式和使用 Mode Change 按钮切换纯数据模式；手册所列指示灯行为尚未在实物验证，不能直接套用至其他型号。
- 上位机手册第 1–4 页描述串口选择、设置、测距和定位界面，但未在本次检查中运行软件。下载文件、操作系统、驱动、固件适用性及安全性均待核对。

## 待工程核对

- UWB653Pro 规格书第 3 页的兼容性文字同时列出 UWB653Pro 自身与 UWB650；同页框图内部标 UWB650Pro。需确认文字指向的型号、不同固件间的互通条件和实际测试结果。
- UWB650Pro 第 5 页引脚表使用 TX_BUSY / RX_BUSY，第 6 页功能文字却使用 TXOK / RXOK；需确认指示信号名称和适用模式。
- UWB650 第 4 页将连续发射电流 300 mA 放在典型值列，页下注释又称该参数是该模式的最大测量值；需确认测试条件及供电余量。三款的休眠条件、电流、频段许可和射频连接均需实测。
- 按具体型号确认上位机和驱动版本、地址与模式、连接、天线、参数配置及测距/定位操作；目前没有经过实物验证的快速上手或兼容配件结论。

## 相关内容

- [UWB3000 系列资料预览](/wiki/zh/product-documentation/uwb/uwb3000-series/)
- [电脑或上位机连接异常](/wiki/zh/troubleshooting/by-symptom/pc-connection/)
- [通信距离测试](/wiki/zh/technical-guides/testing/wireless-range-test/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
