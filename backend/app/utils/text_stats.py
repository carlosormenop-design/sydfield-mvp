import re
import hashlib
from dataclasses import dataclass

@dataclass
class TextStats:
    words: int
    estimated_pages: float
    estimated_minutes: float
    assumption_note: str

def compute_stats(text: str) -> TextStats:
    words = len(re.findall(r"\S+", text))
    est_pages = max(1.0, words / 250.0)
    est_minutes = est_pages
    note = "No page breaks detected. Estimated pages via ~250 words/page; 1 page ≈ 1 minute."
    return TextStats(words=words, estimated_pages=est_pages, estimated_minutes=est_minutes, assumption_note=note)

def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()
