# @author yujun
# 文件职责：llm 子包入口，导出 LLM 客户端工厂与计费相关公共 API。

from fishcli.llm.factory import create_llm_client
from fishcli.llm.openai_compatible import OpenAICompatibleClient
from fishcli.llm.pricing import (
    DEEPSEEK_V4_PRICE_PROFILES,
    CostBreakdown,
    ModelPriceProfile,
    PerMillionTokenPrices,
    calculate_cost,
    get_builtin_price_profile,
    resolve_price_profile,
)

__all__ = [
    "DEEPSEEK_V4_PRICE_PROFILES",
    "CostBreakdown",
    "ModelPriceProfile",
    "OpenAICompatibleClient",
    "PerMillionTokenPrices",
    "calculate_cost",
    "create_llm_client",
    "get_builtin_price_profile",
    "resolve_price_profile",
]
