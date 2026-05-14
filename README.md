# AI Legal Document Assistant

A RAG-based (Retrieval-Augmented Generation) application that extracts, classifies, and summarizes legal documents using local LLMs.

### Features
- **Local AI:** Uses Ollama (Mistral) for 100% data privacy.
- **RAG Architecture:** Semantic search via FAISS and HuggingFace Embeddings.
- **Full-Stack:** Built with Flask and Bootstrap.

### Tech Stack
- Python, Flask
- LangChain, FAISS
- Ollama (Mistral 7B)
- HuggingFace (all-MiniLM-L6-v2)

### Installation
1. Install Ollama and run `ollama pull mistral`.
2. Clone this repo.
3. Install requirements: `pip install -r requirements.txt`.
4. Run `python app.py`.