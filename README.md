# Enterprise RAG System with Guardrails

## Project Overview

This project implements an Enterprise-Grade Retrieval-Augmented Generation (RAG) system that enables users to query large collections of documents using natural language. The system retrieves relevant information from indexed documents and generates context-aware responses using Google's Gemini Large Language Model.

The application incorporates document ingestion, vector embeddings, semantic search, guardrails, fallback mechanisms, and a user-friendly Streamlit interface.

---

## Objectives

* Build a scalable Retrieval-Augmented Generation (RAG) pipeline.
* Support ingestion of large PDF document collections.
* Implement semantic search using vector embeddings.
* Generate grounded answers using Gemini LLM.
* Apply security guardrails to prevent unsafe inputs and outputs.
* Provide fallback retrieval when the LLM service is unavailable.
* Deliver an interactive web-based interface.

---

## Features

### Document Ingestion

* PDF document loading
* Text extraction
* Document chunking
* Embedding generation
* Vector storage using ChromaDB

### Retrieval System

* Semantic similarity search
* Top-K document retrieval
* Context construction

### Large Language Model Integration

* Google Gemini API integration
* Context-aware answer generation
* Prompt engineering

### Guardrails

* Input validation
* Output validation
* Context sufficiency checks
* Security policy enforcement

### Fallback Mechanism

When Gemini API is unavailable:

* Retrieved documents are displayed
* System remains functional
* No complete service interruption

### User Interface

* Streamlit-based web application
* Natural language querying
* Interactive response display

---

## Project Architecture

User Query

↓

Input Guardrails

↓

Retriever (ChromaDB)

↓

Top-K Relevant Chunks

↓

Prompt Construction

↓

Gemini LLM

↓

Output Guardrails

↓

Final Response

↓

Fallback Response (if Gemini unavailable)

---

## Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### Vector Database

* ChromaDB

### Embedding Model

* Google Gemini Embeddings

### LLM

* Gemini 2.5 Flash

### PDF Processing

* PyMuPDF / PyPDF

### Environment Management

* Python Virtual Environment
* dotenv

---

## Project Structure

enterprise-rag/

├── app.py

├── rag_test.py

├── run_ingest.py

├── guardrails.py

├── .env

├── data/

│ └── policies/

├── database/

│ └── chroma_db/

├── modules/

│ ├── ingest.py

│ ├── retriever.py

│ ├── llm.py

│ ├── pdf_loader.py

│ └── chunker.py

└── README.md

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd enterprise-rag
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

## Running Document Ingestion

Place PDF files inside:

```text
data/policies/
```

Run ingestion:

```bash
python run_ingest.py
```

This process:

* Extracts text
* Splits content into chunks
* Generates embeddings
* Stores vectors in ChromaDB

---

## Running the RAG System

Command-line version:

```bash
python rag_test.py
```

---

## Running the Web Application

```bash
python -m streamlit run app.py
```

Application URL:

```text
http://localhost:8501
```

---

## Guardrails Implemented

### Input Guardrails

* Prompt injection detection
* Malicious query filtering
* Invalid query rejection

### Output Guardrails

* Empty retrieval detection
* Context sufficiency validation
* Hallucination reduction

---

## Fallback Strategy

If Gemini API is unavailable:

1. Retrieve relevant documents.
2. Display retrieved evidence.
3. Notify user of AI service interruption.
4. Continue retrieval functionality.

---

## Testing

The system was tested using:

* Large PDF document collections
* Economic reports
* Annual reports
* Policy documents
* Multi-document retrieval scenarios

---

## Future Enhancements

* Page-level citations
* Hybrid search (BM25 + Vector Search)
* Multi-user authentication
* Conversation memory
* Advanced reranking
* Cloud deployment on AWS
* Monitoring and analytics dashboard

---

## Conclusion

This project demonstrates the implementation of an Enterprise Retrieval-Augmented Generation (RAG) architecture capable of handling large document repositories. By combining vector search, Gemini LLM, guardrails, and fallback mechanisms, the system provides reliable and secure document-based question answering suitable for enterprise environments.

VIDEO PRESENTATION LINK:
https://drive.google.com/file/d/1l2kgQp4H4b_EecVPCLChPIYGi4xumGGr/view?usp=drivesdk
