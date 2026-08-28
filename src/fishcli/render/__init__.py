# @author yujun
# 文件职责：render 子包入口，导出纯文本与富文本渲染器。

from fishcli.render.plain import PlainRenderer
from fishcli.render.rich_renderer import RichRenderer

__all__ = ["PlainRenderer", "RichRenderer"]
