# LaVie: Agentic RAG Pipeline with LangGraph

A modular and robust Retrieval-Augmented Generation (RAG) pipeline built with **LangGraph** and **Google Gemini**. This project demonstrates an agentic workflow that includes query rephrasing, document relevance grading, response validation, and a retry mechanism to ensure high-quality outputs.

## 🚀 Overview

This Project is designed to handle large-scale text data by splitting it into manageable chunks, storing them in a **ChromaDB** vector store, and using a state-machine approach to process user queries. By utilizing **Gemini-3.1-Flash-Lite** and **Gemini-Embedding-001**, the system maintains high performance while respecting API rate limits through intelligent batching.

## 🏗️ Project Architecture

The pipeline follows a sophisticated graph-based logic to ensure the reliability of the generated answers:

1.  **Rephrase**: Transforms the user query into a standalone, search-optimized question.
2.  **Retrieve**: Fetches relevant context from the ChromaDB vector store.
3.  **Grade**: An LLM-based evaluator checks if the retrieved documents are actually relevant.
4.  **Generate**: Produces an answer based *only* on the provided context.
5.  **Validate**: A quality control step checks for hallucinations or off-topic responses.
6.  **Retry/Refuse**: If the quality is low, the system retries up to 5 times or politely refuses if no information is found.

### Workflow Visualization
![RAG Graph Workflow](./results/Graph.png)

## 📁 Project Structure

```text
.
├── data/               # Source text files and persistent ChromaDB storage
├── results/            # Visualizations (Graph.png)
├── src/                # Core logic
│   ├── model.py        # LLM and Embedding model configurations
│   ├── data.py         # Data ingestion and vector store management
│   ├── graph.py        # LangGraph state machine and node definitions
│   └── prompts.py      # Centralized prompt templates
│   └── main.py         # The main file for testing
└── requirements.txt    # Project dependencies 
```

## 📝 Note
This project was developed as part of a Computer Science curriculum, focusing on modularity, robust prompt engineering, and agentic design patterns. It serves as a foundation for further explorations into long-term memory and mathematical visualizations in AI.