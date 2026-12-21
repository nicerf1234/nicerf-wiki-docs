---
title: 连接 The Things Stack 或 ChirpStack
description: 核对 LoRaWAN 设备、网关和平台设置，并观察入网及上行事件。
---

:::caution[预览内容]
本文说明通用的 OTAA 接入流程，尚待工程审核；它不代表任何 NiceRF 型号或固件已经完成平台兼容测试。设备命令、区域参数和平台界面以当前产品及平台文档为准。
:::

## 准备信息

确认设备确实支持 LoRaWAN，而不是仅支持 LoRa 调制；记录设备型号、硬件和固件版本、LoRaWAN MAC 版本、区域参数版本、频率计划及激活方式。还需要可使用的 LoRaWAN 网络服务，以及能覆盖设备、频率计划匹配并连接该服务的网关；使用公共网络时先确认覆盖和使用条件。

OTAA 通常需要设备标识 DevEUI、JoinEUI（部分资料称 AppEUI）以及与设备及平台配置相符的密钥。不同协议版本和 Join Server 部署所需字段不同：The Things Stack 的设备注册说明区分了 LoRaWAN 1.0.x 与 1.1.x 的密钥字段，[ChirpStack 文档](https://www.chirpstack.io/docs/guides/connect-device.html)也说明了使用外部 Join Server 时的区别。按实际版本及管理方式配置，不直接套用其他型号的命令或示例值。

密钥只在授权的设备和平台中配置；记录或提交日志、截图时去除密钥、令牌和其他敏感信息。检查设备工具与平台对标识的显示格式和字节顺序要求，不因显示顺序不同就擅自修改设备身份。

## 建立平台记录

1. 检查网关是否接入目标服务、工作正常，并确认终端、网关及平台的区域和信道配置相符。频率计划还应符合实际使用地区的规定。
2. 在平台建立或选择应用，再按设备实际能力注册节点。使用 **The Things Stack** 时，可按[设备注册文档](https://www.thethingsindustries.com/docs/hardware/devices/adding-devices/)选择已有设备配置或手工填写必要信息。
3. 使用 **ChirpStack** 时，先建立或选择匹配的设备配置（Device Profile），核对激活方式、LoRaWAN 版本和区域参数版本；再在应用中创建设备，并按部署方式配置相应密钥。具体入口见[连接设备指南](https://www.chirpstack.io/docs/guides/connect-device.html)。
4. 按型号文档在节点侧配置与平台一致的身份、区域和 OTAA 参数；确认修改如何保存。平台成功创建设备记录只表示登记完成，不表示节点已入网。

## 观察入网和上行

1. 启动节点的 OTAA 入网流程，同时查看设备日志和平台事件。正常的 OTAA 流程涉及设备发出的 JoinRequest 与网络返回的 JoinAccept；两者的具体显示位置随平台而异。
2. 平台显示已处理或尝试下发 JoinAccept，并不单独证明设备已经收到并接受它。确认设备报告入网成功，再让设备发送一次上行数据；在平台核对设备身份、接收时间及原始载荷。
3. 如需查看解析后的业务数据，使用适用于该设备及固件的载荷解析规则，并将解析结果与设备实际发送内容对照。能看到上行事件，不等于载荷格式或后续业务集成已经验证。

## 没有入网时检查什么

| 观察到的情况 | 下一步 |
| --- | --- |
| 网关没有看到节点的 JoinRequest | 先确认节点确实发起入网，再核对供电、天线、覆盖、频率计划、信道和网关连接。 |
| 网关看到 JoinRequest，设备记录中没有相应事件 | 核对网关是否转发到目标服务，以及设备标识、应用和区域配置；查看平台事件或错误信息。 |
| 看到 JoinRequest，但没有完成入网 | 核对设备与平台的身份、密钥、协议版本及 Join Server 配置；同时检查网络是否能经网关下发 JoinAccept、节点是否在相应接收窗口接收。 |
| 节点显示已入网，但平台看不到上行 | 核对设备实际发送操作、上行信道、网关转发、平台事件和当前会话；保留脱敏日志再逐项排查。 |

以上是排查方向，不是对单个错误的确定诊断。ChirpStack 提供了[网关帧与设备帧的分层检查方法](https://www.chirpstack.io/docs/guides/connect-device.html#troubleshooting)，The Things Stack 的[设备故障说明](https://www.thethingsindustries.com/docs/hardware/devices/troubleshooting/)列出了注册和配置问题。

## 相关内容

- [LoRa 与 LoRaWAN 的区别](/wiki/zh/selection-guide/comparison/lora-vs-lorawan/)
- [LoRaWAN 网络架构](/wiki/zh/technical-guides/lorawan/network-architecture/)
- [LN610 与 LG1301-SE 入网准备资料（待审核）](/wiki/zh/product-documentation/lorawan/nodes/ln610-series/network-join/)
- [LoRaWAN 网关与节点资料入口](/wiki/zh/product-documentation/lorawan/)
- [两个无线模块无法通信](/wiki/zh/troubleshooting/by-symptom/no-communication/)
