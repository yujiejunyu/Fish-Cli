# @author yujun
# 文件职责：web 子包入口，导出网页抓取与搜索函数。

from fishcli.web.fetch import fetch_url
from fishcli.web.search import search_web

__all__ = ["fetch_url", "search_web"]
