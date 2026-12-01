# Basic RAG System

## Project Overview

This project implements a Basic Retrieval-Augmented Generation (RAG) system that answers user questions using information extracted from PDF documents.

It uses Sentence Transformers to generate embeddings, FAISS for semantic search, and Groq API for AI-powered answer generation.

## Technologies Used

- Python
- FastAPI
- Sentence Transformers
- FAISS
- Groq API
- PyPDF
- NumPy
- python-dotenv
- Uvicorn

## Project Features

- Extracts text from PDF documents.
- Splits documents into smaller chunks.
- Generates vector embeddings.
- Stores and searches embeddings using FAISS.
- Retrieves relevant document chunks.
- Generates answers using Groq LLM.
- Returns source PDF names and page numbers.
- Provides REST API endpoints using FastAPI.
- Supports interactive API testing through Swagger UI.

## Project Structure

```text
Basic-RAG-System/
│
├── documents/
│   ├── AI Introduction.pdf
│   ├── Deep Learning.pdf
│   └── Machine Learning.pdf
│
├── vectorstore/
│   ├── index.faiss
│   └── metadata.json
│
├── main.py
├── chunking.py
├── create_vectorstore.py
├── search.py
├── test_pdf.py
├── test_groq.py
├── chunks.json
├── requirements.txt
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AlishbaNoman/Basic-RAG-System.git
cd Basic-RAG-System
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root directory and add your Groq API configuration:

```text
GROQ_API_KEY=YOUR_API_KEY
GROQ_MODEL=openai/gpt-oss-20b
```

Replace `YOUR_API_KEY` with your own Groq API key.

Never upload your actual `.env` file or API key to GitHub.

## Run the Application

Start the FastAPI server from the project root:

```bash
uvicorn main:app --reload
```

The API server will run locally at:

```text
http://127.0.0.1:8000
```

## Swagger UI Documentation

Open the following URL in your browser to explore and test the API:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API status |
| POST | `/retrieve` | Retrieves relevant PDF chunks |
| POST | `/query` | Generates answers using retrieved context |

## Example API Request

```json
{
  "question": "What is Artificial Intelligence?",
  "top_k": 3
}
```

## Expected Output

The system returns:

- User question
- AI-generated answer
- Source PDF names
- Relevant page numbers
- Similarity scores

## Security

- API credentials are stored in environment variables.
- The `.env` file is excluded from GitHub using `.gitignore`.
- Users must configure their own Groq API key before running the application.

## Author

Basic RAG Project – Practical RAG Implementation.