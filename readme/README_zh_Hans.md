# Qwen Image

<img src="../assets/icon.png" width="72" alt="Qwen Image">

[English](../README.md)

通过 Ace Data Cloud 根据文字生成图片或使用参考图编辑图片，并查询原任务。扩展由 Ace Data Cloud 维护，需要 Qwen Code、Python 3.10 或更高版本及 [uv](https://docs.astral.sh/uv/)。

```sh
qwen extensions install https://github.com/AceDataCloud/QwenImageQwenCode
```

在[应用管理](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen)获取具有该服务权限的密钥，并在启动 Qwen Code 的环境设置 `ACEDATACLOUD_QWEN_IMAGE_TOKEN`。密钥会传给该 MCP 子进程；不要写进聊天或项目文件。

先用 `/qwen-image-guide` 查看包内模型参考；这不能验证密钥、权限、余额或当前价格。调用 API 前查看[当前价格](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen)和[服务指南](https://platform.acedata.cloud/documents/qwen-image-mcp?utm_source=github&utm_medium=referral&utm_campaign=evergreen)，实际操作可能消耗额度。

异步请求提交后保存返回的任务 ID，用 `qwen_image_get_task` 查询同一个任务；等待期间不要重新生成。确认任务成功且输出可用后再展示结果。

可用工具：`qwen_image_generate`, `qwen_image_edit`, `qwen_image_list_models`, `qwen_image_get_task`, `qwen_image_get_tasks_batch`。扩展固定使用 [mcp-qwen-image 2026.11.30.1](https://pypi.org/project/mcp-qwen-image/2026.11.30.1/)。
