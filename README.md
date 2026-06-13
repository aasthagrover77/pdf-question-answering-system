# 📄 Multi-PDF Question Answering System

## Overview

A Retrieval-Augmented Generation (RAG) application that allows users to upload one or more PDF documents and ask questions in natural language.

The system extracts text from PDFs, creates semantic embeddings, stores them in a FAISS vector database, retrieves relevant document chunks, and generates context-aware answers using Google Gemini.

---

## Features

* Upload multiple PDF documents
* Ask questions in natural language
* Semantic search using vector embeddings
* FAISS vector database for fast retrieval
* Google Gemini powered answer generation
* PDF name and page number citations
* Conversational chat interface
* Source chunk preview

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### AI / NLP

* LangChain
* Google Gemini
* HuggingFace Embeddings

### Vector Database

* FAISS

### PDF Processing

* PyPDF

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

Gemini LLM

↓

Answer Generation

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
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

## Future Improvements

* Chat history export
* Local LLM fallback
* OCR support for scanned PDFs
* Hybrid search (keyword + semantic)
* Cloud deployment



