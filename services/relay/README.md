# 中转服务

中转服务部署在公网服务器上，负责在[遥令](../../apps/harmonyos/README.md)与 [AgentRelay Desktop](../../apps/desktop/README.md) 之间转发请求和结果。服务端框架和通信方式待定，当前尚未创建工程。

路由消息时，服务端需要核验连接身份和设备授权关系，隔离不同设备与会话的消息。中转服务不执行 Codex 任务，不持有 Codex 凭据。日志中不记录会话正文、访问令牌或配对码。

消息定义见[三端通信协议](../../protocol/README.md)，部署相关文件放在 [deploy](../../deploy/README.md)。
