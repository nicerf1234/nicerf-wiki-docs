---
title: 按产品查找故障
---

先核对设备的完整型号、硬件和固件版本，再查阅对应产品资料。下列入口指向尚待工程审核的资料预览，其中的规格书差异是需要核实的线索，不能直接判断为设备故障或解决办法。

按产品线查找：[LoRa](/wiki/zh/troubleshooting/by-product/lora/)、[UWB](/wiki/zh/troubleshooting/by-product/uwb/)、[对讲机](/wiki/zh/troubleshooting/by-product/walkie-talkie/)、[无线音频](/wiki/zh/troubleshooting/by-product/wireless-audio/)或[无线数传](/wiki/zh/troubleshooting/by-product/wireless-uart/)。

| 产品 | 可先核对的资料 | 通用排查 |
| --- | --- | --- |
| LoRa1262-868 / 915 | [供电、引脚与硬件连接](/wiki/zh/product-documentation/lora/spi/lora1262-series/pinout-and-hardware/)；[产品资料](/wiki/zh/product-documentation/lora/spi/lora1262-series/) | [无法通信](/wiki/zh/troubleshooting/by-symptom/no-communication/) |
| LoRa610II | [供电和 CS 控制说明的差异](/wiki/zh/product-documentation/wireless-uart/lora-uart/lora610-series/) | [无法通信](/wiki/zh/troubleshooting/by-symptom/no-communication/)；[供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/) |
| LN610 | [供电、CS 休眠和唤醒说明的差异](/wiki/zh/product-documentation/lorawan/nodes/ln610-series/)；不适用于 LN610-X1 | [无法通信](/wiki/zh/troubleshooting/by-symptom/no-communication/) |
| SA618F22 | [供电、音频引脚及 PCB 版本](/wiki/zh/product-documentation/wireless-audio/full-duplex-voice/sa618-series/) | [无法通信](/wiki/zh/troubleshooting/by-symptom/no-communication/) |
| SA628F22 / SA628F22Pro | [供电下限与 PTT 控制说明](/wiki/zh/product-documentation/wireless-audio/full-duplex-voice/sa628-series/) | [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)；[电脑连接异常](/wiki/zh/troubleshooting/by-symptom/pc-connection/) |
| DMR818S-5W | [供电、功率与应用图](/wiki/zh/product-documentation/walkie-talkie/dmr/dmr818s-series/) | [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/) |
| DMR858M / DMR858S | [分别核对两款的供电、功率及待确认参数](/wiki/zh/product-documentation/walkie-talkie/dmr/dmr858-series/) | [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/) |
| IOT-G010 / IOT-N010 | [网关资料](/wiki/zh/product-documentation/sensor-monitoring/gateway/iot-g010/)；[节点资料](/wiki/zh/product-documentation/sensor-monitoring/nodes/iot-n010/) | [无法通信](/wiki/zh/troubleshooting/by-symptom/no-communication/)；[电脑连接异常](/wiki/zh/troubleshooting/by-symptom/pc-connection/) |

目前尚无经工程审核的型号专属故障文章。其他型号可从[产品索引](/wiki/zh/product-documentation/)查找官网资料，或从[故障现象索引](/wiki/zh/troubleshooting/by-symptom/)选择通用排查步骤。产品专属问题经核实后，应在对应产品文档维护正文，并从此处提供入口。
