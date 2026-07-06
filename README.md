# 🎥 YouTube RAG Search Engine

An end-to-end **Retrieval-Augmented Generation (RAG)** application that enables users to chat with one or multiple YouTube videos using AI.

The application extracts YouTube transcripts, converts them into vector embeddings, stores them in a FAISS vector database, retrieves the most relevant transcript chunks using semantic search, and generates context-aware answers using **Groq Llama 3.3**.

---

## 🚀 Features

- 🔗 Accepts YouTube video URLs (including Shorts)
- 📜 Extracts video transcripts automatically
- 🧹 Cleans and preprocesses transcript text
- ✂️ Splits transcripts into semantic chunks
- 🧠 Generates embeddings using **BAAI/bge-small-en-v1.5**
- 📦 Stores embeddings in a **FAISS Vector Database**
- 🔍 Performs semantic similarity search
- 🤖 Generates grounded answers using **Groq Llama 3.3**
- 🌐 Interactive Flask web interface
- 🏗️ Modular backend architecture following the Single Responsibility Principle (SRP)

---

## 🏗️ Architecture

```text
                    YouTube URL
                         │
                         ▼
               Transcript Extraction
                         │
                         ▼
                 Text Preprocessing
                         │
                         ▼
                   Text Chunking
                         │
                         ▼
              Sentence Embeddings
                         │
                         ▼
                 FAISS Vector Store
                         │
────────────────────────────────────────────────
                         │
                  User Question
                         │
                         ▼
             Question Embedding
                         │
                         ▼
             FAISS Similarity Search
                         │
                         ▼
            Top Relevant Transcript Chunks
                         │
                         ▼
                 Groq Llama 3.3
                         │
                         ▼
                  AI Generated Answer
```

---

## 📂 Project Structure

```text
youtube_search_engine/

├── app.py
├── config/
├── routes/
├── services/
│   ├── transcript_service.py
│   ├── text_cleaner.py
│   ├── chunk_service.py
│   ├── embedding_service.py
│   ├── vector_store.py
│   ├── pipeline_service.py
│   ├── retrieval_service.py
│   ├── llm_service.py
│   └── question_service.py
│
├── static/
├── templates/
├── vector_store/
├── utils/
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

### Backend

- Python
- Flask

### AI / NLP

- Sentence Transformers
- BAAI/bge-small-en-v1.5
- Groq API
- Llama 3.3 70B
- LangChain Text Splitters

### Vector Database

- FAISS

### Frontend

- HTML
- CSS
- JavaScript

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/youtube-rag-search-engine.git

cd youtube-rag-search-engine
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Create `.env`

```env
SECRET_KEY=your_secret_key

GROQ_API_KEY=your_groq_api_key
```

---

### Run Application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

## 📖 How It Works

### Step 1

Paste one or more YouTube URLs.

↓

### Step 2

The system

- Extracts transcript
- Cleans text
- Creates chunks
- Generates embeddings
- Stores vectors in FAISS

↓

### Step 3

Ask a question.

↓

### Step 4

The application

- Embeds the question
- Performs semantic similarity search
- Retrieves the most relevant transcript chunks

↓

### Step 5

The retrieved context is sent to **Groq Llama 3.3**, which generates the final answer.

---

## 🎯 Example

### Input

```
What is a vector?
```

### Output

```
A vector is an ordered list of numbers that represents both magnitude and direction...
```

---


## 🔮 Future Improvements

- Conversation Memory
- Timestamp-based Answers
- Multiple Vector Stores
- Streaming Responses
- User Authentication
- Cloud Deployment
- Docker Support
- Hybrid Search (Keyword + Semantic)
- Source Chunk Citations

---

## 📈 Resume Highlights

- Developed an end-to-end Retrieval-Augmented Generation (RAG) application using Flask, FAISS, Sentence Transformers, and Groq LLM.
- Built a semantic retrieval pipeline involving transcript extraction, preprocessing, chunking, embedding generation, vector indexing, and similarity search.
- Designed a modular backend using service-oriented architecture following the Single Responsibility Principle.
- Integrated Groq Llama 3.3 to generate context-aware responses grounded in retrieved transcript chunks.

---

## 🙋 Author

**Subhrajyoti**

GitHub: https://github.com/Kolejking

LinkedIn: *(Add your LinkedIn profile)*

---

## ⭐ If you found this project useful

Please consider giving the repository a ⭐.
