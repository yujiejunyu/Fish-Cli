# @author yujun
# 文件职责：mcp 子包入口，导出 MCP 客户端、配置加载与服务端 API。

from fishcli.mcp.client import McpClientManager
from fishcli.mcp.config import McpServerSpec, load_mcp_server_specs, write_chrome_devtools_config
from fishcli.mcp.server import serve_http, serve_stdio

__all__ = [
    "McpClientManager",
    "McpServerSpec",
    "load_mcp_server_specs",
    "serve_http",
    "serve_stdio",
    "write_chrome_devtools_config",
]
