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

## Project Features
- Extracts text from PDF documents.
- Splits documents into smaller chunks.
- Generates vector embeddings.
- Stores and searches embeddings using FAISS.
- Retrieves relevant document chunks.
- Generates answers using Groq LLM.
- Returns source PDF names and page numbers.

## Project Structure

```text
Basic-RAG/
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
├── .env
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Basic-RAG
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project folder and add your authorized Groq API configuration:

```text
GROQ_API_KEY=YOUR_API_KEY
GROQ_MODEL=openai/gpt-oss-20b
```

Never upload your actual API key to GitHub.

## Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API status |
| POST | `/retrieve` | Retrieves relevant PDF chunks |
| POST | `/query` | Generates answers using retrieved context |

## Example Request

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

## Author
Basic RAG Project – Practical RAG Implementation
