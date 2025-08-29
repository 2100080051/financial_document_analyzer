import os
from typing import List

try:
    import pypdf
except ImportError:
    pypdf = None

def read_pdf_text(path: str, max_pages: int = 12) -> str:
    """Extract text from PDF (up to max_pages)."""
    if not os.path.isfile(path):
        return f"ERROR: file not found: {path}"
    if pypdf is None:
        return "ERROR: pypdf not installed. Run: pip install pypdf"

    try:
        reader = pypdf.PdfReader(path)
        chunks: List[str] = []
        n_pages = min(len(reader.pages), max_pages)
        for i in range(n_pages):
            txt = reader.pages[i].extract_text() or ""
            while "\n\n" in txt:
                txt = txt.replace("\n\n", "\n")
            chunks.append(txt.strip())
        return "\n".join(chunks).strip()
    except Exception as e:
        return f"ERROR: failed to read PDF: {e}"
