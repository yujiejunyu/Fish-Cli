# @author yujun
# 文件职责：包入口脚本，支持通过 python -m fishcli 启动 CLI。

from fishcli.entrypoints.cli import app

app()
