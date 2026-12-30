# agent-relay

agent-relay 的目标是让你在外网用鸿蒙手机操作自己 Windows 电脑上的 Agent。一期只接入 Codex。

仓库已完成初始化。手机端、电脑端和中转服务都还没有可运行的版本。

## 一次远程操作怎么走

```text
遥令（HarmonyOS） ⇄ 中转服务（公网服务器） ⇄ AgentRelay Desktop（Windows） ⇄ 本机 Codex
```

按目前的设计，遥令通过中转服务把请求发给指定电脑。AgentRelay Desktop 核验设备、会话、工作目录和操作权限，调用本机 Codex，再沿原路返回进度和结果。Codex 凭据留在电脑上，无需向公网开放电脑的控制端口。

## 仓库结构

| 目录 | 用途 |
| --- | --- |
| [apps/harmonyos](apps/harmonyos/) | 遥令的手机界面和连接管理 |
| [apps/desktop](apps/desktop/) | AgentRelay Desktop 和 [Codex 适配器](apps/desktop/adapters/codex/) |
| [services/relay](services/relay/) | 公网中转服务 |
| [protocol](protocol/) | 三端共用的消息定义和示例 |
| [deploy](deploy/) | 中转服务的部署配置与说明 |
| [tests/e2e](tests/e2e/) | 手机、服务器和电脑之间的联调场景 |
| [scripts](scripts/) | ArkTS 静态检查脚本 |

## 一期还需确认

- 手机如何与电脑配对，手机丢失后如何撤销授权？
- 手机能否接管已有 Codex 会话，哪些操作需要在电脑上确认？
- 手机断网时任务是否继续，重连后如何补看进度并避免重复执行？
