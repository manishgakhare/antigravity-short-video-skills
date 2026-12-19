---
name: zack-3d-short
description: Build high-retention Zack D Films-style realistic 3D story Shorts in Blender (no paid AI video required) with human rigs, facial expressions, room sets, smooth dolly camera, voice sync, and bold captions.
---

# Zack D Films-Style 3D Short Skill

## Why It Gets High Retention
- **Instant visual hook (0–2s):** Open mid-action on a relatable human moment inside a realistic 3D room.
- **Fast cinematic cuts (12–15 shots):** Alternate wide, over-the-shoulder, tight facial close-up, and prop close-up every 2–4 seconds.
- **No AI video warping:** Real 3D geometry, consistent character face/outfit, planted feet, natural arm swing, blinks, and lip-sync jaw motion.

## Free / Open-Source Stack
- **3D Engine:** Blender (Cycles or fast EEVEE render)
- **Characters:** MPFB2 human rigs with ARKit facial shape keys & lip-sync
- **Rooms & Props:** Poly Haven PBR assets + procedural rooms & handheld props
- **Voiceover:** Clean denoised narration (`-14 LUFS`) synced shot-by-shot
- **Captions:** Bold high-contrast mobile-safe captions timed to every spoken beat
- **Final Assembly:** FFmpeg mux + `ffprobe` & multi-frame contact-sheet QA

## Copy-Paste Antigravity Prompt
```text
Use zack-3d-short to build a realistic Zack D Films-style 3D Short in Blender about "<YOUR STORY TOPIC>" with 12-15 fast cinematic shots, consistent character rig, expressive face keys, denoised -14 LUFS narration, and bold vertical 9:16 captions.
```
