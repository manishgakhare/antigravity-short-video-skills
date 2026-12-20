---
name: viral-retention-engine
description: Research-backed viral short-form video system combining orienting-response pattern interrupts, eye-tracking dual-coding subtitles, F-pattern top-left headlines, high-contrast WCAG palettes, 9:16 safe zones, and 2-4s beat pacing using live media APIs.
---

# Viral Retention Engine (Research-Backed Shorts & Reels)

## 1. The 0-2 Second Scroll-Stopper (Orienting Response)
Every Short MUST trigger the brain's involuntary *"what-is-it?"* reflex within the first 1.5 seconds:
- **Motion onset on frame 1:** Fast zoom, 3D slam-in, or live moving clip (no static fade-ins).
- **High-contrast color flip:** Instant contrast shift (e.g., dark video to warm Kraft paper `#E6D5B8`).
- **Human face / action:** Expressive face, hands, or recognizable object immediately visible.
- **Self-relevant hook:** Address the viewer directly (*"आपके परिवार के लिए..."*, *"If you have..."*).

## 2. Beat Pacing (Reactive Visual Scanning)
- Change the visual stimulus **every 2-4 seconds** (moving video clip, photo cut, sticker pop, color flip, 3D tilt, or card slam).
- Combine sources dynamically: **Pixabay/Coverr** moving video + **Unsplash** editorial photos + **GIPHY** short reaction stickers + **Iconify** SVG stamps + **Kraft paper** texture.
- Open a curiosity loop in the first 5 seconds; resolve it in the second half.

## 3. Typography & Dual-Coding (Fastest Motion Readability)
- **Weight:** Bold / Extra-Bold Sans-Serif (`700-900`).
  - English/Hinglish: `Montserrat ExtraBold`, `Poppins ExtraBold`, `Inter Black`.
  - Hindi: `Nirmala UI Bold`, `Noto Sans Devanagari Black`, `Mukta ExtraBold`.
- **Sizes (`1080x1920`):**
  - Top-Left Hook Headline: **`80-105px`** (2-4 words per line, max 2 lines).
  - Live Spoken Subtitles: **`52-68px`** (max 3-5 words visible at once, word-synced).
  - Labels/Badges: **`24-30px`**.
- **Power-word rule:** Highlight **only 1-2 words** per frame in accent color. Max 6-8 words visible at once.

## 4. High-Contrast Color System (`>= 7:1` Ratio)
- **Dark Video / Navy (`#0B1220`):** White (`#FFFFFF`) body + **Yellow (`#FACC15`)** key word, **Emerald (`#34D399`)** proof/safe, **Coral/Red (`#EF4444`)** warning/stop.
- **Warm Kraft Paper (`#E6D5B8`):** Charcoal Ink (`#171512`) body + **Crimson (`#B91C1C`)** warning, **Deep Emerald (`#047857`)** solution.
- Always back text on moving video with a `3-6px` dark stroke + shadow or solid pill card.

## 5. Strict `9:16` Safe Zones (`1080x1920`)
- **Top-Left Hook Zone (F-pattern):** `top: 120-420px`, `left: 56px`.
- **Live Subtitle Anchor:** `y: 1050-1360px` (center-lower reading loop).
- **Keep completely clear (UI dead zones):**
  - Top `~100px`
  - Bottom `~320px` (captions, channel name, progress bar)
  - Right edge `~140px` (like, comment, share icons)

## 6. Clean Audio & QA Gate
- Studio-clean denoised voiceover (`highpass=f=80,afftdn=nf=-28,loudnorm=I=-14:TP=-1.5:LRA=11`), zero dead silence or harsh hiss.
- Mandatory verification before delivery: `hyperframes lint` (0 errors) + `ffprobe` + 9-frame visual contact sheet inspection.
