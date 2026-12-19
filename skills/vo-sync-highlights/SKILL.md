---
name: vo-sync-highlights
description: Synchronize GSAP typewriter reveals, crisp bottom underlines, and active card highlights directly to narrator word-level timestamps in HyperFrames compositions.
---

# VO-Sync Highlights Skill

## Workflow
1. Generate word-level alignment JSON (`[{ "word": "...", "start": 0.0, "end": 0.24 }]`).
2. Group words into sentence beats and map exact timestamps for:
   - **Title typewriter reveal:** `clip-path: inset(0 100% 0 0)` → `inset(0 0% 0 0)`.
   - **Bottom underline bar:** Separate `6px` solid bar placed *cleanly below* the heading (prevents muddy overlap with Devanagari matras).
   - **Spoken keyword highlight:** Crisp `border-bottom: 4px solid` triggered when the narrator says the exact word.
   - **Active card focus:** Smoothly highlight the currently explained row/chip (`scale: 1.018`, bright border) and settle back as the next point begins.
3. Keep all text strictly inside fixed panel bounds with `text-anchor="middle"` on SVG chart labels.
