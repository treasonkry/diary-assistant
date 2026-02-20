import os

def get_file_MD5_hash(file_path: str) -> str:
    import hashlib
    with open(file_path, "rb") as f:
        file_hash = hashlib.md5()
        while chunk := f.read(8192):
            file_hash.update(chunk)
    return file_hash.hexdigest()

def get_file_MD5_hex(file_path: str) -> str:
    return get_file_MD5_hash(file_path)

def listdir_with_allowed_types(dir_path: str, allowed_types: list = ["txt", "md", "json", "yaml", "yml", "pdf"]) -> list:
    return [
        f for f in os.listdir(dir_path)
        if f.split(".")[-1] in allowed_types
    ]

def pdf_loader(pdf_path: str) -> str:
    import PyPDF2
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
    return text

def txt_loader(txt_path: str) -> str:
    with open(txt_path, "r", encoding="utf-8") as f:
        return f.read()

def md_loader(md_path: str) -> str:
    with open(md_path, "r", encoding="utf-8") as f:
        return f.read()
