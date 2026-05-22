# LitReview LangGraph RAG System

## Overview

This is a **multi-step LangGraph-based literature review agent**:

planner → retriever → synthesizer → critic → finalizer

It performs structured reasoning over academic text chunks and produces a refined literature review.

## Important Note

This system is designed to work well with **Zotero-based academic libraries**, where papers are:
- exported as PDFs
- chunked into text
- embedded into a vector store (optional upgrade)

You can easily adapt the retriever node to connect to Zotero, ChromaDB, FAISS, or any document corpus.

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Pipeline

START → planner → retriever → synthesizer → critic → finalizer → END

## Upgrade Path

- Replace retriever with vector DB (Chroma / FAISS)
- Add Zotero API ingestion
- Add citation tracking per chunk
- Add multi-hop retrieval + graph reasoning
