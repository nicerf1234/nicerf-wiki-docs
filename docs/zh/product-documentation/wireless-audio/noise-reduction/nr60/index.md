---
title: "NR60"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** NR60

- 来源：[NR60 产品页](https://www.nicerf.com/wireless-audio/nr60.html)及[规格书 V2.2](https://www.nicerf.com/pdf/nr60-noise-reduction-audio-processing-module-v2.2.pdf)。

## 功能与参数

第 3 页描述近场降噪和回声消除，列出麦克风距离小于 10 cm 的使用条件。所列效果依赖输入和噪声条件，降噪与回声消除效果尚未实测，不能当作固定降噪量承诺。

| 项目 | 规格书摘录 |
| --- | --- |
| 供电 | 第 3 页 3.3–5.5 V |
| 工作电流 | 第 3 页典型 22 mA |
| 采样 | 第 3 页 16 kHz、16 bit |
| 延时 | 第 3 页描述 MIC 输入到 HPOUT 输出为 76 ms |

第 4 页表列 1 VCC、2 / 3 / 4 GND、5 HPOUT、6 ECHO、7 MIC−、8 MIC+；6 脚描述为悬空，图片上对应位置标 NC。第 3 页提到回声消除，但第 4 页没有说明该脚作为参考信号输入的用法；具体版本和功能需确认，不能据此自行接入参考音频。

第 4 页应用图画出与 SA618F22 的连接方向；供电、电平、硬件版本及实际效果仍需核对，不代表两者已完成兼容性测试。

## 待工程核对

- 确认 6 脚名称、是否参与回声消除和不同版本的实际接法；麦克风、输出电平与 SA618F22 配套尚未实测。
- 确认噪声指标的测量定义、工作距离、延时和音质；本页不把规格书示例当作现场效果保证。

## 相关内容

- [NR61 资料预览（接法不同）](/wiki/zh/product-documentation/wireless-audio/noise-reduction/nr61/)
- [SA618F22 资料预览（配套待核）](/wiki/zh/product-documentation/wireless-audio/full-duplex-voice/sa618-series/)
- [无线音频故障入口](/wiki/zh/troubleshooting/by-product/wireless-audio/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
