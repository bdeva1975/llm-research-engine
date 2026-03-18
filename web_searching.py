from duckduckgo_search import DDGS
from typing import List
import time


def web_search(web_query: str, num_results: int) -> List[str]:
    for attempt in range(3):  # A
        try:
            with DDGS() as ddgs:  # B
                results = list(ddgs.text(
                    web_query,
                    max_results=num_results
                ))
            # C DDG text results use 'href' not 'link'
            urls = [r['href'] for r in results if r.get('href')]
            if urls:
                return urls
            # D If href missing, inspect what keys are actually present
            if results:
                print(f"Unexpected result keys: {results[0].keys()}")
                # try common fallbacks
                for key in ('link', 'url', 'href'):
                    urls = [r[key] for r in results if r.get(key)]
                    if urls:
                        return urls
            return []
        except Exception as e:
            if attempt < 2:
                wait = 2 ** attempt
                print(f"web_search attempt {attempt + 1} failed: {e}. Retrying in {wait}s...")
                time.sleep(wait)
            else:
                print(f"web_search failed after 3 attempts for '{web_query}': {e}")
                return []

# A Retry up to 3 times with exponential backoff
# B DDGS() context manager — modern duckduckgo_search v6+ API
# C duckduckgo_search v6 returns 'href', not 'link' like the old LangChain wrapper used
# D Safety net: if keys shift again, prints what's available and tries common alternatives