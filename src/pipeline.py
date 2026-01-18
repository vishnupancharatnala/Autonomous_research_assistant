from src.fetcher import fetch_semantic_scholar
from src.retriever import Retriever
from src.summarizer import summarize_paper
from src.agent import ResearchAgent


def run_pipeline(query: str):
    papers = fetch_semantic_scholar(query)

    retriever = Retriever()
    retriever.build_index(papers)

    agent = ResearchAgent(retriever, summarize_paper)
    results = agent.plan_and_execute(query)

    return results


if __name__ == "__main__":
    query = "Federated learning healthcare"
    results = run_pipeline(query)

    for r in results:
        print(r["summary"])
