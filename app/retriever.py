from langchain_postgres import PGVector
from app.loader import load_split
from app.embeddings import get_embedding_model
import os
from dotenv import load_dotenv

load_dotenv()

DB_URI = "postgresql://postgres:postgres@postgres:5432/rag_db"

embeddings = get_embedding_model()


def create_vector_store():

    vector_store = PGVector(
        connection=DB_URI,
        embeddings=embeddings,
        collection_name="documents",
        use_jsonb=True
    )

    return vector_store


def ingest_documents(path: str):
    print("Starting ingestion for:", path)

    vector_store = create_vector_store()

    chunks = load_split(path)
    print("Total chunks:", len(chunks))
    if len(chunks) == 0:
        print("ERROR: No chunks generated")
        return

    vector_store.add_documents(chunks)

    print("Documents successfully stored in pgvector")


def create_retriever():

    vector_store = create_vector_store()

    retriever = vector_store.as_retriever(
       search_type="similarity",
        search_kwargs={"k": 8}
    )

    return retriever