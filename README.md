# Text-to-UML Generator

AI-powered UML diagram generator using:

- React
- FastAPI
- Gemini AI
- Mermaid.js

## Features

- Generate UML diagrams from natural language
- Supports:
  - Component Diagrams
  - Class Diagrams
  - Sequence Diagrams
  - Activity Diagrams
  - State Diagrams
  - Use Case Diagrams

## Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install fastapi uvicorn python-dotenv google-genai
uvicorn main:app --reload
```

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## Example Prompt

Design a compliance monitoring platform that ingests SEBI circulars, performs gap analysis, impact assessment and generates reports.