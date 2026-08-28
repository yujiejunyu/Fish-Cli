# @author yujun
# 文件职责：memory 子包入口，导出记忆管理器与记忆条目类型。

from fishcli.memory.manager import (
    DEFAULT_MAX_CONTENT_LENGTH,
    DEFAULT_MAX_ENTRIES_PER_SCOPE,
    MemoryEntry,
    MemoryManager,
)

__all__ = [
    "DEFAULT_MAX_CONTENT_LENGTH",
    "DEFAULT_MAX_ENTRIES_PER_SCOPE",
    "MemoryEntry",
    "MemoryManager",
]
