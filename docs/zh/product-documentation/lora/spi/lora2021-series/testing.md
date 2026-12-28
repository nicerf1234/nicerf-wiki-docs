---
title: "测试与排查"
description: "记录双向收发、发射功率、接收灵敏度和电流测试条件，排查 LoRa2021 系列常见问题。"
---

先按[快速上手](/wiki/zh/product-documentation/lora/spi/lora2021-series/quick-start/)让两块同型号演示板稳定收发，再进入仪器测试。测试记录写明模块型号、版本、频率、调制、功率档、供电电压和天线或负载。

| 测试 | 操作 | 记录 |
| --- | --- | --- |
| 双向收发 | 一台 Master、一台 Slave，保持两端参数一致 | 每个方向的发送数、接收数及测试时长 |
| 发射功率 | 进入 TxTest，经适配功率的 50 Ω 衰减器接射频仪表，计入链路损耗 | 端口、频点、供电、档位、衰减量及实测功率 |
| 接收灵敏度 | 进入 RxTest，用信号源对当前频段端口输入测试信号，按约定的误包率判据评估 | 调制、带宽、扩频因子、信号电平、误包率和 2.4 GHz Bypass 状态 |
| 电流 | 在模块供电端分别测发射、接收和休眠电流 | 模式、频点、功率档、供电和发射期间的峰值 |

:::caution[F33-2G4 的发射测试]
测试前核对衰减器、负载和仪表输入的功率规格。V1.3 第 7 页提醒，1.9–2.5 GHz 的高功率档位可能出现电流升高、输出降低的情况。避免长时间维持最高功率发射。
:::

:::details[2.4 GHz 接收结果相差较大]
F33-2G4 的电气特性表分别给出 Bypass ON 和 Bypass OFF 的灵敏度，比较测量值时须先确认配置、带宽和扩频因子，再检查衰减校准及 2.4 GHz 射频接口。
:::

:::details[发射时计数停止或设备重启]
在模块 VCC 焊盘附近测量发射瞬间的电压。电压跌落时，先查电源限流、接线压降及供电去耦，再核对当前功率档及射频负载。
:::

演示板模式说明见 [LoRa2021 V1.3 第 8–10 页](https://www.nicerf.com/pdf/lora2021-ce-fcc-certified-dual-band-lora-wireless-communication-module-v1.3.pdf#page=8)和 [LoRa2021F33-2G4 V1.3 第 9–11 页](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf#page=9)。核对 F33-2G4 的电流、功率和 Bypass 条件时，查阅[第 5、7–8 页](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf#page=5)。
