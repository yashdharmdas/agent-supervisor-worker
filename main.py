import os
import argparse
from typing import List
from rich import print
from tools import search_corpus

USE_MOCK = os.getenv("OPENAI_API_KEY") is None

def supervisor_task(query: str) -> str:
    """
    Extremely simple supervisor: if query contains 'find'/'search', call ResearchAgent first.
    Otherwise, call ResearchAgent then SummarizeAgent. In real builds, plug LangChain routing.
    """
    q = query.lower()
    if "find" in q or "search" in q or "facts" in q:
        facts = research_agent(query)
        return summarize_agent(facts, query)
    else:
        facts = research_agent(query)
        return summarize_agent(facts, query)

def research_agent(query: str) -> List[str]:
    """Mockable 'tool-use': search the local corpus and return top lines."""
    results = search_corpus(query, k=5)
    return results

def summarize_agent(facts: List[str], query: str) -> str:
    """
    Summarizer. Uses OpenAI if key is present; otherwise produces a simple mock summary.
    """
    if USE_MOCK:
        bullet = "\n- ".join(facts[:5]) if facts else "No facts found."
        return f"[MOCK SUMMARY] Query: {query}\nTop findings:\n- {bullet}\nConclusion: Automation reduces manual effort and error when applied thoughtfully."
    else:
        try:
            from openai import OpenAI
            client = OpenAI()
            content = "Summarize the following facts for the user query.\nQuery: " + query + "\nFacts:\n" + "\n".join(facts)
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role":"user","content":content}],
                temperature=0.3,
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"[FALLBACK MOCK] OpenAI error: {e}\nFacts:\n" + "\n".join(facts)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query", type=str, nargs="+", help="Your task/request")
    parser.add_argument("--mock", action="store_true", help="Force mock mode")
    args = parser.parse_args()
    query = " ".join(args.query)
    if args.mock:
        os.environ.pop("OPENAI_API_KEY", None)
    print(supervisor_task(query))
