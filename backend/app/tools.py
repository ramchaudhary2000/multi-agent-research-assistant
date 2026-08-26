import os, httpx, re

def web_search(query,max_results=5):
    key=os.getenv("TAVILY_API_KEY")
    if key:
        try:
            r=httpx.post("https://api.tavily.com/search",json={
                "api_key":key,"query":query,"search_depth":"advanced",
                "max_results":max_results,"include_answer":False},timeout=25)
            r.raise_for_status()
            data=r.json()
            return [{"title":x.get("title",""),"url":x.get("url",""),"snippet":x.get("content","")[:900]}
                    for x in data.get("results",[])]
        except Exception as e:
            return [{"title":"Search provider error","url":"","snippet":str(e)}]
    return [{"title":f"Demo source for {query}","url":"https://example.com/demo",
             "snippet":"Demo mode. Add TAVILY_API_KEY for live web research."}]

def calculator(expr):
    if not re.fullmatch(r"[0-9+\\-*/(). %]+",expr): raise ValueError("Unsafe expression")
    return eval(expr,{"__builtins__":{}},{})
