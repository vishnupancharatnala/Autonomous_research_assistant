class ResearchAgent:
    def __init__(self, retriever, summarizer):
        self.retriever = retriever
        self.summarizer = summarizer

    def plan_and_execute(self, query):
        papers = self.retriever.retrieve(query)
        summaries = [self.summarizer(p) for p in papers]

        return [
            {"paper": p, "summary": s}
            for p, s in zip(papers, summaries)
        ]
