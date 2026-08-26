from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .ingest import chunk

def retrieve(query,docs,k=6):
    chunks=[]
    for idx,d in enumerate(docs):
        for c in chunk(d):
            chunks.append({"doc":idx+1,"text":c})
    if not chunks:return []
    v=TfidfVectorizer(stop_words="english")
    m=v.fit_transform([x["text"] for x in chunks]+[query])
    scores=cosine_similarity(m[-1],m[:-1]).flatten()
    ids=scores.argsort()[::-1][:k]
    return [{**chunks[i],"score":round(float(scores[i]),3)} for i in ids if scores[i]>0]
