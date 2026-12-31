"""Reads text from uploaded TXT and PDF files."""
from pypdf import PdfReader


def read_transcript(file):
    """Return the file's text. Raises ValueError with a friendly message."""
    name = file.name.lower()
    try:
        if name.endswith(".txt"):
            text = file.getvalue().decode("utf-8-sig", errors="replace")
        elif name.endswith(".pdf"):
            text = "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)
        else:
            raise ValueError("Please upload a TXT or PDF file.")
    except ValueError:
        raise
    except Exception:
        raise ValueError("Could not read this file. It may be damaged or password protected.")
    if not text.strip():
        raise ValueError("No text found. Scanned (image-only) PDFs are not supported.")
    return text.strip()
