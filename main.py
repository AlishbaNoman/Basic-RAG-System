
import os
import json
import faiss
import numpy as np

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

# Initialize FastAPI
app = FastAPI(
    title="Basic RAG API",
    description="PDF-based Retrieval Augmented Generation System",
    version="1.0"
)

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS index
index = faiss.read_index("vectorstore/index.faiss")

# Load metadata
with open(
    "vectorstore/metadata.json",
    "r",
    encoding="utf-8"
) as file:
    metadata = json.load(file)


# Request model
class QueryRequest(BaseModel):
    question: str
    top_k: int = 3


# Retrieve relevant documents
def get_relevant_documents(question, top_k=3):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).astype("float32")

    top_k = min(top_k, index.ntotal)

    scores, indices = index.search(query_embedding, top_k)

    results = []

    for rank, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        results.append({
            "rank": rank + 1,
            "similarity_score": float(scores[0][rank]),
            "source": metadata[idx]["source"],
            "page": metadata[idx]["page"],
            "text": metadata[idx]["text"]
        })

    return results


# Health endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "Basic RAG API is running!"
    }


# Retrieval endpoint
@app.post("/retrieve")
def retrieve_documents(request: QueryRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    results = get_relevant_documents(
        question,
        request.top_k
    )

    return {
        "question": question,
        "total_results": len(results),
        "retrieved_documents": results
    }


# RAG Question Answering endpoint
@app.post("/query")
def answer_question(request: QueryRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    if not GROQ_API_KEY or not GROQ_MODEL:
        raise HTTPException(
            status_code=500,
            detail="Groq API configuration missing in .env"
        )

    try:
        # Step 1: Retrieve relevant PDF chunks
        results = get_relevant_documents(
            question,
            request.top_k
        )

        if not results:
            raise HTTPException(
                status_code=404,
                detail="No relevant documents found"
            )

        # Step 2: Prepare context
        context = ""

        for item in results:
            context += (
                f"\nSource: {item['source']}"
                f"\nPage: {item['page']}"
                f"\nContent: {item['text']}\n"
            )

        # Step 3: Connect to Groq
        client = Groq(api_key=GROQ_API_KEY)

        # Step 4: Generate answer
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful AI assistant. "
                        "Answer the user's question using only "
                        "the provided document context. "
                        "If the context does not contain the answer, "
                        "clearly say that the information is not "
                        "available in the provided documents."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Document Context:\n{context}\n\n"
                        f"Question: {question}"
                    )
                }
            ],
            temperature=0.3
        )

        answer = response.choices[0].message.content

        return {
            "question": question,
            "answer": answer,
            "sources": [
                {
                    "source": item["source"],
                    "page": item["page"],
                    "similarity_score": item["similarity_score"]
                }
                for item in results
            ]
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"RAG generation error: {str(e)}"
        )
