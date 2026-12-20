"""
Search short reaction GIFs and transparent stickers from the GIPHY API.

Set your own free API key in an environment variable (never hardcode it!):
    $env:GIPHY_API_KEY="your_giphy_key"

Usage:
    python scripts/fetch_giphy_reactions.py "shocked" gifs 3
    python scripts/fetch_giphy_reactions.py "mind blown" stickers 3
"""

import json
import os
import sys
import urllib.parse
import urllib.request


def search_giphy(query: str, kind: str = "gifs", limit: int = 3):
    key = os.environ.get("GIPHY_API_KEY")
    if not key:
        raise RuntimeError("Set GIPHY_API_KEY environment variable first.")
    endpoint = "stickers" if kind.lower() == "stickers" else "gifs"
    url = (
        f"https://api.giphy.com/v1/{endpoint}/search"
        f"?api_key={urllib.parse.quote(key)}"
        f"&q={urllib.parse.quote(query)}"
        f"&limit={limit}&rating=g"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 AntigravityGiphy/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    results = []
    for item in data.get("data", []):
        images = item.get("images", {})
        orig = images.get("original", {})
        mp4 = orig.get("mp4") or (images.get("fixed_height", {})).get("mp4")
        results.append({
            "id": item.get("id"),
            "title": item.get("title"),
            "mp4": mp4,
            "webp": orig.get("webp"),
            "width": orig.get("width"),
            "height": orig.get("height"),
        })
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/fetch_giphy_reactions.py <query> [gifs|stickers] [limit]")
        sys.exit(1)
    q = sys.argv[1]
    kind = sys.argv[2] if len(sys.argv) > 2 else "gifs"
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    print(json.dumps(search_giphy(q, kind, limit), indent=2))
