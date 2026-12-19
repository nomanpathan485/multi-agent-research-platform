import os 
from dotenv import load_dotenv
from langchain.tools import tool
import requests
from rich import print
from bs4 import BeautifulSoup
from tavily import TavilyClient
import trafilatura
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query : str) -> str:
    """searching the web base on query and return the result"""
    results = tavily.search(query=query, max_results=5)

    out = []

    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )

    return "\n------\n".join(out)

@tool
def scrape_url(url: str) -> str:
    """scraping the content of a url and return the result"""
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()

        content = trafilatura.extract(
            response.text,
            include_comments=False,
            include_tables=True,
            include_links=False,
            favor_precision=False,
        )

        if not content:
            soup = BeautifulSoup(response.text, "html.parser")
            for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
                tag.decompose()

            container = soup.find("main") or soup.find("article") or soup.find("body") or soup
            blocks = [
                block.strip()
                for block in (
                    element.get_text(" ", strip=True)
                    for element in container.find_all(["h1", "h2", "h3", "p", "li"])
                )
                if block.strip()
            ]
            content = "\n".join(blocks)

        content = content.strip()
        if not content:
            return "Error scraping the URL: No readable content found"

        return content[:15000]
    except requests.RequestException as e:
        return f"Error scraping the URL: {str(e)}"
    except Exception as e:
        return f"Error scraping the URL: {str(e)}"