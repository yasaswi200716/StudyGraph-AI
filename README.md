# StudyGraph AI

An AI-powered personalized learning assistant that transforms PDFs into structured learning paths.

## Features
- PDF Question Answering (RAG)
- Topic Extraction
- Knowledge Graph Generation
- Study Roadmap Generation
- Prerequisite Analysis
- Difficulty Estimation
- Semester Planning

## Tech Stack
- Python
- Streamlit
- Sentence Transformers
- FAISS
- Google Gemini API
- NetworkX
- PyVis

## Project Architecture

PDF
↓
Embeddings
↓
Vector Database
↓
Knowledge Graph
↓
Roadmap Generation
↓
Study Planning

## Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```