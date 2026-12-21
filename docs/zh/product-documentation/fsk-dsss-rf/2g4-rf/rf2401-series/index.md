---
title: "RF2401 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** RF2401F20、RF2401F27、RF2401PRO

- 来源：[RF2401F20 产品页](https://www.nicerf.com/fsk-front-end-module/nrf24l01-module-rf2401f20.html)及[规格书 V3.1](https://www.nicerf.com/pdf/2.4ghz-nrf24l01-ce-fcc-ic-telec-certificated-wireless-transceiver-module-rf2401f20-v3.1.pdf)；[RF2401F27 产品页](https://www.nicerf.com/fsk-front-end-module/2-4-ghz-transmitter-and-receiver-rf2401f27.html)及[规格书 V2.2](https://www.nicerf.com/pdf/400mw-2.4ghz-nrf24l01-wireless-transceiver-module-rf2401f27-v2.2.pdf)；[RF2401PRO 产品页](https://www.nicerf.com/fsk-front-end-module/2-4-ghz-transmitter-and-receiver-rf2401pro.html)及[规格书 V1.2](https://www.nicerf.com/pdf/2.4ghz-nrf24l01-fcc-certificated-2.4ghz-wireless-transceiver-module-rf2401pro-v1.2.pdf)。

## 适用范围与参数

本页分别摘录 RF2401F20、RF2401F27 和 RF2401PRO 三份资料。规格书第 3 页均描述 nRF24L01+、GFSK 和 250 kbps / 1 Mbps / 2 Mbps 选项；设备兼容、固件和实际通信条件尚未验证。

| 项目 | RF2401F20 | RF2401F27 | RF2401PRO |
| --- | --- | --- | --- |
| 供电 | 1.9–3.6 V，典型 3.3 V | 第 3 页写 3.3–5.0 V，第 4–5 页写 2.0–5.5 V；范围待核 | 1.9–3.6 V，典型 3.3 V |
| 规格书频率范围 | 2400–2525 MHz | 2400–2525 MHz | 2400–2480 MHz |
| 发射功率 | 第 4 页列最高 20 dBm，3.3 V 测试；第 5 页功率档位说明待核 | 第 4 页列典型 26 dBm，5 V 测试；速率及档位限制待核 | 第 4 页列最高 0 dBm，3.3 V 测试 |
| 发射电流 | 第 4 页 20 dBm 时典型 135 mA、最大 150 mA | 第 4 页 5 V、26 dBm、2400 MHz 时典型 400 mA、最大 450 mA | 第 4 页 0 dBm 时典型 12 mA |

各型号的实际电源、峰值电流、信道及射频功率应按订货版本和测试条件复核；规格书频率范围不代表所有频点在每个地区均可使用。

## 引脚与连接差异

表中为各规格书第 4–5 页列出的引脚名称，实际电平、时序、天线和布线需按型号核对。

| 信号 | RF2401F20 | RF2401F27 | RF2401PRO |
| --- | --- | --- | --- |
| VCC / CE | 1 VCC、3 CE | 1 VCC、3 CE | 1 VCC、2 CE |
| CSN / SCK | 4 CSN、5 SCK | 4 CSN、5 SCK | 3 CSN、4 SCK |
| MOSI / MISO | 6 MOSI、7 MISO | 6 MOSI、7 MISO | 5 MOSI、6 MISO |
| IRQ | 8 IRQ | 8 IRQ | 7 IRQ |
| 其他射频信号 | 11 ANT | 9 TXEN、10 RXEN、12 ANT、13 天线地 | 第 4 页表格未列独立 ANT 脚；具体天线结构需核对。 |

F27 规格书第 5 页称 5 V 供电时 I/O 高电平为 3.3 V；实际主机电平兼容性和收发使能时序仍需工程验证。

## 待工程核对

- F27 第 3 页写工作电压 3.3–5.0 V，第 4–5 页写 2.0–5.5 V；需确认硬件版本、有效范围和测试条件。第 4 页原理图对 13 脚的地连接与第 5 页天线地说明不同，需先确认实物和参考 PCB，不能自行选择接法。
- F27 第 5 页对数据速率和功率档位的文字使用 MHz / kHz，而第 3–4 页用 kbps / Mbps 描述数据速率；需确认单位和实际可用档位。F20 第 4 页列功率档 3 对应 20 dBm，第 5 页布局图附注却写功率档设为 2 或以下；适用条件需核对。
- F20 和 PRO 的官网标题或规格书提及认证；具体订货型号、地区、证书版本及有效性尚未核验，不将说明等同当前认证结论。
- 核对各型号供电、引脚、射频功率、天线和软件配置；配件及其他无线设备的互通尚未实测。

## 相关内容

- [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)
- [天线匹配](/wiki/zh/antennas-accessories/antennas/selection-guide/match-antenna-to-module/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
