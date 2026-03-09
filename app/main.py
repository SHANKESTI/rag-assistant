from fastapi import FastAPI,UploadFile, File
from pydantic import BaseModel
from app.graph import workflow
from dotenv import load_dotenv
import shutil,os,re
load_dotenv()

app=FastAPI()
class questionanswer(BaseModel):
    session_id:str
    question:str

from app.retriever import ingest_documents

UPLOAD_DIR = "data"

os.makedirs(UPLOAD_DIR, exist_ok=True)
import re

def extract_url(text):
    match = re.search(r'https?://\S+', text)
    return match.group(0) if match else None

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    ingest_documents(file_path)

    return {"message": "File uploaded and indexed"}

@app.post("/ask")
def ask_question(request: questionanswer):

    url = extract_url(request.question)

    if url:
        print("URL detected:", url)
        ingest_documents(url)

    result = workflow.invoke({
        "session_id": request.session_id,
        "question": request.question
    })

    return {"answer": result.get("answer", "No answer generated")}