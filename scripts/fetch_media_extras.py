"""
Helper for Coverr (video/music API), Iconify (free SVG icons), and Poly Haven (CC0 3D/HDRI/textures).

Coverr requires your own free API key in environment variable (never hardcode it!):
    $env:COVERR_API_KEY="your_coverr_key"

Iconify and Poly Haven require NO API keys.

Usage:
    python scripts/fetch_media_extras.py icon lucide:sparkles
    python scripts/fetch_media_extras.py polyhaven hdris studio
    python scripts/fetch_media_extras.py coverr "medical lab" 3
"""

import json
import os
import sys
import urllib.parse
import urllib.request


def get_icon_url(icon_id: str, color: str = "#10b981", height: int = 96) -> str:
    prefix, name = icon_id.split(":", 1)
    q = urllib.parse.urlencode({"color": color, "height": height})
    return f"https://api.iconify.design/{prefix}/{name}.svg?{q}"


def search_polyhaven(asset_type: str = "hdris", query: str = "", limit: int = 5):
    url = f"https://api.polyhaven.com/assets?t={urllib.parse.quote(asset_type)}"
    req = urllib.request.Request(url, headers={"User-Agent": "AntigravityMedia/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    ql = query.lower()
    out = []
    for k, v in data.items():
        name = (v.get("name") or k).lower()
        tags = " ".join(v.get("tags") or []).lower()
        if not ql or ql in k.lower() or ql in name or ql in tags:
            out.append({"id": k, "name": v.get("name"), "categories": v.get("categories", [])})
            if len(out) >= limit:
                break
    return out


def search_coverr(query: str, limit: int = 3):
    key = os.environ.get("COVERR_API_KEY")
    if not key:
        raise RuntimeError("Set COVERR_API_KEY environment variable first.")
    url = f"https://api.coverr.co/videos?query={urllib.parse.quote(query)}&page_size={limit}&urls=true"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {key}",
            "User-Agent": "Mozilla/5.0 AntigravityMedia/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    hits = data.get("hits") or data.get("videos") or []
    return [
        {
            "id": h.get("id"),
            "title": h.get("title"),
            "duration": h.get("duration"),
            "mp4": (h.get("urls") or {}).get("mp4") or (h.get("urls") or {}).get("mp4_download"),
        }
        for h in hits[:limit]
    ]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: icon <prefix:name> | polyhaven <hdris|textures|models> [query] | coverr <query> [limit]")
        sys.exit(1)
    mode = sys.argv[1].lower()
    if mode == "icon":
        print(get_icon_url(sys.argv[2]))
    elif mode == "polyhaven":
        t = sys.argv[2] if len(sys.argv) > 2 else "hdris"
        q = sys.argv[3] if len(sys.argv) > 3 else ""
        print(json.dumps(search_polyhaven(t, q), indent=2))
    elif mode == "coverr":
        q = sys.argv[2] if len(sys.argv) > 2 else "technology"
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        print(json.dumps(search_coverr(q, n), indent=2))
    else:
        print(f"Unknown mode: {mode}")
        sys.exit(1)
