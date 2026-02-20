import sys
import os
from typing import List
from langchain.agents import create_agent
from langchain.tools import BaseTool

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.factory import chat_model
from agent.tools.agent_tools import rag_summarize, get_time, fill_context_for_report
from utils.prompts_loader import load_system_prompts


tools = [rag_summarize, get_time, fill_context_for_report]

class ReactAgent:
    def __init__(self, tools: List[BaseTool]):
        self.agent = create_agent(
            model=chat_model,
            system_prompt=load_system_prompts(),
            tools=tools,
        )
    
    def execute_stream(self, query: str):
        input_dict={
            "messages": [
                {"role": "user", "content": query}
            ]
        }
        for chunk in self.agent.stream(input_dict, stream_mode="values", context={"report": False}):
            print(f"DEBUG: chunk = {chunk}", file=sys.stderr)
            if isinstance(chunk, dict) and "messages" in chunk:
                messages = chunk["messages"]
                if messages:
                    latest_message = messages[-1]
                    if hasattr(latest_message, 'content') and latest_message.content:
                        content = latest_message.content.strip()
                        if content != query:
                            yield content + "\n"
            elif isinstance(chunk, dict) and "message" in chunk:
                messages = chunk["message"]
                if messages:
                    latest_message = messages[-1]
                    if hasattr(latest_message, 'content') and latest_message.content:
                        content = latest_message.content.strip()
                        if content != query:
                            yield content + "\n"

if __name__ == "__main__":
    agent = ReactAgent(tools)
    for chunk in agent.execute_stream("总结一下我的力量训练"):
        print(chunk)
            