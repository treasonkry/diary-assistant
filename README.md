# 777日记精灵 - AI 个人日记助手

一个基于 RAG 技术的智能日记助手，支持文档检索、总结和报告生成。

## 🚀 功能特性

- **智能检索**：基于向量数据库的 RAG 检索
- **多轮对话**：支持上下文感知的对话
- **报告生成**：智能总结日记内容
- **时间查询**：获取当前时间信息
- **流式输出**：实时响应，类似 ChatGPT 体验

## 🛠️ 技术栈

- **前端**：Streamlit
- **后端**：Python + LangChain
- **向量数据库**：FAISS
- **AI 模型**：Ollama (Qwen3:8b)
- **工具集成**：RAG 检索、时间查询、报告生成

## 📁 项目结构

```
learn_agent/
├── agent/                 # AI 代理模块
│   ├── react_agent.py    # 反应式代理
│   └── tools/            # 工具定义
├── RAG/                  # 检索增强生成模块
│   ├── vector_store.py   # 向量数据库
│   └── rag_service.py    # RAG 服务
├── models/               # 模型工厂
├── utils/                # 工具函数
├── config/               # 配置文件
├── prompts/              # 提示词模板
├── app.py               # Streamlit 前端
├── run.bat             # Windows 启动脚本
└── requirements.txt    # 依赖列表
```

## ⚙️ 安装与运行

### 1. 克隆项目
```bash
git clone <repository-url>
cd learn_agent
```

### 2. 创建虚拟环境
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 配置模型
确保已安装并运行 Ollama，并下载 Qwen3:8b 模型：
```bash
ollama pull qwen3:8b
```

### 5. 运行应用
```bash
# Windows
double-click run.bat
# 或手动运行
streamlit run app.py
```

## 🔧 配置说明

### 模型配置
编辑 `config/rag_config.yaml`：
```yaml
chat_model_name: "qwen3:8b"
embedding_model_name: "nomic-embed-text:137m-v1.5-fp16"
```

### 向量数据库配置
编辑 `config/chroma_config.yaml`：
```yaml
collection_name: "agent"
persist_directory: "RAG/faiss_db"
chunk_size: 1000
chunk_overlap: 200
```

## 📝 使用说明

1. **启动应用**后，在聊天框中输入问题
2. **快捷功能**：侧边栏提供常用问题按钮
3. **文档加载**：将日记文件放入 `data/` 目录后运行 `python RAG/vector_store.py`
4. **对话历史**：应用会自动保存对话记录

## 🎯 核心功能

### RAG 检索
- 智能检索日记内容
- 基于语义相似度匹配
- 支持 PDF、TXT、MD 格式

### 多轮对话
- 上下文感知
- 工具自动调用
- 流式响应输出

### 报告生成
- 智能总结日记
- 结构化输出
- 时间范围分析

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 📞 联系

如有问题，请通过 GitHub Issues 联系。