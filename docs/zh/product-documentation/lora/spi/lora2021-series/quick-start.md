---
title: "快速上手"
description: "使用对应的 LoRa2021 系列演示板完成首次双向收发。"
---

准备两块与待测型号相匹配的演示板和两根对应频段的天线。首次联调建议两端使用同一型号和频段版本，便于排除供电、引脚和射频配置差异。

::::steps[完成首次收发]
:::step[接天线并上电]
按[引脚与硬件连接](/wiki/zh/product-documentation/lora/spi/lora2021-series/pinout-and-hardware/)核对模块、电源和天线接口。演示板只选一种供电方式。普通款规格书的演示板照片标注 LoRa1121，操作前以实物丝印和对应演示板手册确认适用性。
:::

:::step[把两块板设为同一组 LoRa 参数]
进入设置界面，用 UP / DOWN 选择参数，短按 SET 进入修改，修改后再短按 SET 确认。两端的频段、频率、扩频因子、带宽和编码率要一致。频率应符合模块版本及当地使用条件。
:::

:::step[分别进入 Master 和 Slave]
一块设为 Master，另一块设为 Slave。配置完成后，在设置界面长按 SET 进入所选模式。观察两块板的发送和接收计数。接收计数持续增长后，记录当前配置供后续测试使用。
:::
::::

:::details[接收计数没有增长]
先确认两端都已长按 SET 进入工作模式，再逐项核对调制方式、频段、频率和 LoRa 参数。检查天线接在当前频段对应的射频口，并观察发射时供电有无跌落。若使用自研主控，再检查 NSS、BUSY、RESET 和 SPI 信号。
:::

自研主控接线可同时参考 [STM32 SPI 通用开发](/wiki/zh/technical-guides/development/spi-with-stm32/)。演示板按键和设置项见 [LoRa2021 V1.3 第 8–10 页](https://www.nicerf.com/pdf/lora2021-ce-fcc-certified-dual-band-lora-wireless-communication-module-v1.3.pdf#page=8)及 [LoRa2021F33-2G4 V1.3 第 9–11 页](https://www.nicerf.com/pdf/lora2021f33-2g4-2w-high-power-high-speed-multi-band-lr2021-wireless-communication-module-v1.3.pdf#page=9)。
