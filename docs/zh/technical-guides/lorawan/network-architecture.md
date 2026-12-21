---
title: LoRaWAN 网络架构
description: 理解终端、网关、网络服务、应用服务和入网服务的职责。
---

:::caution[预览内容]
本文介绍通用架构，尚待工程审核。产品功能、协议版本、设备类别及部署方式以具体型号和网络资料为准。
:::

## 通信经过哪些部分

```text
终端 ──无线── 网关 ──IP 网络── 网络服务 ──应用接口── 应用服务
入网服务（OTAA）与网络服务及应用服务交互
```

这是职责示意，不限定服务器必须分装在不同机器上：网关与部分服务也可能集成部署。LoRa Alliance 的[后端接口规范](https://lora-alliance.org/wp-content/uploads/2020/11/TS002-1.1.0_LoRaWAN_Backend_Interfaces.pdf)给出了终端、网关、网络服务、应用服务和入网服务的参考关系。

| 部分 | 作用 | 排查时关注 |
| --- | --- | --- |
| 终端 | 采集或处理数据，通过 LoRaWAN 发送上行并按设备类别接收下行。 | 型号、固件、供电、频率计划、激活方式和天线。 |
| 网关 | 接收无线帧并转发给网络服务；按网络安排发送下行。 | 覆盖、信道配置、供电、天线和到服务端的连接。 |
| 网络服务 | 处理网络层、设备会话、区域参数和下行调度等。 | 设备注册、区域及版本设置、网络事件和错误。 |
| 应用服务 | 接收应用数据并将其交给业务系统；具体集成方式依部署而定。 | 载荷解析、应用权限、接口与业务系统日志。 |
| 入网服务 | 参与 OTAA 入网及相关密钥处理；可以集成或单独部署。 | 设备身份、密钥管理及服务之间的配置。 |

网络服务的职责可参照 [The Things Stack 的 Network Server 文档](https://www.thethingsindustries.com/docs/concepts/architecture/components/network-server/)。具体厂商可能把上述功能组合在一个设备或服务中，因此排查时先确认实际系统边界。

## 上行、下行与激活

**上行**由终端发出，经一个或多个能够收到信号的网关转发，网络和应用服务再按配置处理。**下行**从网络侧安排，经可用网关发送给终端；是否能及时接收取决于终端类别、接收窗口、区域规则和实际链路。

OTAA 使用入网请求和入网接受流程建立会话；ABP 使用预先配置的设备地址及会话密钥，不经过相同的空中入网流程。具体所需密钥及配置字段取决于 LoRaWAN 版本和平台部署，见 [The Things Network 的设备激活说明](https://www.thethingsnetwork.org/docs/lorawan/end-device-activation/)。不要将密钥写进公开日志或截图。

## 设备类别与接收时机

| 类别 | 下行接收方式 | 需要注意 |
| --- | --- | --- |
| Class A | 上行后打开短接收窗口。 | 下行通常需要等待终端上行后的窗口。 |
| Class B | 在 Class A 基础上，利用网络信标安排额外的周期接收窗口。 | 需要设备和网络均支持并正确配置。 |
| Class C | 在 Class A 基础上，除发送等时段外尽可能持续接收。 | 接收时延与功耗取决于实际实现和使用方式。 |

类别描述参照 [The Things Network 的设备类别文档](https://www.thethingsnetwork.org/docs/lorawan/classes/)。支持 LoRaWAN 不表示某一产品支持所有类别或可以任意切换；应核对实际型号及固件。

## 相关内容

- [连接 The Things Stack 或 ChirpStack](/wiki/zh/technical-guides/lorawan/ttn-chirpstack-integration/)
- [LoRa 与 LoRaWAN 的区别](/wiki/zh/selection-guide/comparison/lora-vs-lorawan/)
- [LoRaWAN 网关与节点资料入口](/wiki/zh/product-documentation/lorawan/)
