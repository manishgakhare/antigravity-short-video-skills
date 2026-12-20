"""
Fetch free, commercial-safe vertical (9:16) or horizontal (16:9) stock B-roll
from Pexels and Pixabay APIs.

Set your own free API keys in environment variables (never hardcode them!):
    $env:PEXELS_API_KEY="your_pexels_key"
    $env:PIXABAY_API_KEY="your_pixabay_key"

Usage:
    python fetch_stock_broll.py "coding desk" portrait 3
    python fetch_stock_broll.py "water glass" landscape 3
"""

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path


def search_pexels(query: str, orientation: str = "portrait", per_page: int = 3):
    key = os.environ.get("PEXELS_API_KEY")
    if not key:
        print("[Pexels] Skipped — set PEXELS_API_KEY env var.")
        return []
    url = f"https://api.pexels.com/v1/videos/search?query={urllib.parse.quote(query)}&orientation={orientation}&per_page={per_page}"
    req = urllib.request.Request(url, headers={"Authorization": key, "User-Agent": "AntigravityBroll/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    results = []
    for v in data.get("videos", []):
        files = sorted(v.get("video_files", []), key=lambda f: f.get("width", 0), reverse=True)
        mp4 = next((f["link"] for f in files if f.get("file_type") == "video/mp4" and f.get("width", 0) <= 1920), None)
        if mp4:
            results.append({"source": "pexels", "id": v["id"], "url": mp4, "duration": v.get("duration")})
    return results


def search_pixabay(query: str, per_page: int = 3):
    key = os.environ.get("PIXABAY_API_KEY")
    if not key:
        print("[Pixabay] Skipped — set PIXABAY_API_KEY env var.")
        return []
    url = f"https://pixabay.com/api/videos/?key={key}&q={urllib.parse.quote(query)}&per_page={max(3, per_page)}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 AntigravityBroll/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    results = []
    for h in data.get("hits", [])[:per_page]:
        videos = h.get("videos", {})
        mp4 = (videos.get("large") or videos.get("medium") or {}).get("url")
        if mp4:
            results.append({"source": "pixabay", "id": h["id"], "url": mp4, "duration": h.get("duration")})
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python fetch_stock_broll.py <query> [portrait|landscape] [count]")
        sys.exit(1)
    q = sys.argv[1]
    orient = sys.argv[2] if len(sys.argv) > 2 else "portrait"
    count = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    clips = search_pexels(q, orient, count) + search_pixabay(q, count)
    print(json.dumps(clips, indent=2))
