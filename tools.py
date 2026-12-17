from langchain.tools import tool
from tavily import TavilyClient
from bs4 import BeautifulSoup
import requests
import os
from dotenv import load_dotenv

from rich import print
from urllib.parse import urljoin, urlparse
import ipaddress
import socket

load_dotenv()

tavily =TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def scrape_url(url: str) -> str:
    """Fetch a public web page and return its readable text content."""
    def is_public_url(candidate: str) -> bool:
        parsed = urlparse(candidate)
        if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username:
            return False
        try:
            addresses = socket.getaddrinfo(parsed.hostname, None)
            return bool(addresses) and all(
                ipaddress.ip_address(address[4][0]).is_global for address in addresses
            )
        except (OSError, ValueError):
            return False

    try:
        current_url = url
        for _ in range(6):
            if not is_public_url(current_url):
                return "Error: URL must point to a public HTTP or HTTPS address."
            response = requests.get(current_url, timeout=15, allow_redirects=False)
            if response.is_redirect:
                location = response.headers.get("Location")
                if not location:
                    return "Error: Redirect has no destination."
                current_url = urljoin(current_url, location)
                continue
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            for element in soup(["script", "style", "noscript", "template"]):
                element.decompose()
            return soup.get_text(" ", strip=True)
        return "Error: Too many redirects."
    except requests.RequestException as e:
        return f"An error occurred while scraping the page: {str(e)}"

@tool
def web_search(query: str) -> str:
    """
    Perform a web search using Tavily API and return the result, urls , title snippet
    """
    try:
        response = tavily.search(query=query, max_results=5)
        out=[]
        for result in response['results']:
            title = result.get('title', 'No title')
            url = result.get('url', 'No URL')
            snippet = result.get('snippet', 'No snippet')
            out.append(f"Title: {title}\nURL: {url}\nSnippet: {snippet}\n")
        return "\n".join(out)
    except Exception as e:
        return f"An error occurred during the web search: {str(e)}"
