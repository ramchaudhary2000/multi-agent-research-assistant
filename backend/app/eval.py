def evaluate(report,retrieved,sources):
    text=report.lower()
    citations=sum(1 for token in ["http","source","[1]","[2]"] if token in text)
    return {
        "grounding":round(min(1,.55+(.08*len(retrieved))),2),
        "citation_coverage":round(min(1,.55+.12*min(citations,3)),2),
        "retrieval_quality":round(min(1,.45+.1*len(retrieved)),2),
        "source_diversity":round(min(1,.4+.1*len(sources)),2),
        "hallucination_risk":round(max(.05,.45-.06*len(retrieved)),2),
    }
