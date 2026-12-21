---
title: "SA828 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA828、SA828Pro

- 来源：[SA828 产品页](https://www.nicerf.com/walkie-talkie-module/walkie-talkie-module-sa828.html)及[规格书 V2.7](https://www.nicerf.com/pdf/sa828-1.5w-full-featured-miniature-walkie-talkie-module-v2.7.pdf)；[SA828Pro 产品页](https://www.nicerf.com/walkie-talkie-module/sa828pro-walkie-talkie-module.html)及[规格书 V1.0](https://www.nicerf.com/pdf/sa828pro-wireless-data-and-voice-walkie-talkie-module-v1.0.pdf)。

## 型号与参数

本页分别整理 SA828 与 SA828Pro。两份规格书第 3 页均列出 UHF 400–480 MHz、VHF 134–174 MHz 频段选项；实际订货版本、使用频率及许可要求需核对。SA828Pro 规格书还描述语音与数据模式，模式切换、协议和兼容性未实测。

| 项目 | SA828 | SA828Pro |
| --- | --- | --- |
| 供电 | 第 4 页 3.3–5.5 V；第 10 页 VCC 引脚描述 3.3–5 V，待核 | 第 4 页 3.3–5.5 V；第 10 页 VCC 引脚描述 3.3–5 V，待核 |
| 高功率 | 第 4 页 @ 4 V 典型 31.5 dBm | 第 4 页 @ 4 V 典型 32 dBm |
| 高功率发射电流 | 第 4 页典型 800 mA、最大 900 mA；行内未写供电条件 | 第 4 页 @ 4 V、32 dBm 典型 900 mA、最大 1000 mA |
| 休眠电流 | 第 4 页典型栏列 ≤3 μA | 第 4 页典型栏列 ≤45 μA |
| 音频输出 | 第 4 页列 2 W、8 Ω | 第 4 页列 2 W、8 Ω |

SA828Pro 第 4 页功率与电压参考表包含 3.0 V 测试行，但同页电源范围下限为 3.3 V；该测试行不应直接当作允许工作范围。电源能力、峰值、音频负载和散热仍需按实物验证。

## 引脚资料

两份规格书第 10 页均列 12 ANT、14 / 15 SPK、18 RXD、19 TXD、20 PTT、22 VCC 和 23 CS；引脚及电平仍需按具体版本核对。两款麦克风引脚不同：SA828 写 1 MIC+、2 MIC−；SA828Pro 写 1 MIC_in、2 GND，并在 1 脚描述中列音频信号不超过 200 mVpp。不能仅凭外形或编号将麦克风电路互换。

## 待工程核对

- 两款第 4 页供电上限 5.5 V 与第 10 页 VCC 描述上限 5 V 不同；SA828Pro 的 3.0 V 测试行及供电范围需确认。
- SA828Pro 第 4 页接收灵敏度测试条件将语音信噪比单位写为 `13dBm`，测试条件需核对。
- 确认两款的频段、PTT、音频负载、数据模式、软件及互通条件；本次未完成实物接线、发射或语音测试。

## 相关内容

- [SA868S 资料预览（互通待核）](/wiki/zh/product-documentation/walkie-talkie/analog/sa868s/)
- [对讲机故障入口](/wiki/zh/troubleshooting/by-product/walkie-talkie/)
- [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
