from abc import ABC, abstractmethod
from langchain_core.language_models import BaseChatModel
from langchain_ollama import OllamaEmbeddings
from langchain_ollama import ChatOllama
from typing import Optional
from langchain_core.embeddings import Embeddings
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.config_handler import load_rag_config


class BaseModelFactory(ABC):
    @abstractmethod
    def generator(self)->Optional[Embeddings|BaseChatModel]:
        pass


class ChatOllamaModelFactory(BaseModelFactory):
    def generator(self)->Optional[BaseChatModel]:
        rag_config = load_rag_config()
        return ChatOllama(
            model=rag_config["chat_model_name"],
            temperature=rag_config.get('temperature', 0.7),
            max_tokens=rag_config.get('max_tokens', 2000),
            top_p=rag_config.get('top_p', 0.9),
            top_k=rag_config.get('top_k', 40)
        )


class OllamaEmbeddingFactory(BaseModelFactory):
    def generator(self)->Optional[Embeddings]:
        rag_config = load_rag_config()
        return OllamaEmbeddings(
            model=rag_config["embedding_model_name"]
        )


def get_embedding_model():
    return OllamaEmbeddingFactory().generator()


def get_chat_model():
    return ChatOllamaModelFactory().generator()


embedding_model = get_embedding_model()
chat_model = get_chat_model()
