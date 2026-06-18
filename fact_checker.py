import json
from typing import Any, Dict, List

import requests
from langchain.prompts import PromptTemplate

from config import (
    MAX_PROMPT_SNIPPETS,
    OLLAMA_API_URL,
    OLLAMA_MODEL,
    OLLAMA_TEMPERATURE,
    OLLAMA_TIMEOUT,
    SYSTEM_PROMPT,
)
from utils import (
    clamp_confidence,
    enforce_result_schema,
    extract_json_fragment,
    human_readable_evidence,
)


class ModelError(Exception):
    pass


class FactChecker:

    def __init__(self):
        self.prompt = PromptTemplate(
            input_variables=["system_prompt", "claim", "sources"],
            template=(
                "{system_prompt}\n\n"
                "Claim:\n{claim}\n\n"
                "Evidence:\n{sources}\n\n"
                "Return ONLY JSON."
            ),
        )
        
    def _build_prompt(self, claim, search_results):
        sources = []

        for i, r in enumerate(search_results[:2], 1):
            snippet = r.get("snippet", "")

            snippet = snippet[:180]

            sources.append(f"{i}. {snippet}")

        return self.prompt.format(
            system_prompt=SYSTEM_PROMPT,
            claim=claim,
            sources="\n\n".join(sources),
        )

    def _call_ollama(self, prompt: str) -> str:
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,

            "temperature": OLLAMA_TEMPERATURE,
            "options": {
                "num_predict": 150,   
                "top_p": 0.9,
            }
        }

        try:
            r = requests.post(
                OLLAMA_API_URL,
                json=payload,
                timeout=OLLAMA_TIMEOUT,
            )
        except Exception as e:
            raise ModelError(f"Cannot contact Ollama: {e}")

        if r.status_code != 200:
            raise ModelError(f"Ollama error {r.status_code}: {r.text}")

        data = r.json()
        return data.get("response", "")

    def _parse(self, text):
        parsed = enforce_result_schema(extract_json_fragment(text))

        if parsed.get("confidence", 0) == 0:
            parsed["confidence"] = 0

        if not parsed.get("sources"):
            parsed["sources"] = []

        return parsed

    def analyze_claim(self, claim, search_results):
        prompt = self._build_prompt(claim, search_results)

        raw = self._call_ollama(prompt)

        parsed = self._parse(raw)

        parsed["confidence"] = clamp_confidence(parsed.get("confidence", 0))

        if not parsed.get("evidence"):
            parsed["evidence"] = [{
                "type": "neutral",
                "text": "No clear evidence found.",
                "source": ""
            }]

        parsed["formatted_evidence"] = human_readable_evidence(parsed["evidence"])
        return parsed