---
title: "引脚与硬件连接"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，型号、硬件和接线尚未完成工程审核或实物验证。使用前请核对实际版本及原始资料。
:::

**当前整理的型号：** LoRa1262-868、LoRa1262-915

- 适用范围：只整理 LoRa1262-868 和 LoRa1262-915；LoRa1262F30 使用另一份规格书，其硬件差异尚未核对。
- 来源：[LoRa126X V2.3 规格书](https://www.nicerf.com/pdf/lora126x-160mw-low-power-consumption-wireless-transceiver-module-v2.3.pdf)第 4、7、8 页；[LoRa1262-868 产品页](https://www.nicerf.com/lora-module/868mhz-sx1262-lora-module-lora1262.html)、[LoRa1262-915 产品页](https://www.nicerf.com/lora-module/915mhz-lora-module-lora1262.html)。

## 引脚

下表摘自规格书第 7 页。接线前请对照该页正反面图确认模块方向，不要把芯片裸片的引脚编号当成模块编号。

| 模块引脚 | 名称 | 规格书说明 |
| --- | --- | --- |
| 1、8、10 | GND | 电源地。 |
| 2 | MISO | SPI 数据输出。 |
| 3 | MOSI | SPI 数据输入。 |
| 4 | SCK | SPI 时钟。 |
| 5 | NSS | SPI 使能。 |
| 6 | NRESET | 复位输入。 |
| 7、12、14 | NC | 未连接。 |
| 9 | ANT | 连接 50 Ω 同轴天线。 |
| 11 | DIO3 | 可作中断指示；TCXO 版本用于 TCXO 控制，不应假定可供外部自由使用。 |
| 13 | VCC | 电源正极。 |
| 15 | DIO1 | 可配置为中断指示。 |
| 16 | BUSY | 状态指示；使用时序需查对应芯片和模块资料。 |

规格书第 8 页对比了 LoRa1278/1276-C1 与 LoRa1262/1268 的同封装引脚：例如第 16 脚分别列为 DIO2 和 BUSY。封装尺寸相同不代表可以直接替换。

## 电源和射频连接

规格书第 4 页列出工作电压 **1.8–3.7 V**，典型值 **3.3 V**；该页电气特性测试条件为 VCC 3.3 V、ANT 接 50 Ω 负载。868 MHz 和 915 MHz 版本的发射电流在表中典型值一栏列为小于 130 mA；电源设计仍需考虑实际发射瞬态，不能把此值当作所有工况的最大电流。

第 4 页参考电路使用 3.3 V，并在模块电源与地之间放置 10 μF 和 100 nF 电容。它是规格书示例，不是对所有 PCB、电源或瞬态条件的验证；具体器件和布局需结合实际设计审核。

将 ANT 接到适合订购频段的 50 Ω 射频系统，确认天线、连接器及功率适用范围。发射测试前还需确认当地频率与功率要求。

## 与控制器连接时核对

1. 断电对照引脚图，将模块 GND 与控制器地连接，按实际模块版本接入符合要求的电源。
2. 模块 MISO 为输出、MOSI 为输入；分别连接控制器对应的 SPI 接收和发送信号，SCK、NSS、NRESET、DIO1、BUSY 的接法和时序依据所用驱动及芯片资料核对。
3. 确认控制器输入、输出电平与模块的实际电气限制兼容；本页未给出完整数字引脚电气极限。确认 TCXO 配置后再决定 DIO3 的用途。
4. 上电前检查供电极性、焊接、天线及控制器接线。SPI 初始化、收发代码和具体控制器接线尚未经过实测，不能据此认定通信已验证。

相关排查可参考[无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)；控制器侧一般方法见 [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)。

[返回产品资料](/wiki/zh/product-documentation/lora/spi/lora1262-series/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
