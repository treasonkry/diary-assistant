from langchain_core.tools import Tool, tool
import datetime

_rag_service = None

def get_rag_service():
    global _rag_service
    if _rag_service is None:
        from RAG.rag_service import RagSummarizeService
        _rag_service = RagSummarizeService()
    return _rag_service

@tool(description="从向量数据库中检索文档并总结")
def rag_summarize(query: str) -> str:
    """根据查询内容总结文档"""
    rag = get_rag_service()
    return rag.summarize(query)

@tool(description="获取当前时间，无参数时返回当前时间")
def get_time(query: str = "") -> str:
    """根据查询内容获取时间信息"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool(description="无输入参数，调用后触发中间件注入模型上下文信息，为后续提示词切换提供上下文信息")
def fill_context_for_report():
    return "[fill_context_for_report]已经调用"