from typing import TypedDict,List
from langgraph.graph import StateGraph,START,END
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI
from app.retriever import create_retriever
from dotenv import load_dotenv
import unicodedata
load_dotenv()

retriever=create_retriever()

model=ChatOpenAI(
    model='gpt-4o-mini',
    temperature=0,
    max_tokens=500
)

class RAGSTATE(TypedDict):
    question:str
    context:List[Document]
    answer:str

def format_context(docs: List[Document]) -> str:
    """
    Convert retrieved documents into a clean context string
    with unicode normalization.    """
    texts = []
    for doc in docs:
        text = doc.page_content
        text = unicodedata.normalize("NFKC", text)
        texts.append(text)
    return "\n\n".join(texts)


def retriever_node(state: RAGSTATE):
    question = state["question"]

    docs = retriever.invoke(question)

    print("Retrieved docs:", len(docs))

    for d in docs[:2]:
        print("Sample:", d.page_content[:200])

    return {"context": docs}

def generate_node(state: RAGSTATE):

    question = state["question"]
    docs = state.get("context", [])

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
    You are a helpful AI assistant answering questions from a document.

    Use the provided context to answer the question clearly.

    If the context contains relevant information, explain it in your own words.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = model.invoke(prompt)

    return {"answer": response.content}


graph=StateGraph(RAGSTATE)
graph.add_node("retrieve", retriever_node)
graph.add_node("generate", generate_node)

graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)

workflow = graph.compile()





