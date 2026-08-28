# @author yujun
# 文件职责：启动装配：根据配置构建内置工具注册表，并可选择加载 MCP 工具。

from __future__ import annotations

from fishcli.config import FishCliConfig
from fishcli.mcp import McpClientManager
from fishcli.tools import ToolRegistry, get_builtin_tools


async def build_tool_registry(
    *,
    config: FishCliConfig,
    cwd: str,
) -> tuple[ToolRegistry, McpClientManager | None]:
    registry = ToolRegistry()
    registry.register_all(get_builtin_tools())
    manager: McpClientManager | None = None
    if config.features.mcp:
        manager = McpClientManager(cwd)
        registry.register_all(await manager.load_tools())
    return registry, manager
