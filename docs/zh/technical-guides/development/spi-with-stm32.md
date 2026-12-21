---
title: STM32 SPI 通用开发
description: 根据外设时序配置 STM32 SPI，并分层验证一次传输。
---

:::caution[预览内容]
本页介绍通用开发步骤，尚待工程审核和硬件验证。STM32 型号、Cube 软件版本以及无线模块的电平、时序和命令均需按实际资料核对；这里不提供可直接套用的产品驱动。
:::

## 准备资料与连接

准备 STM32 芯片及开发板资料、目标模块规格书和芯片接口手册，记录两端供电、I/O 电平、SPI 引脚、复位和状态引脚。确认电平兼容后再连接电源与公共地；按两端文档连接时钟、数据输入、数据输出和片选，必要时使用合适的电平转换。

常见四线 SPI 包含 SCK、MOSI、MISO 和 CS/NSS。由主机提供时钟；MOSI 从主机到外设，MISO 从外设到主机。片选的有效电平、建立和保持时间、是否可以在连续字节间释放，均以目标器件要求为准。[Analog Devices 的 SPI 接口介绍](https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html)说明了信号及四种时钟模式。

## 配置 STM32

1. 在 STM32Cube 工程中选择实际芯片和可用的 SPI 实例，检查引脚复用、时钟源和开发板已有连接，避免与下载、调试或其他外设冲突。
2. 按目标外设文档设置主机模式、数据位宽、位序、CPOL 和 CPHA。时钟频率由实际外设时钟和分频设置决定，应满足双方限制；不要把某个产品的 SPI 模式当成所有模块的默认值。
3. 确定片选由硬件还是 GPIO 控制。无论采用哪种方式，都要满足外设对一个事务内片选持续时间和字节间时序的要求。另行配置目标产品要求的复位、中断或忙状态信号。
4. 选择阻塞、中断或 DMA 传输方式，生成并检查工程。STM32 系列和 HAL 版本支持的功能及 API 可能不同；[ST 的 SPI 入门文档](https://wiki.st.com/stm32mcu/wiki/Getting_started_with_SPI)介绍了配置与传输方式。

## 验证一次事务

1. 按模块文档完成复位和启动等待；如果器件有忙状态信号，按其要求判断何时允许发送，设置超时并记录异常。
2. 使用目标器件文档中明确的只读识别或状态查询操作。按该器件要求组成命令、地址、占位字节及读取长度，不从其他芯片套用寄存器地址或命令。
3. 在规定的时序下选中外设并开始传输。SPI 在提供时钟的同时发送和接收；读取时发送什么占位数据、哪些返回字节有效，取决于目标器件协议。[ST 的 STM32CubeF4 双板示例](https://github.com/STMicroelectronics/STM32CubeF4/blob/master/Projects/STM32F413ZH-Nucleo/Examples/SPI/SPI_FullDuplex_ComPolling/readme.txt)展示了阻塞式全双工调用，但不是无线模块驱动。
4. 等待所选传输方式真正完成后，再按器件要求释放片选。使用中断或 DMA 时，启动调用返回并不表示数据已经传完；应依据对应 HAL 文档处理完成、错误和超时。
5. 将收到的状态或识别值与目标器件资料比较，并保存主机日志和必要波形。读回全零、全一或超时都不足以单独判定器件损坏，应依次检查供电、接地、电平、复位、片选、时钟模式和忙状态。

本地 SPI 查询成功仅说明已验证该次主机接口事务；无线参数、天线、发射与接收仍需按对应型号分别测试。

## 相关内容

- [SPI、UART 与无线 SoC 怎么选](/wiki/zh/selection-guide/comparison/spi-uart-vs-soc/)
- [无法通信、收不到数据](/wiki/zh/troubleshooting/by-symptom/no-communication/)
- [LoRa SPI 产品资料入口](/wiki/zh/product-documentation/lora/spi/)
