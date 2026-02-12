from urllib.parse import urlparse, urljoin

def get_domain(url: str) -> str:
    return urlparse(url).netloc

def normalize_url(base, link):
    url = urljoin(base, link)
    return urlparse(url)._replace(fragment="").geturl()

def is_http_url(url: str) -> bool:
    return url.startswith("http://") or url.startswith("https://")
