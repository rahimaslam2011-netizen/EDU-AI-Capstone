# EDU AI: Multi-Agent Platform
An asynchronous parallel multi-agent system for global education, built for the Kaggle AI Agents Intensive.

## Features
- **Concurrent Agent Personas:** Expert Examiner, MCQ Designer, and Concept Lecturer.
- **Fluff-Free Logic:** Strict system instructions to eliminate chatbot bloat.
- **Resilient Architecture:** Decoupled FastAPI backend and HTML5 frontend.

## Setup
1. Open a file named `api_keys.txt` in the root directory.
2. Add your keys:
   GEMINI=your_key
   CLAUDE=your_key
   GPT=your_key
3. Run the backend: `python main.py`
4. Open `index.html` in your browser.
