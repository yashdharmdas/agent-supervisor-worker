from typing import List
import re
from pathlib import Path

CORPUS = Path(__file__).parent / "data" / "sample_docs.txt"

def search_corpus(query: str, k: int = 5) -> List[str]:
    """
    Naive keyword search over a tiny local corpus. Returns up to k matching lines.
    """
    terms = [t for t in re.findall(r"\w+", query.lower()) if len(t) > 2]
    lines = CORPUS.read_text(encoding="utf-8").splitlines()
    scored = []
    for ln in lines:
        low = ln.lower()
        score = sum(1 for t in terms if t in low)
        if score > 0:
            scored.append((score, ln))
    scored.sort(reverse=True, key=lambda x: x[0])
    return [ln for _, ln in scored[:k]]
