# 📚 AI Knowledge Base Support Agent

An AI-powered customer support assistant built using **Retrieval-Augmented Generation (RAG)**. The application retrieves relevant information from a knowledge base and uses **Claude AI** to generate accurate, context-aware responses to user queries.

---

## 🚀 Features

- 📚 Retrieval-Augmented Generation (RAG)
- 🤖 AI-powered question answering using Claude AI
- 🔎 Semantic search over a knowledge base
- 💬 Natural language interaction
- ⚡ Fast and responsive Streamlit interface
- 🔒 Secure API key management using `.env`

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Anthropic Claude API
- LangChain
- ChromaDB
- LangChain Community
- LangChain Chroma
- Sentence Transformers
- PyPDF
- python-dotenv

---

## 📂 Project Structure

```text
AI-Knowledge-Based-Support-Agent/
│
├── assets/
│   ├── home.jpg
│   └── ai-response.jpg
│
├── src/
│   ├── rag_agent.py
│   └── streamlit_rag_ui.py
│
├── .gitignore
├── LICENSE
├── requirements.txt
├── README.md
└── .env (not included)
```

---

## 📸 Screenshots

### 🏠 Home Page

![Home](assets/home.JPG)

---

### 🤖 AI Response

![AI Response](assets/ai-response.JPG)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/maliharana607-debug/AI-Knowledge-based-Support-Agent.git
```

Move into the project directory:

```bash
cd AI-Knowledge-based-Support-Agent
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Anthropic API key:

```env
ANTHROPIC_API_KEY=YOUR_ANTHROPIC_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run src/streamlit_rag_ui.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

## 🧠 How It Works

1. Documents are processed and converted into vector embeddings.
2. User questions are converted into embeddings.
3. ChromaDB retrieves the most relevant information.
4. Claude AI generates a context-aware response using the retrieved knowledge.

---

## 🔮 Future Improvements

- Support multiple document formats
- Upload custom knowledge bases
- Conversation memory
- Source citation for every answer
- Multi-user support
- Deploy as a cloud application

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Maliha Rana**

If you found this project useful, consider giving it a ⭐ on GitHub.