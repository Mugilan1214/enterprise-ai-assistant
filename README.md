# Enterprise AI Knowledge Assistant

A containerized Generative AI application that enables users to query enterprise documents using natural language through Retrieval-Augmented Generation (RAG).

## Features

- PDF document extraction and chunking
- Semantic search using Sentence Transformers
- Persistent vector storage using ChromaDB
- Context-grounded answers using Google Gemini
- Similarity threshold-based retrieval
- Source page references
- Fallback responses for unsupported questions
- REST API using FastAPI
- Interactive chatbot using Streamlit
- Automated evaluation
- Containerized execution using Docker Compose

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| LLM | Gemini 3.5 Flash Lite |
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | ChromaDB |
| PDF processing | PyMuPDF |
| Backend | FastAPI |
| Frontend | Streamlit |
| Containerization | Docker and Docker Compose |

## Architecture

User → Streamlit → FastAPI → RAG Engine → Semantic Retrieval → ChromaDB → Retrieved Context → Gemini → Response

## Project Structure

- `chunking.py` — PDF extraction and document chunking
- `ingestion.py` — Embedding generation and vector database ingestion
- `vector_store.py` — Semantic retrieval
- `rag_engine.py` — Context construction and LLM integration
- `api.py` — REST API endpoints
- `app.py` — Streamlit user interface
- `evaluation.py` — Automated evaluation
- `Dockerfile` — Container image configuration
- `docker-compose.yml` — Multi-container orchestration
- `documents/` — Sample knowledge base

## Getting Started

### Prerequisites

- Docker Desktop
- Docker Compose
- Google Gemini API key

### Configuration

Create a `.env` file using `.env.example` as a template and configure your Gemini API key.

### Run the Application

`docker compose up --build -d`

### Access the Application

- Streamlit: http://localhost:8501
- API documentation: http://localhost:8000/docs

### Stop the Application

`docker compose down`

## Evaluation Results

| Metric | Result |
|---|---|
| Local evaluation | 6/6 tests passed |
| Docker end-to-end evaluation | 4/4 tests passed |
| Average local evaluation latency | 0.48 seconds |
| Unsupported question rejection | 2/2 local test cases |

These results are based on a small sample employee handbook and do not represent general production accuracy.

## Future Enhancements

- Multi-document ingestion
- Hybrid search and reranking
- Conversational memory
- Authentication and authorization
- Comprehensive RAG evaluation
- Cloud deployment and CI/CD

## Author

Mugilan Gnanasambantham