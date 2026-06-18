import json
import re
import string
from collections import Counter
from typing import List

STOPWORDS = {
    "the", "is", "and", "or", "of", "a", "an", "in", "on", "for", "to", "with", "by", "from",
    "that", "this", "it", "as", "are", "was", "were", "be", "been", "can", "will", "has", "have",
    "its", "their", "they", "them", "but", "not", "no", "which", "about", "these", "those",
}

FACT_CHECK_KEYWORDS = [
    "fact check",
    "verify",
    "true or false",
    "myth",
    "misinformation",
]

def normalize_text(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"\s+", " ", text)
    return text

def extract_search_queries(claim: str, max_queries: int = 2) -> List[str]:
    claim = claim.strip()
    if not claim:
        return []

    tokens = [
        word.strip(string.punctuation)
        for word in claim.lower().split()
        if word.strip(string.punctuation)
    ]

    tokens = [t for t in tokens if t not in STOPWORDS]

    if len(tokens) <= 8:
        queries = [claim]
        queries.append(f"{claim} verify")

        return list(dict.fromkeys(queries))[:max_queries]

    counts = Counter(tokens)
    top_terms = [w for w, _ in counts.most_common(3)]

    base_query = " ".join(top_terms)

    queries = [
        base_query,
        claim
    ]
    queries.append(f"{base_query} verify")

    return list(dict.fromkeys(queries))[:max_queries]


def human_readable_evidence(evidence: List[dict]) -> str:
    if not evidence:
        return "No evidence extracted."

    lines = []
    for item in evidence:
        prefix = {
            "supports": "SUPPORTS:",
            "contradicts": "CONTRADICTS:",
            "neutral": "NOTE:",
        }.get(item.get("type", "neutral"), "NOTE:")

        text = item.get("text", "")
        source = item.get("source", "")

        if source:
            lines.append(f"{prefix} {text}\nSource: {source}")
        else:
            lines.append(f"{prefix} {text}")

    return "\n\n".join(lines)


def clamp_confidence(value: int) -> int:
    return max(0, min(100, int(value)))


def enforce_result_schema(result: dict) -> dict:
    if not isinstance(result, dict):
        return {
            "verdict": "Insufficient Evidence",
            "confidence": 10,
            "evidence": [],
            "sources": [],
            "explanation": "Invalid model output format.",
        }

    confidence = result.get("confidence", 0)

    if isinstance(confidence, str) and confidence.isdigit():
        confidence = int(confidence)

    return {
        "verdict": result.get("verdict", "Insufficient Evidence"),
        "confidence": clamp_confidence(confidence),
        "evidence": result.get("evidence", []) if isinstance(result.get("evidence"), list) else [],
        "sources": result.get("sources", []) if isinstance(result.get("sources"), list) else [],
        "explanation": result.get("explanation", ""),
    }


def extract_json_fragment(text: str) -> dict:
    text = text.strip()
    if not text:
        return {}

    first = text.find("{")
    last = text.rfind("}")

    while first != -1 and last != -1 and first < last:
        candidate = text[first:last + 1]
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            last = text.rfind("}", 0, last)

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {}