# @author yujun
# 文件职责：snapshot 子包入口，导出快照服务与记录类型。

from fishcli.snapshot.service import SnapshotRecord, SnapshotService

__all__ = ["SnapshotRecord", "SnapshotService"]
