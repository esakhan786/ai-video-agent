# AI Video Agent

AI-powered Video Understanding Assistant built using Streamlit, LangChain, RAG, and Mistral AI.

This project processes YouTube videos or local audio/video files, converts audio into chunks, generates embeddings, stores vectors in ChromaDB, and allows users to ask questions from video content using LLMs.

---

# Features

* YouTube Audio Downloading
* Audio Processing with FFmpeg
* WAV Conversion
* Audio Chunking
* Speech Transcription
* Video Summarization
* RAG-based Question Answering
* ChromaDB Vector Storage
* Streamlit User Interface
* Local File Support

---

# Tech Stack

## Frontend

* Streamlit

## Backend

* Python
* LangChain

## AI / LLM

* Mistral AI
* Sentence Transformers

## Audio Processing

* yt-dlp
* pydub
* FFmpeg

## Vector Database

* ChromaDB

---

# Project Structure

```bash
VEDIO AGENT/
│
├── core/
│   ├── extractor.py
│   ├── rag_engine.py
│   ├── summarizer.py
│   ├── transcriber.py
│   └── vector_store.py
│
├── utils/
│   └── audio_processor.py
│
├── downloads/
├── vector_db/
│
├── app.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-video-agent.git
cd ai-video-agent
```

---

# Create Virtual Environment

```bash
python -m venv .venv
```

---

# Activate Environment

## Windows

```bash
.\.venv\Scripts\activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env` file:

```env
MISTRAL_API_KEY=your_api_key_here
```

---

# Run Application

```bash
streamlit run app.py
```

---

# Future Improvements

* Multi-language transcription
* Real-time meeting assistant
* Speaker diarization
* AI-generated timestamps
* Video highlights generation
* PDF export for summaries

---

# Author

## Esa Khan

BS Computer Science
COMSATS University Abbottabad
AI / ML Engineer
