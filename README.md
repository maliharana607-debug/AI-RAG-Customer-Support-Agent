# 🤖 AI Knowledge Base Support Agent

An AI-powered support assistant that answers user questions using Retrieval-Augmented Generation (RAG) with a custom knowledge base.

## ✨ Features

- Retrieval-Augmented Generation (RAG)
- Semantic search
- AI-powered question answering
- Claude API integration
- Interactive Streamlit interface

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Anthropic Claude API

## 📂 Project Structure

```text
AI-Knowledge-Base-Support-Agent/
│
├── src/
│   ├── rag_agent.py
│   └── streamlit_rag_ui.py
│
├── assets/
├── README.md
├── requirements.txt
└── .gitignore
```
## 🚀 Installation

```bash
git clone https://github.com/maliharana607-debug/AI-Knowledge-Base-Support-Agent.git

cd AI-Knowledge-Base-Support-Agent

pip install -r requirements.txt

streamlit run src/streamlit_rag_ui.py
```

## 📌 Usage

1. Add your Anthropic API key to the `.env` file.
2. Run the Streamlit application.
3. Ask questions related to the knowledge base.
4. The AI retrieves relevant information and generates an accurate response.

## 🔄 Workflow

```text
User Question
      │
      ▼
Knowledge Base Search
      │
      ▼
Relevant Context Retrieved
      │
      ▼
Claude API
      │
      ▼
AI Response
```

## 🚀 Future Improvements

- Support multiple documents
- Add conversation memory
- Display source citations
- Deploy to the cloud

## 📄 License

This project is licensed under the MIT License.