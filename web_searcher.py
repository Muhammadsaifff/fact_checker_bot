import json
import time
from pathlib import Path
from typing import List, Dict

from ddgs import DDGS

from config import (
    SEARCH_CACHE_PATH,
    SEARCH_CACHE_TTL,
    SEARCH_RESULTS_PER_QUERY,
    SEARCH_TIMEOUT,
)
from utils import extract_search_queries


class SearchError(Exception):
    pass


def _load_cache():
    if not SEARCH_CACHE_PATH.exists():
        return {}
    try:
        return json.loads(SEARCH_CACHE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_cache(cache):
    try:
        SEARCH_CACHE_PATH.write_text(
            json.dumps(cache, indent=2),
            encoding="utf-8"
        )
    except Exception:
        pass


def _cache_get(query):
    cache = _load_cache()
    item = cache.get(query)
    if not item:
        return None
    if time.time() - item["timestamp"] > SEARCH_CACHE_TTL:
        return None
    return item["results"]


def _cache_set(query, results):
    cache = _load_cache()
    cache[query] = {
        "timestamp": time.time(),
        "results": results,
    }
    _save_cache(cache)

def perform_search(query: str) -> List[Dict]:
    cached = _cache_get(query)
    if cached:
        return cached

    try:
        with DDGS() as ddgs:
            results = ddgs.text(
                query,
                max_results=SEARCH_RESULTS_PER_QUERY
            )
    except Exception as e:
        raise SearchError(f"DuckDuckGo search failed: {e}")

    formatted = []
    for r in results:
        url = r.get("href")
        if not url:
            continue

        formatted.append({
            "query": query,
            "title": r.get("title", ""),
            "snippet": r.get("body", ""),
            "url": url,
        })

    _cache_set(query, formatted)
    return formatted


def search_claim(claim: str) -> List[Dict]:
    queries = extract_search_queries(claim)
    if not queries:
        raise SearchError("No search queries generated.")

    all_results = []
    seen = set()
    last_error = None

    for q in queries:
        try:
            results = perform_search(q)
        except SearchError as e:
            last_error = e
            continue

        for r in results:
            if r["url"] in seen:
                continue
            seen.add(r["url"])
            all_results.append(r)

            if len(all_results) >= SEARCH_RESULTS_PER_QUERY * 3:
                return all_results

    if not all_results:
        raise last_error or SearchError("No results found.")

    return all_results