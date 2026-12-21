---
title: "LoRa6500 系列"
description: ""
seoTitle: ""
image: ""
---

:::caution[待工程审核的本地预览]
本页依据公开规格书整理，尚未完成型号、硬件、固件和实际操作的工程审核。使用前请核对对应版本及原始资料；页面不代表产品已通过实测或正式发布。
:::

**当前整理的型号：** LoRa6500Pro、LoRa6500II

- 来源：[官网产品页](https://www.nicerf.com/uart-transceiver-module/rf-modem-lora6500pro.html)和[LoRa6500Pro 规格书 V4.3](https://www.nicerf.com/pdf/lora6500pro-5w-lora-wireless-transceiver-data-transmission-module-v4.3.pdf)。
- LoRa6500II 来源：[官网产品页](https://www.nicerf.com/uart-transceiver-module/lora-modem-lora6500ii.html)及[规格书 V1.2](https://www.nicerf.com/pdf/lora6500ii-5w-wide-voltage-high-rate-lora-uart-module-v1.2.pdf)。

## LoRa6500Pro：范围与组网

本节只适用于 LoRa6500Pro，不能直接套用到 LoRa6500II。规格书第 6–7 页描述非 Mesh、Mesh 及节点 / 路由模式；TTL、RS232、RS485 为接口选项，具体订货版本和实际互通条件需核对。

| 项目 | 规格书摘录 | 来源与条件 |
| --- | --- | --- |
| 工作电压 | 9–30 V，典型 12 V | 第 4 页；电源极性、峰值能力和散热需实测。 |
| 发射功率 | 最高 +37 dBm，约 5 W | 第 4 页，12 V、433 / 470 MHz。 |
| 发射电流 | 表中列小于 1.8 A | 第 4 页，12 V、37 dBm；不能当作所有工况的峰值。 |
| 接收灵敏度 | 典型 −139 dBm | 第 4 页，91 bps。 |

## LoRa6500II：参数与接口

LoRa6500II 规格书第 3–5 页描述 TTL / RS232 / RS485 接口选项、普通模式及 Mesh 模式；与 Pro 版的固件和互通尚未实测。

| 项目 | 规格书摘录 |
| --- | --- |
| 电源 | 第 4 页 9–30 V，典型 12 V；供电峰值及散热待核 |
| 频段 | 第 4 页分列 433 / 470 / 868 / 915 MHz 选项及相应范围，按订货版本核对 |
| 发射功率与电流 | 第 4 页上限 +37 dBm；发射电流典型栏 <1.6 A，该行未标测试条件 |
| 空中速率 | 第 4 页 LoRa 1312–62500 bps；不可套用 Pro 版速率 |
| 接收灵敏度 | 第 4 页典型 −129 dBm @ 1.3 kbps |

第 17 页列 1 VCC、2 TXD、3 RXD、4 GND、5 A+、6 B−、7 SET、8 CS；实际接口版本、电平和端子方向需核对。第 7 页写 CS 高电平休眠，第 17 页却写低电平休眠；第 4 页休眠电流列 <2 mA，第 7 页写微安级，实际版本和测试条件均待确认。

第 19 页分别列以下订货名称，实际在售组合及接口适用性需核对：

| 频段 | TTL | RS232 | RS485 |
| --- | --- | --- | --- |
| 433 MHz | LoRa6500II-TTL-433 | LoRa6500II-232-433 | LoRa6500II-485-433 |
| 470 MHz | LoRa6500II-TTL-470 | LoRa6500II-232-470 | LoRa6500II-485-470 |
| 868 MHz | LoRa6500II-TTL-868 | LoRa6500II-232-868 | LoRa6500II-485-868 |
| 915 MHz | LoRa6500II-TTL-915 | LoRa6500II-232-915 | LoRa6500II-485-915 |

## 待工程核对

- 第 3 页提及 433 / 470 / 868 / 915 MHz 可定制，第 4 页电气参数仅列 433 / 470 MHz；其他频段是否可供及功率需确认。
- 第 17 页 TXD / RXD 的对接文字与第 18 页交叉接线图不同；需按 TTL、RS232 或 RS485 的实际版本确认接线。
- 第 17 页 `0A` 条目标题与内部命令和返回描述不一致；协议、固件和 CRC 配置需实测，不直接照搬该示例。
- 组网跳数、节点 ID、天线、散热和与其他设备的兼容性均未经过工程审核或实测。
- LoRa6500II 第 7、17 页的 CS 休眠电平相反，休眠电流描述也需确认；核对具体接口、电源峰值、频段、固件、Mesh 与 Pro 版互通。

## 相关内容

- [Mesh 组网模块](/wiki/zh/product-documentation/wireless-uart/mesh/)
- [供电异常与发射重启](/wiki/zh/troubleshooting/by-symptom/power-restart/)

资料整理日期：2026-12-04；适用版本及内容仍待工程确认。
