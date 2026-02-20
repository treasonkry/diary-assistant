from utils.path_tool import get_abs_path
from utils.config_handler import load_prompts_config

prompt_config = load_prompts_config()

def load_system_prompts() -> str:
    """加载系统提示词"""
    try:
        with open(get_abs_path(prompt_config['main_prompts_path']), "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "系统提示词文件未找到"

def load_rag_prompts() -> str:
    """加载RAG提示词"""
    try:
        with open(get_abs_path(prompt_config['rag_prompts_path']), "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "RAG提示词文件未找到"

def load_report_prompts() -> str:
    """加载报告提示词"""
    try:
        with open(get_abs_path(prompt_config['report_prompts_path']), "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "报告提示词文件未找到"

load_system_prompts()
load_rag_prompts()
load_report_prompts()
