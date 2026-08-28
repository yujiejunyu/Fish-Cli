# @author yujun
# 文件职责：lsp 子包入口，导出文件诊断函数。

from fishcli.lsp.diagnostics import diagnose_file

__all__ = ["diagnose_file"]
