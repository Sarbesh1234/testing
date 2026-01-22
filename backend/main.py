from fastapi import FastAPI
import httpx

app = FastAPI()

@app.get("/api/health")
def health():
    return {"ok": True}

# Simple example external API call (GitHub repo search)
@app.get("/api/search")
async def search(q: str):
    url = "https://api.github.com/search/repositories"
    params = {"q": q}

    async with httpx.AsyncClient() as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        data = r.json()

    results = [
        {
            "name": repo["full_name"],
            "url": repo["html_url"],
            "stars": repo["stargazers_count"],
        }
        for repo in data.get("items", [])[:10]
    ]
    return {"query": q, "results": results}