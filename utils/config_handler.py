import yaml
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.path_tool import get_abs_path


def load_rag_config(config_file: str = "config/rag_config.yaml") -> dict:
    """加载 RAG 配置文件"""
    with open(get_abs_path(config_file), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_agent_config(config_file: str = "config/agent_config.yaml") -> dict:
    """加载 Agent 配置文件"""
    with open(get_abs_path(config_file), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_chroma_config(config_file: str = "config/chroma_config.yaml") -> dict:
    """加载 Chroma 配置文件"""
    with open(get_abs_path(config_file), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_prompts_config(config_file: str = "config/prompts.yaml") -> dict:
    """加载 Prompts 配置文件"""
    with open(get_abs_path(config_file), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


if __name__ == "__main__":
    rag_config = load_rag_config()
    agent_config = load_agent_config()
    chroma_config = load_chroma_config()
    prompts_config = load_prompts_config()
    print(agent_config)
