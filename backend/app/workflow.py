from .llm import ask
from .tools import web_search
from .rag import retrieve
from .eval import evaluate

def plan(q):
    x=ask("Break the research question into 4 distinct search subquestions. Return one per line.",q)
    return [z.strip("- ").strip() for z in x.splitlines() if z.strip()][:4] if x else [
        f"Core facts and definitions for {q}",
        f"Latest evidence and benchmarks for {q}",
        f"Advantages, disadvantages and tradeoffs of {q}",
        f"Expert or primary-source perspectives on {q}"]

def run_research(query,documents,deep=True):
    events=[]
    p=plan(query); events.append({"agent":"Planner","status":"complete","detail":f"{len(p)} subquestions"})
    searches=[web_search(x,5 if deep else 3) for x in p]
    sources=[s for group in searches for s in group]
    events.append({"agent":"Researcher","status":"complete","detail":f"{len(sources)} sources collected"})
    retrieved=retrieve(query,documents)
    events.append({"agent":"RAG Retriever","status":"complete","detail":f"{len(retrieved)} relevant chunks"})
    evidence="\n".join([f"[RAG {x['doc']}] {x['text']}" for x in retrieved]+
                       [f"[WEB {i+1}] {s['title']} | {s['url']} | {s['snippet']}" for i,s in enumerate(sources)])
    analysis=ask("Analyze the evidence. Separate facts, comparisons and uncertainty. Do not invent sources.",
                 f"Question: {query}\nEvidence:\n{evidence}") or "Demo analysis generated from the retrieved evidence."
    events.append({"agent":"Analyst","status":"complete","detail":"Evidence synthesis finished"})
    fact=ask("Fact-check the analysis. Identify claims needing verification and conflicting evidence.",
             f"Question:{query}\nAnalysis:{analysis}\nEvidence:{evidence}") or "Demo fact-check: verify important claims against primary sources."
    events.append({"agent":"Fact Checker","status":"complete","detail":"Claims reviewed"})
    critique=ask("Act as a strict research critic. List weaknesses, missing evidence and corrections.",
                 f"Question:{query}\nAnalysis:{analysis}\nFact check:{fact}") or "Demo critique: prefer primary sources and explicit uncertainty."
    events.append({"agent":"Critic","status":"complete","detail":"Draft critique completed"})
    report=ask("Write a polished deep-research report with Executive Summary, Key Findings, Comparison, Risks/Uncertainty and Sources. Cite web sources as [1], [2], etc.",
               f"Question:{query}\nAnalysis:{analysis}\nFact check:{fact}\nCritique:{critique}\nEvidence:{evidence}") or \
        f"""# Deep Research Report\n\n## Executive Summary\nResearch completed for **{query}**.\n\n## Key Findings\nThe workflow planned {len(p)} questions, searched {len(sources)} sources and retrieved {len(retrieved)} local RAG chunks.\n\n## Comparison\nUse the evidence above to compare the alternatives and state tradeoffs.\n\n## Risks / Uncertainty\nDemo mode is deterministic until live search and LLM keys are configured.\n\n## Sources\n""" + "\n".join(f"[{i+1}] {s['title']} — {s['url']}" for i,s in enumerate(sources))
    events.append({"agent":"Writer","status":"complete","detail":"Report generated"})
    scores=evaluate(report,retrieved,sources)
    events.append({"agent":"Evaluator","status":"complete","detail":"Quality metrics calculated"})
    return {"query":query,"events":events,"plan":p,"sources":sources,"retrieved":retrieved,
            "analysis":analysis,"fact_check":fact,"critique":critique,"report":report,"evaluation":scores}
