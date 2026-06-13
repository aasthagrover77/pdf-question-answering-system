# 📄 Multi-PDF Question Answering System

## 🚀 Live Demo

https://pdf-question-answering-system-777.streamlit.app/

---

## Overview

A Retrieval-Augmented Generation (RAG) application that allows users to upload one or more PDF documents and ask questions in natural language.

The system extracts text from PDFs, generates semantic embeddings, stores them in a FAISS vector database, retrieves the most relevant document chunks, and uses Google Gemini to generate context-aware answers.

---

## Features

* Upload one or multiple PDF documents
* Ask questions in natural language
* Semantic search using vector embeddings
* FAISS vector database for fast retrieval
* Google Gemini powered answer generation
* PDF name and page number citations
* Conversational chat interface
* Source chunk preview
* Multi-document support

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI / NLP

* LangChain
* Google Gemini
* Sentence Transformers

### Vector Database

* FAISS

### PDF Processing

* PyPDF

---

## Deployment

The application is deployed on Streamlit Cloud:

https://pdf-question-answering-system-777.streamlit.app/

---

## System Architecture

PDF Upload

↓

Text Extraction

↓

Document Chunking

↓

Embeddings Generation

↓

FAISS Vector Store

↓

Similarity Search

↓

Google Gemini

↓

Answer Generation

---

## Installation

### Clone Repository

```bash
git clone https://github.com/aasthagrover77/pdf-question-answering-system.git
cd pdf-question-answering-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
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

### Run Application

```bash
streamlit run app.py
```

---

## Project Workflow

1. Upload one or more PDF documents.
2. Extract text from uploaded PDFs.
3. Split text into manageable chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in a FAISS vector database.
6. Retrieve the most relevant chunks for a query.
7. Generate answers using Google Gemini.
8. Display answers with source citations.

---

## Future Improvements

* OCR support for scanned PDFs
* Chat history export
* Hybrid search (keyword + semantic search)
* Local LLM fallback
* PDF summarization mode
* Document comparison across multiple PDFs

---

## Author

**Aastha Grover**



