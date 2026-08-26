import os
from dotenv import load_dotenv
load_dotenv()

def ask(system,user):
    key=os.getenv("OPENAI_API_KEY")
    if not key: return ""
    from openai import OpenAI
    c=OpenAI(api_key=key)
    r=c.chat.completions.create(model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),
        messages=[{"role":"system","content":system},{"role":"user","content":user}],
        temperature=.15)
    return r.choices[0].message.content or ""
