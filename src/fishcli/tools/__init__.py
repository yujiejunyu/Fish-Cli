# @author yujun
# 文件职责：tools 子包入口，导出工具注册表与内置工具，并复用 file_ops 纯逻辑。

# Export the file_ops module so other code can reuse the pure logic.
from fishcli.tools import file_ops  # noqa: F401
from fishcli.tools.builtins import get_builtin_tools
from fishcli.tools.registry import ToolRegistry

__all__ = ["ToolRegistry", "get_builtin_tools", "file_ops"]
