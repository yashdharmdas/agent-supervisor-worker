# Supervisor–Worker Multi‑Agent (LangChain + OpenAI Function Calling)

A minimal, production-style template showing a **supervisor–worker** pattern:
- **Supervisor** decides which specialist to call
- **ResearchAgent** searches a tiny local corpus (mock "tool")
- **SummarizeAgent** composes a final answer
- Works with **OpenAI** (if `OPENAI_API_KEY` is set) or **mock mode** (no key needed).

## Quickstart
```bash
# Python 3.10+ recommended
pip install -r requirements.txt

# Run in mock mode (no API key required)
python main.py --mock "find me 3 facts about automation"

# Or with OpenAI (optional)
export OPENAI_API_KEY=sk-...   # Windows: setx OPENAI_API_KEY "sk-..."
python main.py "summarize insights about automation from the corpus"
```

## Structure
- `main.py` – entrypoint, supervisor logic
- `tools.py` – simple local "search" tool over `data/sample_docs.txt`
- `tests/test_basic.py` – sanity tests (mock mode)
- `data/sample_docs.txt` – toy corpus

## Notes
- Replace the local tool with a real web/API tool as needed.
- This repo is intentionally small so it’s easy to read during reviews.
