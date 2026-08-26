import io
from pathlib import Path

def extract_text(filename,data):
    ext=Path(filename).suffix.lower()
    if ext==".pdf":
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages)
    if ext==".docx":
        from docx import Document
        return "\n".join(p.text for p in Document(io.BytesIO(data)).paragraphs)
    return data.decode("utf-8",errors="ignore")

def chunk(text,size=900,overlap=120):
    text=" ".join(text.split())
    out=[]
    i=0
    while i<len(text):
        out.append(text[i:i+size])
        i+=size-overlap
    return out
