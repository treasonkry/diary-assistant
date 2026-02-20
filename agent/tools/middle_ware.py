import logging
from typing import Callable, Any

from utils.prompts_loader import load_system_prompts, load_report_prompts

logger = logging.getLogger(__name__)


def monitor_tool(
    request: Any,
    handler: Callable[[Any], Any]
) -> Any:
    logger.info(f"执行工具：{request.tool_call['name']}")
    logger.info(f"工具参数：{request.tool_call['args']}")
    try:
        result = handler(request)
        logger.info(f"monitor工具已调用")
        if request.tool_call['name'] == "fill_context_for_report":
            request.runtime.context["report"] = True
        return result
    except Exception as e:
        logger.error(f"工具执行出错：{e}")
        raise e


def log_before_model(
    state: Any,
    runtime: Any
):
    logger.info(f"模型输入：有{len(state['message'])}条信息")
    logger.debug(f"模型上文：{state['message'][-1].content.strip()}")
    return None


def report_prompt_switch(request: Any):
    is_report = request.runtime.context.get("report", False)
    if is_report:
        return load_report_prompts()
    return load_system_prompts()