from urllib.robotparser import RobotFileParser
from urllib.parse import urlparse

_robots_cache = {}

def allowed_by_robots(url):
    """
    Checks if the URL is allowed to be crawled by robots.txt.
    Caches the RobotFileParser for each domain.
    """
    parsed = urlparse(url)
    domain = parsed.netloc
    scheme = parsed.scheme or "http"
    
    if domain not in _robots_cache:
        rp = RobotFileParser()
        robots_url = f"{scheme}://{domain}/robots.txt"
        print(f"Checking robots.txt for {domain}...")
        rp.set_url(robots_url)
        try:
            rp.read()
        except Exception as e:
            print(f"Warning: Could not read robots.txt for {domain}: {e}")
            # If robots.txt is unreachable, default policies usually allow crawling,
            # but we should be careful. strict=False in 3.8+ handles some loose parsing.
            pass
        _robots_cache[domain] = rp
        
    return _robots_cache[domain].can_fetch("*", url)
