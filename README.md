# Antigravity Short Video Skills

> **Open-source AI short-form & long-form video production skills for Google Antigravity.**  
> Used to build **82+ live YouTube Shorts & 16:9 explainer guides** on **[@dialysis2transplant](https://www.youtube.com/@dialysis2transplant)** with voiceover-synced GSAP motion graphics, Stickman B-roll, and high-CTR thumbnails.

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![YouTube: @dialysis2transplant](https://img.shields.io/badge/YouTube-82%2B%20Live%20Videos-dc2626.svg)](https://www.youtube.com/@dialysis2transplant)
[![Zero Secrets](https://img.shields.io/badge/Security-No%20API%20Keys%20%7C%20No%20MP4s-38bdf8.svg)](#security)

---

## Featured Viral Skill: Zack D Films–Style 3D Shorts
- **[`zack-3d-short`](skills/zack-3d-short/SKILL.md)** — High-retention realistic 3D story Shorts built in **Blender** (no paid AI video!): human rigs, ARKit face keys, 12–15 fast cinematic cuts, denoised `-14 LUFS` narration & bold `9:16` captions.

## Featured Live Examples (Made With These Skills)

- [Creatinine Report Kaise Padhein? | 5 Important Numbers (16:9 Guide)](https://www.youtube.com/watch?v=WkAZKCMXDvk)
- [Dialysis Patient Complete Guide | Paani, Diet, AV Fistula Ke 5 Rules (16:9 Guide)](https://www.youtube.com/watch?v=s03dwlH_PvA)
- [Creatinine Report Ka Dard Aur Hausla | Shayari (9:16 Short)](https://www.youtube.com/shorts/U95nPR8wPvY)
- **Full searchable gallery (82 videos):** [`videos.json`](videos.json) · [`index.html`](index.html)

---

## How The Pipeline Works (5 Steps)

1. **Script & Denoised VO** → Clean voiceover (`-14 LUFS`, zero background hiss)
2. **Word Alignment** → Exact millisecond timestamps (`word_alignment.json`)
3. **[`vo-sync-highlights`](skills/vo-sync-highlights/SKILL.md)** → Typewriter reveals, crisp bottom underlines, active card focus
4. **[`hindi-docu-shorts`](skills/hindi-docu-shorts/SKILL.md)** → Dark editorial plates, labeled data badges, unique Stickman PiP B-roll
5. **[`stickman-thumbnail-kit`](skills/stickman-thumbnail-kit/SKILL.md)** → Bold `16:9` & `9:16` viral thumbnails rendered via HyperFrames

### Copy-Paste Prompt (Try It in Antigravity)
```text
Use hindi-docu-shorts, vo-sync-highlights, and stickman-thumbnail-kit to create a 3-minute 16:9 explainer video on "<YOUR TOPIC>" with denoised voiceover, labeled data badges, unique Stickman B-roll PiPs, word-synced highlights, and matching 16:9 + 9:16 thumbnails.
```

---

## Quick Start (Install in 60 Seconds)

```powershell
git clone https://github.com/manishgakhare/antigravity-short-video-skills.git
Copy-Item -Recurse .\antigravity-short-video-skills\skills\* "$env:USERPROFILE\.gemini\config\skills\" -Force
```

---

## Security & License

- **Zero API keys**, zero `.env` files, and zero heavy `.mp4`/`.mp3` files.
- **MIT License** — free to use, fork, and customize. **Star this repo** if it helps you create faster videos!

> **Keywords:** `antigravity short video skill`, `zack d films style 3d shorts`, `blender 3d youtube shorts`, `high retention shorts`, `google antigravity skills`, `youtube shorts automation`, `ai video workflow`, `hyperframes gsap template`, `hindi documentary shorts`, `high ctr thumbnail generator`, `dialysis2transplant`
