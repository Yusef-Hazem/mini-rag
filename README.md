# Mini-RAG Framework 
## 

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?logo=fastapi)
![MongoDB](https://img.shields.io/badge/MongoDB-Metadata-47A248?logo=mongodb)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector_DB-DC244C)
![OpenAI](https://img.shields.io/badge/OpenAI-Supported-black)
![Cohere](https://img.shields.io/badge/Cohere-Supported-orange)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker)

*A modular Retrieval-Augmented Generation (RAG) backend built with FastAPI that supports multiple LLM providers, semantic search, document management, and pluggable vector databases.*

</div>

---

# Overview

Mini-RAG is a lightweight and extensible Retrieval-Augmented Generation (RAG) backend designed for building AI-powered applications that answer questions over private documents.

Instead of tightly coupling the application to a single Large Language Model or Vector Database, the project follows a provider-based architecture that allows developers to easily switch between different AI providers without changing the business logic.

The system supports uploading documents, processing them into semantic chunks, generating embeddings, storing vectors inside Qdrant, retrieving relevant context, and generating grounded responses using multiple LLM providers.

The project was designed using clean software engineering principles including Factory Pattern, Interface-based Design, Dependency Abstraction, and a modular MVC-inspired architecture.

---

# Features

## AI Features

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Document Chunking
- Embedding Generation
- Context Retrieval
- Prompt Construction
- Multi-language Prompt Templates
- English & Arabic Prompt Support

---

## LLM Providers

Currently supported providers:

- OpenAI
- Cohere

The architecture allows adding additional providers with minimal changes.

---

## Vector Database

Current implementation:

- Qdrant

The vector database layer is fully abstracted, allowing future support for:

- Pinecone
- Milvus
- ChromaDB
- Weaviate

---

## Database

MongoDB is used for:

- Project metadata
- Document metadata
- Chunk information
- Asset management

---

## REST API

The backend exposes REST endpoints for:

- Project management
- Document upload
- Data processing
- LLM testing
- Question answering

---

# System Architecture

```
                    Client
                       │
               HTTP REST API
                       │
               FastAPI Application
                       │
       ┌───────────────┼────────────────┐
       │               │                │
 Controllers      Data Layer      AI Services
       │               │                │
       │               │                │
 MongoDB         Vector Database    LLM Factory
       │               │                │
       │            Qdrant        ┌─────┴────────┐
       │                          │              │
       │                      OpenAI        Cohere
       │
 Project Metadata
```

---

# Retrieval Pipeline

```
Document Upload
       │
       ▼
Text Extraction
       │
       ▼
Chunking
       │
       ▼
Embedding Generation
       │
       ▼
Store Embeddings in Qdrant
       │
       ▼
─────────────────────────────────────
User Question
       │
       ▼
Generate Query Embedding
       │
       ▼
Similarity Search
       │
       ▼
Retrieve Relevant Chunks
       │
       ▼
Construct Prompt
       │
       ▼
LLM
       │
       ▼
Generated Answer
```

---

# Project Structure

```
src/

├── controllers/
│   ├── DataController.py
│   ├── NLPController.py
│   ├── ProcessController.py
│   └── ProjectController.py
│
├── routes/
│   ├── base.py
│   ├── data.py
│   └── check_model.py
│
├── stores/
│   ├── llm/
│   │     ├── providers/
│   │     ├── LLMProviderFactory.py
│   │     └── LLMInterface.py
│   │
│   └── vector_db/
│         ├── providers/
│         ├── VectorProviderFactory.py
│         └── VectorInterface.py
│
├── models/
│
├── helpers/
│
├── assets/
│
└── main.py
```

---

# Design Principles

The project follows several software engineering principles to improve maintainability and extensibility.

## Factory Pattern

The Factory Pattern is used to dynamically create AI providers.

```python
provider = llm_factory.create("openai")
```

This allows switching providers without changing application logic.

---

## Provider Pattern

Each LLM implements the same interface.

```
LLMInterface
      │
      ├── OpenAIProvider
      ├── CohereProvider
      └── Future Providers
```

---

## Dependency Abstraction

Controllers never communicate directly with OpenAI or Cohere.

Instead they communicate with

```
LLMInterface
```

making the system provider-independent.

---

## Modular Components

The project separates:

- API
- Controllers
- Models
- Configuration
- Providers
- Vector Storage
- Templates

This makes every component independently replaceable.

---

# Supported AI Providers

| Provider | Generation | Embeddings |
|----------|------------|------------|
| OpenAI | ✓ | ✓ |
| Cohere | ✓ | ✓ |

Adding another provider only requires implementing the `LLMInterface`.

---

# Technologies

| Category | Technology |
|-----------|------------|
| Backend | FastAPI |
| Language | Python |
| Database | MongoDB |
| Vector Store | Qdrant |
| AI | OpenAI |
| AI | Cohere |
| Docker | Docker Compose |
| Validation | Pydantic |
| Async Database | Motor |

---

# Configuration

Configuration is managed using environment variables.

Example:

```env
PROJECT_NAME=Mini-RAG

PROJECT_VERSION=1.0

MONGODB_URL=

MONGODB_DATABASE=

GENERATION_BACKEND=openai

EMBEDDING_BACKEND=openai

OPENAI_API_KEY=

OPENAI_API_URL=

COHERE_API_KEY=

GENERATION_MODEL_ID=

EMBEDDING_MODEL_ID=

EMBEDDING_MODEL_SIZE=
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/mini-rag.git

cd mini-rag
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run MongoDB and Qdrant

```bash
docker compose up -d
```

Run the API

```bash
uvicorn main:app --reload
```

---

# API

The application provides endpoints for

- Upload documents
- Create projects
- Manage assets
- Process files
- Generate embeddings
- Semantic retrieval
- LLM testing

---

# Extending the Project

## Adding a New LLM

1. Create a new provider inside

```
stores/llm/providers/
```

2. Implement `LLMInterface`

3. Register it inside

```
LLMProviderFactory.py
```

No controller changes are required.

---

## Adding a New Vector Database

Implement

```
VectorInterface
```

Then register it inside

```
VectorProviderFactory.py
```

---

# Future Improvements

- Hybrid Search (BM25 + Dense Retrieval)
- Streaming Responses
- Authentication
- Conversation Memory
- Multi-document Search
- Metadata Filtering
- PDF OCR Support
- Citation Generation
- Re-ranking Models
- LangSmith Observability

---

# Why This Project?

Most RAG examples tightly couple the retrieval pipeline to a single AI provider.

Mini-RAG separates the AI providers, vector database, storage layer, and application logic into independent modules, making it easier to maintain, extend, and deploy in production environments.

The architecture demonstrates software engineering practices applied to modern AI systems rather than building a single-purpose chatbot.

## Acknowledgments

This project was developed as part of my learning journey in Retrieval-Augmented Generation (RAG) and AI backend engineering. The overall architecture and implementation were inspired by the excellent **Mini-RAG** educational playlist created by **Abu Bakr Soliman**.

The project is my own implementation, built by following the concepts, software engineering practices, and architectural patterns presented throughout the series, while applying and extending them through hands-on development.

Special thanks to Abu Bakr Soliman for creating one of the most comprehensive Arabic resources on building production-oriented RAG systems.

📺 Playlist:
https://www.youtube.com/playlist?list=PLvLvlVqNQGHCUR2p0b8a0QpVjDUg50wQj
