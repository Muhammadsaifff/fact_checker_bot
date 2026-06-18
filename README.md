# FactGPT - Real-Time Fact Checking Chatbot

![FactGPT Banner](https://img.shields.io/badge/NLP-Fact%20Checking-blue)
![Python](https://img.shields.io/badge/Python-3.9%2B-green)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![Ollama](https://img.shields.io/badge/Ollama-Llama3-orange)

## 📌 Overview

**FactGPT** is an AI-powered fact-checking chatbot that verifies claims in real-time. It retrieves evidence from the web using DuckDuckGo and analyzes it using a local Llama 3 model via Ollama. The system returns:

- ✅ **Verdict** (Supported / Contradicted / Insufficient Evidence)
- 📊 **Confidence Score** (0-100%)
- 📝 **Evidence Summary** with sources
- 🔗 **Source URLs** for transparency

## 🚀 Features

- 🔍 **Real-time web search** – DuckDuckGo integration
- 🤖 **Local LLM** – No API costs, complete privacy
- ⚡ **Optimized for speed** – Caching, snippet truncation, limited queries
- 💬 **Chat interface** – Streamlit-based UI
- 🎨 **Visual verdict badges** – Color-coded results
- 💾 **Search caching** – Reduces duplicate searches (1-hour TTL)

## 🏗️ Architecture
```text
User Input → Query Generation → Web Search → Evidence Extraction
→ LLM Analysis → Verdict + Confidence → Display Response
```
## 📋 Prerequisites

- Python 3.9 or higher
- Ollama installed locally
- Internet connection (for web search)

## 🛠️ Installation

### 1. Clone or create project directory

```bash
mkdir factgpt
cd factgpt
```
### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Install Ollama
Linux/macOS:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```
Windows: Download from ollama.com

### 5. Pull Llama 3 model
```bash
ollama pull llama3:8b
```
### 6. Start Ollama server
```bash
ollama serve
```

### 7. Run FactGPT
```bash
streamlit run app_streamlit.py
```

## 📁 Project Structure
```text
factgpt/
│
├── app_streamlit.py          # Main UI (Streamlit)
├── config.py                 # Configuration & environment variables
├── fact_checker.py           # LLM inference & prompt engineering
├── web_searcher.py           # DuckDuckGo search & caching
├── utils.py                  # Helper functions
├── requirements.txt          # Dependencies
├── README.md                 # Project documentation
│
└── search_cache.json         # Auto-generated cache file
```

## 🔧 Configuration
Environment variables (optional):

Variable	Default	Description
OLLAMA_API_URL	http://127.0.0.1:11434/api/generate	Ollama endpoint
OLLAMA_MODEL	llama3:8b	Model to use
OLLAMA_TEMPERATURE	0.2	Response randomness
SEARCH_RESULTS_PER_QUERY	5	Results per search
SEARCH_CACHE_TTL	3600	Cache duration (seconds)
Example:

```bash
export OLLAMA_MODEL="llama3:8b"
export SEARCH_RESULTS_PER_QUERY="3"
```
## 💡 Usage Guide

Launch the app – streamlit run app_streamlit.py

Enter a claim – Type any statement in the chat input

Wait for analysis – System searches web and processes evidence

View results – Colored verdict badge + confidence + sources

New verification – Click "New Verification" in sidebar

### Example Queries
Claim	Expected Verdict

"Earth revolves around the Sun"	✅ Supported

"Humans only use 10% of their brain"	❌ Contradicted

"Unicorns exist in Scotland"	⚠️ Insufficient Evidence

## ⚡ Performance Optimizations

Optimization	Impact

Max 2 search queries	40% faster searches

Snippets truncated to 180 chars	Faster LLM processing

num_predict=150	Limits response length

Search result caching	Avoids repeated searches

### 🧪 Testing
Run manual tests with known claims:

``` python
# Example test in Python console
from fact_checker import FactChecker
from web_searcher import search_claim

checker = FactChecker()
claim = "Water boils at 100 degrees Celsius at sea level"
results = search_claim(claim)
report = checker.analyze_claim(claim, results)
print(report["verdict"], report["confidence"])
```

### 📊 Sample Output
```text
✅ VERDICT: Supported

📊 CONFIDENCE SCORE: 92%

📝 EVIDENCE SUMMARY
SUPPORTS: Water boils at 100°C (212°F) at standard atmospheric pressure.
Source: https://britannica.com/science/boiling-point

SUPPORTS: At sea level, pure water boils at 100°C.
Source: https://nist.gov/water-properties
```
## ⚠️ Limitations
LLM latency: 3-8 seconds per query

Only 2 web snippets analyzed per claim

No conversation memory across claims

Source authority not weighted

## 🔮 Future Enhancements

Multi-turn conversation memory

Source authority scoring (.gov, .edu priority)

Semantic search with embeddings

Batch claim verification

PDF export of fact-check reports

GPU acceleration for Ollama

## 🤝 Contributing
Contributions are welcome! Please:

Fork the repository

Create a feature branch

Commit your changes

Push to the branch

Open a Pull Request

## 📄 License
This project is for educational purposes.

## 🙏 Acknowledgments
Ollama – Local LLM deployment

DuckDuckGo – Search API

LangChain – Prompt templating

Streamlit – UI framework

## 📧 Contact
For questions or feedback, please open an issue on GitHub.

Made with ❤️ for NLP Fact-Checking"# fact_checker_bot" 
