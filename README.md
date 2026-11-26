# Legal AI Assistant

A local LLM-based legal document analysis system using Retrieval-Augmented Generation (RAG), with a focus on German contract, construction, and commercial law.

## Project Overview

This project aims to support automated legal document analysis by combining local Large Language Models (LLMs), semantic search, and a versioned legal knowledge base.

The system extracts individual clauses from PDF contracts, retrieves potentially relevant German legal provisions, and uses a locally running language model to generate structured legal analyses.

The project is currently under active development.

## Key Features

- PDF text extraction with OCR fallback
- Contract parsing and clause-based document chunking
- Semantic search using text embeddings and pgvector
- Local LLM inference using Qwen and Ollama
- Retrieval-Augmented Generation (RAG)
- German legal source integration through REST APIs
- Legal update detection and historical version storage
- Experimental second-stage relevance evaluation using Jev AI
- Retrieval performance evaluation
- Structured, source-based contract analysis

## System Architecture

```mermaid
flowchart TD
    A[PDF Contract] --> B[PDF Extraction / OCR]
    B --> C[Contract Parsing]
    C --> D[Clause Extraction]
    D --> E[Context-Enriched Query]
    E --> F[Embedding Generation]
    F --> G[pgvector Semantic Search]
    H[German Legal Sources API] --> I[Legal Ingestion and Versioning]
    I --> J[(PostgreSQL Legal Knowledge Base)]
    J --> G
    G --> K[Retrieved Legal Provisions]
    K --> L[Optional Jev Relevance Evaluation]
    K --> M[Prompt Construction]
    L --> M
    M --> N[Local Qwen LLM]
    N --> O[Structured Legal Analysis]
```

## Technologies

| Category | Technologies |
|---|---|
| Programming | Python |
| Large Language Models | Qwen |
| Local LLM Runtime | Ollama |
| AI Architecture | Retrieval-Augmented Generation |
| Embeddings | all-minilm |
| Database | PostgreSQL |
| Vector Search | pgvector |
| Relevance Evaluation | Jev AI |
| External Integration | REST APIs |
| Document Processing | pypdf, pdf2image |
| OCR | Tesseract, pytesseract |
| Configuration | python-dotenv |
| Version Detection | SHA-256 |

## Project Structure

```text
legal-ai/
├── database/
│   └── schema.sql
├── src/
│   └── legal_ai/
│       ├── database/
│       ├── decision/
│       ├── documents/
│       ├── legal_sources/
│       ├── llm/
│       ├── prompts/
│       └── rag/
├── tests/
│   └── evaluation/
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

## Legal Knowledge Base

The legal knowledge base currently focuses on the following German laws:

- BGB — Bürgerliches Gesetzbuch
- BauGB — Baugesetzbuch
- HGB — Handelsgesetzbuch

Legal provisions are retrieved through an external legal API, converted into vector embeddings, and stored in PostgreSQL using pgvector.

The legal update mechanism uses SHA-256 content hashing to detect textual changes and preserve previous versions of legal provisions. Retrieval currently prioritizes the latest stored version of each provision.

## Retrieval Evaluation

An initial benchmark consisting of 12 legal questions was created to evaluate semantic retrieval performance.

| Metric | Result |
|---|---:|
| Recall@1 | 50.0% |
| Recall@3 | 58.3% |
| Recall@5 | 66.7% |
| Recall@10 | 83.3% |
| Recall@20 | 83.3% |
| Recall@50 | 91.7% |
| Mean Reciprocal Rank (MRR) | 0.585 |

These results represent an initial baseline on a small evaluation dataset. Further evaluation is required to assess generalizability and legal relevance.

## Installation

### Prerequisites

- Python
- PostgreSQL with pgvector
- Ollama
- Tesseract OCR with German language support
- Poppler

The development environment currently uses Python 3.14 and PostgreSQL 18.

### Python Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Environment Configuration

```bash
cp .env.example .env
```

Configure the database credentials in the `.env` file.

A Jev API key is optional and only required for experimental Jev-based relevance evaluation.

### Local Models

```bash
ollama pull qwen3:1.7b
ollama pull all-minilm
```

Ensure that the Ollama server is running.

### Database

Create a PostgreSQL database, install the pgvector extension, and initialize the database using `database/schema.sql`.

The application database user must have the required table and sequence permissions.

The legal corpus must be ingested before performing semantic retrieval.

### Testing

```bash
python3 -m tests.test_database_connection
python3 -m tests.test_embedding_client
```

Additional integration and evaluation scripts are available in the `tests/` directory. Some require an initialized legal corpus, external API access, or locally supplied contract documents.

## Current Limitations

- Semantic similarity does not necessarily imply legal applicability.
- The local language model may generate incorrect or unsupported legal conclusions.
- Legal relevance filtering requires further evaluation.
- Legal version selection does not yet fully account for effective dates and repealed provisions.
- Contract parsing currently supports a limited range of document structures.
- The optional Jev integration requires an external API and is not fully local.
- Installation and evaluation have primarily been performed in the original development environment.

## Future Work

- Improved multilingual and legal-domain embeddings
- More accurate legal relevance filtering
- Source citation and output verification
- Expanded legal knowledge base
- Scheduled legal source synchronization
- Improved contract parsing and document classification
- FastAPI backend
- Web-based user interface
- Docker-based deployment
- Extended evaluation and benchmarking

