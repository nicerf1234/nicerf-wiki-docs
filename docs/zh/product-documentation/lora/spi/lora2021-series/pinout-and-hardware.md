---
title: "引脚与硬件连接"
description: "按型号查阅 LoRa2021 和 LoRa2021F33-2G4 的引脚、供电、SPI 与天线连接。"
---

画原理图前，先看模块丝印，再用下方引脚图核对焊盘方向。两款模块的 MISO 分别在 3 脚和 16 脚。

## LoRa2021

:::specs
- 工作电压：1.8–3.6 V，典型 3.3 V
- 主控接口：SPI
- 射频端口：Sub-GHz 与 2.4 GHz / S 频段各一路
:::

![LoRa2021 引脚图，来源为 V1.3 规格书第 6 页](/wiki/media/lora2021-pinout-v13.webp "w=85")

| 脚号 | 信号 | 用途 |
| --- | --- | --- |
| 1 | VCC | 模块供电 |
| 2、8、11、12、18 | GND | 电源地 |
| 3、4 | MISO、MOSI | SPI 数据输出、输入 |
| 5、6 | SCK、NSS | SPI 时钟、片选 |
| 7 | BUSY | 模块状态输出 |
| 9 | ANT | Sub-GHz 端口，匹配 50 Ω 天线 |
| 10 | 2.4/S_ANTA | 2.4 GHz / S 频段端口，匹配 50 Ω 天线 |
| 13 | VTCXO | 外部 TCXO 供电输出 |
| 14 | RST | 复位输入 |
| 15、16、17 | DIO9、DIO8、DIO7 | 多功能数字接口 |

原理图参照 [LoRa2021 V1.3 第 5–6 页](https://www.nicerf.com/pdf/lora2021-ce-fcc-certified-dual-band-lora-wireless-communication-module-v1.3.pdf#page=5)。规格书第 4 页的 433 MHz 发射电流表与第 7 页的不同功率档位使用不同口径。选电源时，按目标频率和功率档位核对，并测量本机发射时的电压与电流。

## LoRa2021F33-2G4

:::specs
- 工作电压：3.0–5.5 V，典型 5 V
- SPI、BUSY、RESET 与 IRQ 电平范围：0–3.3 V
- CE 电平范围：0–5.5 V
:::

:::caution[电源与信号电平]
模块以 5 V 供电时，SPI 和控制信号仍按引脚表的 0–3.3 V 范围连接。发射前，给所用射频端口接匹配的 50 Ω 天线或能承受对应功率的负载。
:::

![LoRa2021F33-2G4 引脚图，来源为 V1.3 规格书第 6 页](/wiki/media/lora2021f33-2g4-pinout-v13.webp "w=85")

| 脚号 | 信号 | 用途 |
| --- | --- | --- |
| 1 | VCC | 模块供电 |
| 2、3、4、6、7、8、11 | GND | 电源地 |
| 5 | CE | 内部 LDO 使能，拉低使模块断电休眠 |
| 9 | ANT | Sub-GHz 端口，匹配 50 Ω 天线 |
| 10 | ANT-2G4 | 2.4 GHz 端口，匹配 50 Ω 天线 |
| 12、13 | SCK、NSS | SPI 时钟、片选 |
| 14 | BUSY | 模块状态输出 |
| 15、16 | MOSI、MISO | SPI 数据输入、输出 |
| 17 | RESET | 复位输入 |
| 18 | IRQ | 数字状态输出 |

CE 内部有上拉，拉高或悬空时模块工作。拉低 CE 使模块断电休眠时，把主控上与模块相连的引脚设为低电平，包括 NSS 和 RESET，以减少漏电。

规格书列出的发射电流条件包括 5 V、433 MHz、2 W 时小于 1.2 A，5 V、868 / 915 MHz、1 W 时小于 800 mA，以及 5 V、2.4 GHz、1 W、TxPower=5 时小于 900 mA。电源选型需结合实际发射时的压降和峰值电流。原理图、电气特性和引脚见 [LoRa2021F33-2G4 V1.3 第 4–6 页](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf#page=4)。
