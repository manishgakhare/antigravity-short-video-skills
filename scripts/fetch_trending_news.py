"""
Fetch trending news headlines (e.g., India health, science, tech, viral topics)
using free GNews and NewsData.io APIs to discover timely YouTube Short ideas.

Set your own free API keys in environment variables (never hardcode them!):
    $env:GNEWS_API_KEY="your_gnews_key"
    $env:NEWSDATA_API_KEY="your_newsdata_key"

Usage:
    python scripts/fetch_trending_news.py "kidney health india" 5
"""

import json
import os
import sys
import urllib.parse
import urllib.request


def fetch_gnews(query: str, limit: int = 5):
    key = os.environ.get("GNEWS_API_KEY")
    if not key:
        return []
    url = (
        f"https://gnews.io/api/v4/search"
        f"?q={urllib.parse.quote(query)}&lang=en&country=in&max={limit}&apikey={urllib.parse.quote(key)}"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "AntigravityNews/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    return [
        {
            "source": "gnews",
            "title": a.get("title"),
            "publisher": (a.get("source") or {}).get("name"),
            "url": a.get("url"),
            "published": a.get("publishedAt"),
        }
        for a in (data.get("articles") or [])[:limit]
    ]


def fetch_newsdata(query: str, limit: int = 5):
    key = os.environ.get("NEWSDATA_API_KEY")
    if not key:
        return []
    url = (
        f"https://newsdata.io/api/1/latest"
        f"?apikey={urllib.parse.quote(key)}&q={urllib.parse.quote(query)}&country=in&language=en"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "AntigravityNews/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    return [
        {
            "source": "newsdata",
            "title": a.get("title"),
            "publisher": a.get("source_name") or a.get("source_id"),
            "url": a.get("link"),
            "published": a.get("pubDate"),
        }
        for a in (data.get("results") or [])[:limit]
    ]


if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else "health india"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    out = []
    for fn in (fetch_gnews, fetch_newsdata):
        try:
            out.extend(fn(query, limit))
        except Exception as exc:
            print(f"[{fn.__name__}] Error: {exc}", file=sys.stderr)
    print(json.dumps(out, ensure_ascii=False, indent=2))
