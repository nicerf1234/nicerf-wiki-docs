---
title: "SA818 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** SA818S

- 本页仅整理 SA818S，未核对 SA818Pro、SA818S-CE、SA818S-RX 的差异。
- 来源：[SA818S V1.8 规格书](https://www.nicerf.com/pdf/sa818s-1w-embedded-walkie-talkie-module-v1.8.pdf)及[官网产品页](https://www.nicerf.com/walkie-talkie-module/1w-embedded-walkie-talkie-module-sa818s.html)。

## 概述与参数

规格书第 3 页介绍模拟对讲、串口控制与音频连接。第 4 页列出工作电压 3.3–5.5 V、典型 4.2 V，并分别列出 UHF 和 VHF 选项；应确认实际订购频段，不能假定单个模块覆盖全部选项。

## 硬件与配置

第 5 页为应用框图，第 5–10 页为协议和命令，第 10 页为引脚定义。连接音频输入输出、电源及 PTT 控制前，需要按实物版本逐项核对。

### 规格书参数摘录

以下来自第 4 页，供工程师对照原文审核；实际工作条件以规格书及实测为准。

| 项目 | 规格书所列值 | 条件或说明 |
| --- | --- | --- |
| 供电 | 3.3–5.5 V，典型 4.2 V | 接入前确认电源及实物版本。 |
| 接收电流 | 典型 60 mA | 表中未给出本行其他测试条件。 |
| 发射电流，高功率 | 典型 650 mA，最大 750 mA | 电源设计还需考虑启动、布线及实际峰值。 |
| 发射电流，低功率 | 典型 450 mA，最大 550 mA | 同上。 |
| 发射功率，高功率 | 最小 28、典型 29.5、最大 31 dBm | 表中条件为 VCC = 4.0 V。 |
| 发射功率，低功率 | 最小 25、典型 26.5、最大 27 dBm | 表中条件为 VCC = 4.0 V。 |
| 接收灵敏度 | 典型 −124 dBm | 表中未给出此行测试条件，需工程师补充。 |
| 信道带宽 | 12.5 kHz 或 25 kHz | 第 3、7 页；实际配置需与工作条件一致。 |

### 硬件连接要点

VBAT 为 8 脚，GND 为 9、10 脚，ANT 为 12 脚；PTT 低电平发射、高电平接收。H/L 悬空选择高功率、低电平选择低功率，规格书明确要求**不能接 VDD 或 CMOS 输出高电平**。完整引脚、音频框图及连接注意事项见下方“引脚与音频连接”；电平和实际电路仍需审核。

### 串口资料

规格书第 5 页列出 ASCII 串口通信，运行后的标准设置为 **9600 bps、8 数据位、无校验、1 停止位**，命令和响应以 CR、LF 结尾。第 6 页的握手命令及预期应答如下；该流程尚未在实物上验证：

```text
发送：AT+DMOCONNECT<CR><LF>
应答：+DMOCONNECT:0<CR><LF>
```

第 6–7 页列出的 `AT+DMOSETGROUP` 可设置带宽、发射和接收频率、发射及接收亚音、静噪等级；第 9–10 页列出读取组参数及软件版本的命令。写入前需确认实际模块的频段、固件、合法频率和参数范围；本页不提供未经实测的整套配置步骤。

## 待工程核对

- 实测音频链路、指令、频道配置和发射接收；确认天线及开发板兼容性。
- 核对同系列其他型号及认证文件，不能把 CE 版本的认证直接套用到其他型号。
- 确认不同订货频段及定制版本、串口电平、休眠操作和电源瞬态要求。规格书第 3 页提到与 SA818 接口兼容，但本稿未核实所有版本。
- 第 5 页称命令均以 `AT` 开头，但第 6、8 页又列出 `S+`、`RSSI?` 形式；第 8 页 RSSI 标题、格式及响应示例也存在写法差异。需依据实际固件确认指令及返回格式。
- 第 9 页读取组参数的返回格式使用等号，示例使用冒号；需确认实际格式及适用固件版本。

## 其他相关型号

以下型号尚未完成差异和资料审核，本页的具体参数及接线说明不自动适用于这些型号。

- [SA818Pro 官网产品页](https://www.nicerf.com/walkie-talkie-module/sa818pro-walkie-talkie-module.html)
- [SA818S-CE 官网产品页](https://www.nicerf.com/walkie-talkie-module/walkie-talkie-module-sa818s-ce.html)

## 相关内容

- [引脚与音频连接](/wiki/zh/product-documentation/walkie-talkie/analog/sa818-series/pinout-and-audio-connection/)
- [SA818S 开发板资料（待核）](/wiki/zh/antennas-accessories/demo-kits/walkie-talkie/#demo-demo-board-for-sa818s)
- [电脑或上位机连接异常](/wiki/zh/troubleshooting/by-symptom/pc-connection/)
- [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)

资料整理日期：2026-12-03；适用版本及内容仍待工程确认。
