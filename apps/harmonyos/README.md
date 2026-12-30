# 遥令

遥令是 agent-relay 的鸿蒙手机客户端，计划使用 ArkTS 和 ArkUI。目标 SDK 和最低兼容版本待定，当前尚未创建工程。

手机端负责选择电脑和会话、发送任务、展示进度和处理审批。界面需要区分中转服务收到请求、电脑收到请求和 Codex 执行完成。重连时先核对任务状态，避免重复发送。详见[三端联调场景](../../tests/e2e/README.md)。

## 静态检查

有源码后，可使用 Python 3 和 [arkts-code-check](https://github.com/KwaiAppTeam/ks-arkts-skills/tree/76b420d7e99c410971e46e278d83369d7de71c4f/arkts-code-check) 做静态检查。将该工具目录放到 `~/.agents/skills/` 或 `~/.codex/skills/` 下，在仓库根目录运行以下命令。

```powershell
python -X utf8 scripts/check-arkts.py
```

报告写入 `artifacts/arkts/`。退出码 0 表示未发现问题，1 表示发现问题，2 表示检查未完成，例如尚无源码或缺少工具。
