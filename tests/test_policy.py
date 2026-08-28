# @author yujun
# 文件职责：路径守卫与命令守卫安全策略的单元测试。

from __future__ import annotations

import pytest

from fishcli.policy.command_guard import CommandGuard, CommandPolicyError
from fishcli.policy.path_guard import PathGuard, PathPolicyError


def test_path_guard_rejects_escape(tmp_path):
    guard = PathGuard(tmp_path)
    assert guard.validate("inside.txt") == tmp_path / "inside.txt"
    with pytest.raises(PathPolicyError):
        guard.validate("../outside.txt")


def test_command_guard_rejects_destructive_command():
    with pytest.raises(CommandPolicyError):
        CommandGuard().validate("rm -rf /")
