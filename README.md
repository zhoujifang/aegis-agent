# Aegis Agent Platform

开发依据为 [需求规格说明书 V1.0](docs/Aegis_Agent_Platform需求文档.docx) 第 8 章。按阶段交付，当前开发指令优先。

目标架构采用模块化单体。Aegis Server 负责鉴权、隔离和会话管理，通过服务层调用 Hermes Runtime。Hermes 管理单次运行和受控工具调用。后续 RAG 提供带来源的授权检索，MCP 连接外部工具，多智能体通过主管分派并汇总任务。

## 阶段 0 · 工程初始化

安装 uv 后，在项目根目录运行以下命令。

```powershell
uv sync --locked --python 3.12
uv run pytest -q
uv run python main.py
```

访问 [健康检查](http://127.0.0.1:8000/health)，预期 HTTP 200 和 `{"status":"ok"}`。按 Ctrl+C 停止。该接口只检查服务存活，无需数据库、模型密钥或外部服务。

可将 .env.example 复制为 .env。系统环境变量优先。APP_ENV 默认为 local，LOG_LEVEL 默认为 INFO，控制应用的 JSON 启停日志。Uvicorn 保留自身的控制台日志。

应用入口为 app/main.py，配置和日志位于 app/core，接口测试位于 tests/integration。阶段 1 再引入用户、Agent、会话和数据库迁移。
