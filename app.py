import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.react_agent import ReactAgent
from agent.tools.agent_tools import rag_summarize, get_time, fill_context_for_report

st.set_page_config(
    page_title="777日记精灵",
    page_icon="📔",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📔 777日记精灵")
st.markdown("---")

if "agent" not in st.session_state:
    st.session_state.agent = ReactAgent([rag_summarize, get_time, fill_context_for_report])

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("请输入您的问题..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            for chunk in st.session_state.agent.execute_stream(prompt):
                if chunk.strip():
                    full_response += chunk
                    message_placeholder.markdown(full_response + "▌")
        except Exception as e:
            full_response = f"抱歉，发生了错误：{str(e)}"
            message_placeholder.markdown(full_response)
        
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})

with st.sidebar:
    st.header("✨ 快捷功能")
    
    quick_queries = [
        "总结一下我的日记",
        "分析一下我的心路历程",
        "现在几点了？",
        "帮我生成一份报告"
    ]
    
    for query in quick_queries:
        if st.button(query, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": query})
            with st.chat_message("user"):
                st.markdown(query)
            
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                full_response = ""
                
                try:
                    for chunk in st.session_state.agent.execute_stream(query):
                        if chunk.strip():
                            full_response += chunk
                            message_placeholder.markdown(full_response + "▌")
                except Exception as e:
                    full_response = f"抱歉，发生了错误：{str(e)}"
                    message_placeholder.markdown(full_response)
                
                message_placeholder.markdown(full_response)
            
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            st.rerun()
    
    st.markdown("---")
    st.subheader("📋 功能说明")
    st.markdown("""
    - **RAG检索**：智能检索您的日记内容
    - **时间查询**：获取当前时间信息
    - **报告生成**：智能总结您的日记
    """)
