from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from typing import List
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.config_handler import load_chroma_config, get_abs_path
from models.factory import embedding_model, chat_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.file_handler import txt_loader, pdf_loader, md_loader, listdir_with_allowed_types


class VectorStore:
    def __init__(self):
        chroma_config = load_chroma_config()
        self.config = chroma_config
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_config["chunk_size"],
            chunk_overlap=chroma_config["chunk_overlap"],
            separators=chroma_config["separators"],
            length_function=len 
        )
        self.persist_directory = chroma_config.get("persist_directory", "faiss_db")
        
        if os.path.exists(self.persist_directory):
            self.vectorstore = FAISS.load_local(self.persist_directory, embedding_model, allow_dangerous_deserialization=True)
        else:
            self.vectorstore = FAISS.from_texts(["初始化"], embedding_model)
    
    def retriever(self):
        return self.vectorstore.as_retriever(search_kwargs={"k": self.config["k"]})
    
    def load_documents(self):
        print("=" * 60)
        print("开始加载文档到向量数据库")
        print("=" * 60)
        
        def check_md5_hex(md5_for_check: str) -> bool:
            if not os.path.exists(get_abs_path(self.config["md5_hex_store"])):
                open(get_abs_path(self.config["md5_hex_store"]), "w").close()
                return False
            with open(get_abs_path(self.config["md5_hex_store"]), "r", encoding='utf-8') as f:
                for line in f:
                    if md5_for_check == line.strip():
                        return True
                return False
        
        def save_md5_hex(md5_hex: str):
            with open(get_abs_path(self.config["md5_hex_store"]), "a", encoding='utf-8') as f:
                f.write(md5_hex + "\n")
        
        def get_file_documents(file_path: str) -> List[Document]:
            file_type = file_path.split(".")[-1]
            if file_type == "pdf":
                content = pdf_loader(file_path)
            elif file_type == "txt":
                content = txt_loader(file_path)
            elif file_type == "md":
                content = md_loader(file_path)
            else:
                raise ValueError(f"不支持的文件类型: {file_type}")
            return self.splitter.split_documents([Document(page_content=content, metadata={"source": file_path})])
        
        data_path = get_abs_path(self.config["data_path"])
        print(f"数据目录: {data_path}")
        
        allowed_file_types = listdir_with_allowed_types(data_path)
        print(f"找到 {len(allowed_file_types)} 个文件:")
        for file in allowed_file_types:
            print(f"  - {file}")
        print()
        
        loaded_count = 0
        skipped_count = 0
        skipped_files = []
        loaded_files = []
        
        for file_path in allowed_file_types:
            import hashlib
            full_path = os.path.join(data_path, file_path)
            
            with open(full_path, "rb") as f:
                file_hash = hashlib.md5(f.read()).hexdigest()
            
            if not check_md5_hex(file_hash):
                print(f"📄 新文件: {file_path}")
                print(f"   MD5: {file_hash}")
                docs = get_file_documents(full_path)
                if docs:
                    self.vectorstore.add_documents(docs)
                    save_md5_hex(file_hash)
                    loaded_count += 1
                    loaded_files.append(file_path)
                    print(f"   ✓ 已加载 {len(docs)} 个文档块")
                else:
                    print(f"   ✗ 文档分割失败")
            else:
                skipped_count += 1
                skipped_files.append(file_path)
                print(f"⏭️  已存在: {file_path}")
                print(f"   MD5: {file_hash}")
                print(f"   → 跳过加载（已在向量数据库中）")
            print()
        
        print("=" * 60)
        print(f"文档加载完成!")
        print(f"  - 新加载: {loaded_count} 个文件")
        if loaded_files:
            print(f"    {', '.join(loaded_files)}")
        print(f"  - 已跳过: {skipped_count} 个文件")
        if skipped_files:
            print(f"    {', '.join(skipped_files)}")
        print("=" * 60)
        
        print("正在保存向量数据库...")
        self.save()
        print("✓ 向量数据库已保存")
    
    def save(self):
        if not os.path.exists(self.persist_directory):
            os.makedirs(self.persist_directory)
        self.vectorstore.save_local(self.persist_directory)

if __name__ == "__main__":
    vector_store = VectorStore()
    vector_store.load_documents()