from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from typing import List
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from RAG.vector_store import VectorStore
from utils.prompts_loader import load_rag_prompts
from models.factory import chat_model

class RagSummarizeService:
    def __init__(self) -> None:
        self.vector_store = VectorStore()
        self.retriever = self.vector_store.retriever()
        self.prompt_text = load_rag_prompts()
        self.prompt_template = ChatPromptTemplate.from_template(self.prompt_text)
        self.model = chat_model
        self.chain = self._init_chain()
    
    def _init_chain(self):
        return self.prompt_template | self.model | StrOutputParser()
    
    def retriever_documents(self, query: str) -> List[Document]:
        return self.retriever.invoke(query)
    
    def summarize(self, query: str) -> str:
        document_context = self.retriever_documents(query)
        context = ""
        count = 0
        for doc in document_context:
            count += 1
            context += (f"参考资料{count}:{doc.page_content}|参考元数据:{doc.metadata}\n")
        return self.chain.invoke({"input": query, "context": context})
if __name__ == "__main__":
    rag_service = RagSummarizeService()
    query = "什么是大数据"
    summary = rag_service.summarize(query)
    print(summary)