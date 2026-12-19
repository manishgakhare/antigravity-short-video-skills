---
name: hindi-docu-shorts
description: Produce clean dark-editorial educational YouTube Shorts (9:16) and explainer videos (16:9) with denoised voiceover, labeled medical/data badges, and unique Stickman B-roll PiP cards.
---

# Hindi Docu Shorts Skill

## Core Quality Rules
1. **Clean Denoised Audio Only:** Apply `highpass=f=80,afftdn=nf=-28,loudnorm=I=-14:TP=-1.5:LRA=11` to voiceover tracks. Avoid harsh SFX or background hiss.
2. **Dark Editorial Layout:** Deep slate/navy backdrop (`#0b1220`) with translucent illustration plates on the right and bold left-side content cards.
3. **No Empty Shapes or Floating Lines:** Every badge must display a real label and numeric value (never blank circles or unexplained pointer arrows).
4. **Locked PiP B-Roll Cards:** Wrap each Stickman B-roll image/clip and its pill badge inside one container so labels never detach from the frame.
5. **Fresh Visuals Per Episode:** Never recycle B-roll clips from earlier episodes.
6. **Mandatory Visual QA:** Always run `npx hyperframes lint`, capture a multi-chapter `contact-sheet.jpg`, verify the rendered MP4 with `ffprobe`, and inspect frames before publishing.
