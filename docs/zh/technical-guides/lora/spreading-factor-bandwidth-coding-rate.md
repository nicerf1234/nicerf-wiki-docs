---
title: LoRa 扩频因子、带宽与编码率
---

:::caution[预览内容]
不同芯片、模块和协议支持的参数范围可能不同；以下为通用概念，尚待工程审核。
:::

- **扩频因子（SF）**影响符号时间和链路性能。在其他条件相同的情况下，提高 SF 通常会增加空中传输时间，并改善接收灵敏度；实际结果受设备和环境影响。
- **带宽（BW）**是信号占用的频率范围。带宽变化会影响速率、传输时间及接收性能，不能只看其中一项。
- **编码率（CR）**涉及前向纠错冗余；更多冗余可能提高部分干扰条件下的稳健性，同时增加空中传输时间。

点对点通信时，先确认收发双方使用兼容的无线配置和协议，再根据距离、数据量、功耗和现场干扰进行测试。LoRaWAN 的可用数据率与区域参数和设备配置有关，不应套用任意点对点设置。

记录参数与测试条件，使用[通信距离测试](/wiki/zh/technical-guides/testing/wireless-range-test/)复测；出现异常时查看[丢包排查](/wiki/zh/troubleshooting/by-symptom/packet-loss/)。

参考：[Semtech LoRa 技术问答](https://www.semtech.com/design-support/faq/faq-lora/p0) · [LoRa Alliance 开发者资料](https://lora-alliance.org/lorawan-for-developers/)。
