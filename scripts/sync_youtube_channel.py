"""
Fetch public Long Videos and Shorts from a YouTube channel via yt-dlp
and build a categorized videos.json for GitHub Pages (zero API keys needed).

Usage:
    python scripts/sync_youtube_channel.py @yourhandle videos.json
"""

import json
import subprocess
import sys
from pathlib import Path


def classify(title: str):
    t = title.lower()
    if any(k in t for k in ("transplant", "cadaver", "notto", "ztcc", "sotto", "organ donation", "blood group", "abo-incompatible")):
        return "Transplant & Donation", "#10b981", "Organ transplant process, clearance & recovery"
    if any(k in t for k in ("dialysis", "fistula", "dialyzer", "pmndp")):
        return "Dialysis & Fistula", "#0ea5e9", "Dialysis rules, AV fistula care & survival guides"
    if any(k in t for k in ("creatinine", "kidney", "ckd", "painkiller", "hepatitis", "egfr", "urea")):
        return "Kidney & Lab Reports", "#e11d48", "Lab reports, kidney science & health awareness"
    if any(k in t for k in ("poverty", "salary", "50,000", "jobs", "goldman", "layoffs", "finance")):
        return "Finance & Reality", "#d97706", "Personal finance, career shifts & real-world stories"
    if any(k in t for k in ("gemini", "shadowbanned", "youtube shorts", "instagram", "ai ", "vfx", "paper craft")):
        return "AI, Tech & VFX", "#7c3aed", "AI tools, creator tips & cinematic VFX workflows"
    if any(k in t for k in ("rap", "ganpati", "diwali", "bhajan", "durga", "bappa", "dance", "birthday")):
        return "Music & Devotional", "#db2777", "Music videos, devotional visuals & festival specials"
    return "Life, Sports & Fun", "#0f766e", "Personal stories, sports moments & entertainment"


def fetch_tab(handle: str, tab: str, kind: str) -> list:
    url = f"https://www.youtube.com/{handle}/{tab}"
    proc = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", url],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    data = json.loads(proc.stdout)
    items = []
    for e in data.get("entries") or []:
        vid = e.get("id")
        if not vid:
            continue
        title = (e.get("title") or "").strip()
        cat, color, about = classify(title)
        items.append({
            "id": vid,
            "title": title,
            "type": kind,
            "category": cat,
            "color": color,
            "about": about,
            "youtube_url": f"https://www.youtube.com/shorts/{vid}" if kind == "Short" else f"https://www.youtube.com/watch?v={vid}",
            "thumbnail": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg",
            "views": e.get("view_count"),
        })
    return items


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python scripts/sync_youtube_channel.py @channelhandle [videos.json]")
        sys.exit(1)
    handle = sys.argv[1] if sys.argv[1].startswith("@") else f"@{sys.argv[1]}"
    out_file = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("videos.json")

    all_items = fetch_tab(handle, "videos", "Long Video") + fetch_tab(handle, "shorts", "Short")
    for idx, item in enumerate(all_items, start=1):
        item["plate"] = f"{idx:02d}"

    out_file.write_text(json.dumps(all_items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(all_items)} entries to {out_file}")


if __name__ == "__main__":
    main()
