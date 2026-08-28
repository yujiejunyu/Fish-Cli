# @author yujun
# 文件职责：编程 SDK：提供 create_default_engine() 快速创建查询引擎。

from __future__ import annotations

from pathlib import Path

from fishcli.agent import QueryEngine
from fishcli.config import load_config
from fishcli.llm import create_llm_client
from fishcli.tools import ToolRegistry, get_builtin_tools


def create_default_engine(cwd: str | None = None) -> QueryEngine:
    root = str(Path(cwd or ".").resolve())
    config = load_config(project_root=root)
    client = create_llm_client(config.llm)
    registry = ToolRegistry()
    registry.register_all(get_builtin_tools())
    return QueryEngine(llm_client=client, tool_registry=registry, config=config, cwd=root)


__all__ = ["QueryEngine", "create_default_engine"]
