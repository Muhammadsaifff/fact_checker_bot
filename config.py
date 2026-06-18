import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

OLLAMA_API_URL = os.getenv(
    "OLLAMA_API_URL",
    "http://127.0.0.1:11434/api/generate"
)

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3:8b")
OLLAMA_MAX_TOKENS = int(os.getenv("OLLAMA_MAX_TOKENS", "650"))
OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", "0.2"))
OLLAMA_TIMEOUT = int(os.getenv("OLLAMA_TIMEOUT", "180"))

SEARCH_RESULTS_PER_QUERY = int(os.getenv("SEARCH_RESULTS_PER_QUERY", "5"))
SEARCH_TIMEOUT = int(os.getenv("SEARCH_TIMEOUT", "10"))
SEARCH_CACHE_TTL = int(os.getenv("SEARCH_CACHE_TTL", "3600"))
SEARCH_CACHE_PATH = BASE_DIR / "search_cache.json"

CONFIDENCE_HIGH = (80, 100)
CONFIDENCE_MEDIUM = (50, 79)
CONFIDENCE_LOW = (20, 49)
CONFIDENCE_NONE = (0, 19)

MAX_PROMPT_SNIPPETS = 6
MAX_EVIDENCE_ITEMS = 5

SYSTEM_PROMPT = (
    "You are a fact-checking assistant. "
    "Given a claim and web snippets, decide: Supported, Contradicted, or Insufficient Evidence. "
    "Use ONLY provided sources. Respond in STRICT JSON with keys: "
    "verdict, confidence, evidence, sources, explanation. "
    "Evidence must include: type (supports/contradicts/neutral), text, source URL. "
    "Confidence must be 0-100 integer."
)