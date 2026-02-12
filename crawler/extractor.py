from bs4 import BeautifulSoup
from readability import Document

def extract_content(html: str):
    doc = Document(html)
    soup = BeautifulSoup(doc.summary(), "html.parser")

    title = doc.title()
    text = soup.get_text(separator=" ", strip=True)

    # Fallback if readability fails
    if len(text) < 200:
        soup = BeautifulSoup(html, "html.parser")
        # Remove scripts and styles
        for script in soup(["script", "style"]):
            script.extract()
        text = soup.get_text(separator=" ", strip=True)

    return title.strip(), text.strip()
