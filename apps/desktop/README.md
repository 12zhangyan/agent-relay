# AgentRelay Desktop

Windows 桌面端计划使用 C#、.NET 和 WinUI 3。目标框架和最低 Windows 版本待定，当前尚未创建工程。

桌面端负责管理设备授权和本机会话。收到手机请求后，先核对设备、会话、工作目录和操作权限，再交给 [Codex 适配器](adapters/codex/README.md)处理。适配器保留 Codex 的审批和沙箱限制，不能把手机输入直接拼成 Shell 命令。

会话不存在或权限已撤销时，向手机返回明确的失败原因，不自动切换到其他会话或目录。
