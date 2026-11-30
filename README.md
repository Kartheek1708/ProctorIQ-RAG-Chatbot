# ProctorIQ — RAG-Based Exam Support Chatbot

An AI-powered exam support chatbot that helps students troubleshoot technical issues during online examinations. It retrieves relevant information from a curated knowledge base and generates contextual answers with source references using Retrieval-Augmented Generation (RAG).

## Overview

During online examinations, students may face technical issues such as secure browser installation problems, login failures, network interruptions, camera or microphone errors, and exam status-related queries.

ProctorIQ provides a conversational interface where students can ask questions and receive relevant answers based on exam support documentation, reducing the need to manually search through multiple support guides.

## Features

- **Retrieval-Augmented Generation (RAG):** Generates answers grounded in relevant knowledge-base documents.
- **Hybrid Retrieval:** Combines semantic search and keyword-based retrieval to improve document relevance.
- **FAISS Vector Search:** Retrieves semantically similar document chunks using vector embeddings.
- **BM25 Retrieval:** Finds relevant information based on keyword matching.
- **Reciprocal Rank Fusion (RRF):** Combines rankings from multiple retrieval methods.
- **Query Enhancement:** Improves retrieval by enhancing the original user query.
- **Reranking:** Reorders retrieved results based on relevance.
- **Source Citations:** Provides source-document references to support generated answers.
- **LLM Integration:** Uses Groq-powered language models for response generation.
- **Interactive Chat Interface:** React-based frontend for asking exam-related questions.

## Architecture

```text
             User Question
                  |
                  v
          React Chat Interface
                  |
                  v
            FastAPI Backend
                  |
                  v
          RAG Pipeline
                  |
          Query Processing
                  |
                  v
        Hybrid Retrieval System
          /             \
         v               v
    FAISS Search     BM25 Search
         \               /
          v             v
        Reciprocal Rank Fusion
                  |
                  v
             Reranking
                  |
                  v
       Relevant Context Retrieval
                  |
                  v
             Groq LLM
                  |
                  v
       Contextual Answer + Sources
                  |
                  v
           React Chat Interface
```

## How It Works

1. **Document Loading:** Exam support documents are loaded from the knowledge base.
2. **Chunking:** Documents are split into smaller chunks to make retrieval more effective.
3. **Embedding Generation:** Chunks are converted into vector representations using `all-MiniLM-L6-v2`.
4. **Vector Storage:** Embeddings are stored and indexed using FAISS.
5. **Query Processing:** The user's question is processed to improve retrieval.
6. **Hybrid Retrieval:** FAISS semantic search and BM25 keyword search retrieve relevant chunks.
7. **Rank Fusion:** Reciprocal Rank Fusion combines retrieval results.
8. **Reranking:** Retrieved chunks are reordered based on their relevance to the question.
9. **Answer Generation:** Relevant context is passed to the Groq LLM to generate a grounded answer.
10. **Source References:** The chatbot returns the answer along with relevant source documents.

## Tech Stack

### Backend
- Python
- FastAPI
- LangChain

### Retrieval & NLP
- FAISS
- BM25
- Sentence Transformers
- HuggingFace
- Hybrid Retrieval
- Reciprocal Rank Fusion
- Reranking

### LLM
- Groq API

### Frontend
- React
- JavaScript
- REST API

## Project Structure

```text
ProctorIQ-RAG-Chatbot/
│
├── Data/
│   ├── Knowledge Base Documents
│   └── Test CSV
│
├── rag/
│   ├── loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── bm25_retriever.py
│   ├── hybrid_retriever.py
│   ├── llm.py
│   ├── pipeline.py
│   └── prompt.py
│
├── vector_db/
│   └── FAISS index files
│
├── api.py
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kartheek1708/ProctorIQ-RAG-Chatbot.git
cd ProctorIQ-RAG-Chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your own Groq API key.

**Never commit your `.env` file or expose API keys publicly.**

### 5. Run the Backend

```bash
uvicorn api:app --reload
```

Backend starts at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Example Use Cases

Students can ask questions such as:

- How do I install the secure examination browser?
- What should I do if my internet connection disconnects during an exam?
- How can I troubleshoot camera or microphone issues?
- What should I do if I cannot log in?
- How can I verify my exam submission status?

ProctorIQ retrieves relevant information from the knowledge base and generates a contextual response.

## Responsible AI

ProctorIQ is designed to provide technical examination support. It helps users troubleshoot legitimate exam-related technical issues and does not provide assistance for bypassing examination security or violating exam integrity.

## Future Improvements

- Cloud deployment of the backend and frontend
- Improved conversational memory
- Retrieval quality evaluation
- Enhanced monitoring and logging
- Improved error handling and response latency

## Author

**Karthik Reddy**

- GitHub: [Kartheek1708](https://github.com/Kartheek1708)
- Portfolio: [Personal Portfolio](https://kartheek-portfolio-peach.vercel.app/)

---

*Built as a GenAI project exploring Retrieval-Augmented Generation, hybrid retrieval, and LLM-powered technical support.*
