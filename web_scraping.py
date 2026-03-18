import httpx
import asyncio
from bs4 import BeautifulSoup
from typing import List

HEADERS = {  # A
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


async def _async_scrape(url: str, client: httpx.AsyncClient) -> str:  # B
    try:
        response = await client.get(url, headers=HEADERS, timeout=15)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            # C Prefer article/main tag to avoid navbars, footers, cookie banners
            main_content = (
                soup.find("article")
                or soup.find("main")
                or soup.find("div", {"id": "content"})
                or soup.find("div", {"class": "content"})
                or soup  # D fallback to full page
            )
            return main_content.get_text(separator=" ", strip=True)
        else:
            return f"Failed to retrieve the webpage: Status code {response.status_code}"
    except Exception as e:
        print(f"Scrape error for {url}: {e}")
        return f"Failed to retrieve the webpage: {e}"


async def _scrape_all(urls: List[str]) -> List[str]:  # E
    async with httpx.AsyncClient() as client:
        tasks = [_async_scrape(url, client) for url in urls]
        return await asyncio.gather(*tasks)  # F


def web_scrape(url: str) -> str:  # G
    """Scrape a single URL. Kept for backward compatibility."""
    return asyncio.run(_scrape_all([url]))[0]


def web_scrape_many(urls: List[str]) -> List[str]:  # H
    """Scrape multiple URLs concurrently in a single async batch."""
    if not urls:
        return []
    return asyncio.run(_scrape_all(urls))


# A Shared headers reused across all requests
# B Coroutine for a single URL — runs inside the shared AsyncClient session
# C Smart extraction: pulls only meaningful content from the page
# D If no semantic tag found, fall back to full soup (same as original behaviour)
# E Launches all URL coroutines simultaneously under one client session
# F asyncio.gather runs all tasks concurrently — true async I/O, not threads
# G Single-URL sync wrapper — used by chain_4_1 per-item calls if needed
# H Batch sync wrapper — used by chain_4_1 to scrape all URLs at once