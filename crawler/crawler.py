import sys
import os
from collections import deque
from urllib.parse import urlparse
from bs4 import BeautifulSoup

# Add parent directory to path to import storage
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import storage

from utils import get_domain, normalize_url, is_http_url
from fetcher import fetch
from extractor import extract_content
from robots import allowed_by_robots

ALLOWED_DOMAINS = {
    "arxiv.org",
    "docs.djangoproject.com",
    "developer.mozilla.org"
}

MAX_DEPTH = 2
MAX_PAGES = 500

visited = set()

def should_crawl(url):
    parsed = urlparse(url)
    path = parsed.path.lower()
    
    # Exclude login/auth pages
    forbidden_keywords = ["login", "signup", "signin", "auth", "register", "logout", "account"]
    if any(keyword in path for keyword in forbidden_keywords):
        return False
        
    # Language filtering
    if "docs.djangoproject.com" in parsed.netloc:
        if "/en/" not in path:
            return False
    
    if "developer.mozilla.org" in parsed.netloc:
        if "/en-US/" not in path:
            return False

    return True

def crawl(seed_urls):
    # Dictionary to hold a queue for each allowed domain
    queues = {domain: deque() for domain in ALLOWED_DOMAINS}
    
    # helper to find the right queue
    def add_to_queue(url, depth):
        domain = get_domain(url)
        if domain in queues:
            queues[domain].append((url, depth))

    for url in seed_urls:
        add_to_queue(url, 0)

    # Round-robin processing
    domains_list = list(ALLOWED_DOMAINS)
    while len(visited) < MAX_PAGES:
        # Check if all queues are empty
        if all(not q for q in queues.values()):
            break

        processed_any = False
        for domain in domains_list:
            if not queues[domain]:
                continue
            
            if len(visited) >= MAX_PAGES:
                break

            url, depth = queues[domain].popleft()
            processed_any = True

            if url in visited or depth > MAX_DEPTH:
                continue
            
            if not should_crawl(url):
                continue

            if not allowed_by_robots(url):
                continue

            html = fetch(url)
            if not html:
                continue

            visited.add(url)

            title, content = extract_content(html)
            print(f"\n🕸️ Crawled: {url}")
            print(f"Title: {title}")
            print(f"Content length: {len(content)}")
            
            # Save to database
            storage.add_page(url, title, content)

            soup = BeautifulSoup(html, "html.parser")
            for a in soup.find_all("a", href=True):
                link = normalize_url(url, a["href"])
                if is_http_url(link) and link not in visited:
                    add_to_queue(link, depth + 1)
        
        if not processed_any:
            break


if __name__ == "__main__":
    seeds = [
        "https://docs.djangoproject.com/en/stable/",
        "https://arxiv.org/",
        "https://developer.mozilla.org/en-US/"
    ]
    crawl(seeds)
