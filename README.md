# 📚 RAG Assistant (LangGraph + FastAPI + pgvector)

A **Retrieval-Augmented Generation (RAG) Assistant** that allows users to upload documents and ask questions about them.
The system retrieves relevant context from a **vector database (pgvector)** and generates answers using an **LLM**.

---

## 🚀 Features

* 📄 Upload documents (PDF, TXT)
* 🔎 Semantic search using **pgvector**
* 🤖 AI-powered answers using **OpenAI models**
* ⚡ Fast retrieval with **LangChain + LangGraph**
* 🌐 REST API built with **FastAPI**
* 🖥️ Interactive UI using **Streamlit**
* 🧠 Context-aware responses from uploaded documents

---

## 🏗️ Architecture

```
User
 │
 ▼
Streamlit UI
 │
 ▼
FastAPI Backend
 │
 ▼
LangGraph Workflow
 │
 ▼
Retriever (pgvector)
 │
 ▼
LLM (OpenAI)
```

---

## 📂 Project Structure

```
RAG_SYSTEM
│
├── app
│   ├── main.py
│   ├── loader.py
│   ├── retriever.py
│   ├── graph.py
│   └── embeddings.py
│
├── ui
│   └── app.py
│
├── data
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/SHANKESTI/rag-assistant.git
cd rag-assistant
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure environment variables

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Running the Application

### Start FastAPI backend

```bash
uvicorn app.main:app --reload
```

API will run on:

```
http://127.0.0.1:8000
```

---

### Start Streamlit UI

```bash
streamlit run ui/app.py
```

UI will run on:

```
http://localhost:8501
```

---

## 📄 Upload Documents

Use the sidebar in the Streamlit UI to upload documents.

Supported formats:

* PDF
* TXT

The system will:

1. Load document
2. Split text into chunks
3. Generate embeddings
4. Store vectors in **pgvector**

---

## 💬 Ask Questions

Once documents are uploaded, ask questions like:

```
Explain Support Vector Machines
What is Gradient Descent?
Summarize Chapter 5
```

The assistant will retrieve relevant document chunks and generate answers.

---

## 🧰 Tech Stack

* **Python**
* **FastAPI**
* **Streamlit**
* **LangChain**
* **LangGraph**
* **pgvector**
* **PostgreSQL**
* **OpenAI API**

---

## 📌 Future Improvements

* Image understanding (multimodal RAG)
* Webpage ingestion
* Streaming responses
* Docker deployment
* AWS deployment
* Hybrid search (BM25 + Vector Search)

---

## 👨‍💻 Author

**Shantveer Kesti**

---


