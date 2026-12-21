---
title: RSSI、SNR 与 dBm
description: 理解信号强度和信噪比的单位、测量条件与使用限制。
---

:::caution[预览内容]
本页介绍通用概念，尚待工程审核。RSSI 和 SNR 的计算方式、取值范围与校准以具体芯片或产品文档为准。
:::

## dBm 和 dB

**dBm** 以 1 mW 为参考表示功率：0 dBm 是 1 mW，10 dBm 是 10 mW，−10 dBm 是 0.1 mW。负的 dBm 表示功率小于 1 mW，并不表示功率为负。其对数定义可参考 [Analog Devices 的 dBm 说明](https://www.analog.com/en/resources/glossary/dbm.html)。

**dB** 用于表示比值或差值。对功率而言，约 3 dB 的增加相当于约两倍功率，10 dB 的增加相当于十倍功率。不要把 dB 的变化量与 dBm 的绝对功率值混作同一指标。

## RSSI：接收端报告的信号强度

RSSI 是接收信号强度指示。设备可能以 dBm、寄存器值或其他形式报告；测量时段、带宽、校准、是否包含干扰以及换算方式因设备而异。先确认它是某个接收包的值，还是对信道的测量，再比较数据。

若同一设备在相同口径下报告 dBm，−70 dBm 比 −90 dBm 的接收功率更高。但强度较高不保证通信成功：干扰、接收机过载、参数不匹配或协议错误也可能导致失败。不同设备或不同带宽的读数不能不加说明地直接比较。

## SNR：信号与噪声的关系

SNR 是信号功率与噪声功率的比值，通常以 dB 表示；正值表示按该测量定义信号功率高于噪声功率，负值表示低于噪声功率。设备给出的 SNR 是如何估计、使用何种带宽及何时采样，仍需查对应资料。

负 SNR 不必然意味着无线包无法解调。例如，某些 LoRa 接收条件可以在负 SNR 下工作，但允许范围依赖芯片和配置，不能把单一阈值套用到所有产品。[Semtech 的说明](https://www.semtech.com/design-support/faq/faq-lora)讨论了 LoRa 接收中的 RSSI 和 SNR。

## 记录和判断

1. 记录测量位置、设备与固件、天线、频点、调制、带宽和其他无线参数。
2. 保留每次测量的 RSSI、SNR、发送及有效接收数量；说明数据是来自成功接收的包还是信道测量，注意没有成功包时可能没有对应的包指标。
3. 在相同条件下改变一个变量，结合[丢包率测试](/wiki/zh/technical-guides/testing/packet-loss-test/)和[通信距离测试](/wiki/zh/technical-guides/testing/wireless-range-test/)复测。不要仅凭单次 RSSI 或 SNR 判断天线、距离或设备是否合格。
