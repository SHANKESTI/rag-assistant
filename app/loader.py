from langchain_community.document_loaders import (
    PyPDFLoader,
    CSVLoader,
    TextLoader,
    WebBaseLoader,
    JSONLoader
) 
from langchain_text_splitters import RecursiveCharacterTextSplitter
import json
import unicodedata
import pytesseract
from PIL import Image
from langchain_core.documents import Document

def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = unicodedata.normalize("NFKC", text)
    text = text.encode("utf-8", "ignore").decode("utf-8")
    return text.strip()

def load_split(path:str):
    if path.endswith('.pdf'):
        loader=PyPDFLoader(path)
    elif path.endswith('.txt'):
        loader=TextLoader(path)
    elif path.endswith('.csv'):
        loader=CSVLoader(path)
    elif path.endswith('.json'):
        loader=JSONLoader(
        file_path=path,
        jq_schema=".",
        text_content=False
        )
    elif path.startswith('http'):
        loader=WebBaseLoader(path)
    elif path.endswith((".png", ".jpg", ".jpeg")):

        image = Image.open(path)

        text = pytesseract.image_to_string(image)

        docs = [Document(page_content=text)]
    else:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        json_data = {"content": content}

        with open("temp.json", "w") as jf:
            json.dump(json_data, jf)

        loader = JSONLoader(
            file_path="temp.json",
            jq_schema=".content"
        )
    docs=loader.load()
    for doc in docs:
        doc.page_content = clean_text(doc.page_content)

    print("Documents loaded:", len(docs))
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
    )
    chunks=splitter.split_documents(docs)
    print("Chunks created:", len(chunks))
    return chunks








