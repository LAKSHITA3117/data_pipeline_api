import json
from urllib.request import urlopen
url="https://jsonplaceholder.typicode.com/posts"
try:
    with urlopen(url,timeout=15) as r: raw=json.loads(r.read())
    cleaned=[{"id":p["id"],"title":p["title"].title(),"word_count":len(p["body"].split())} for p in raw[:10]]
    with open("processed_posts.json","w") as f: json.dump(cleaned,f,indent=2)
    print("Extracted, transformed and saved",len(cleaned),"records.")
except Exception as e: print("API error:",e)
