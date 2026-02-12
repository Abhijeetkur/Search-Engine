import time
import requests

HEADERS = {
    "User-Agent": "MySearchBot/0.1 (contact: youremail@example.com)"
}

LAST_REQUEST = 0
DELAY = 1  # seconds

def fetch(url):
    global LAST_REQUEST
    elapsed = time.time() - LAST_REQUEST
    if elapsed < DELAY:
        time.sleep(DELAY - elapsed)

    try:
        resp = requests.get(url, headers=HEADERS, timeout=30)
        LAST_REQUEST = time.time()

        if resp.status_code == 200 and "text/html" in resp.headers.get("Content-Type", ""):
            return resp.text
    except Exception as e:
        print(f"Failed to fetch {url}: {e}")
        return None
    
    return None
