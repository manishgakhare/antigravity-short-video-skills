---
name: infinite-canvas-story
description: Continuous single-canvas Remotion camera-pan/zoom storytelling Shorts with literal human visuals, GTA/comic-editorial Flow AI art, 3D anatomy B-roll, SVG spotlight highlights, and Double-Hook (Hook + Mid Re-Hook) retention. Trigger whenever Manish asks for continuous camera movement, single-page canvas, story-driven Shorts, or references infinite-canvas-story.
---

# Infinite Canvas Story — Manish's Continuous Camera & Story Pipeline

## 1. Core Philosophy (Story + Continuous Camera, NOT Random Cuts)
- **Human Story First:** Never deliver dry textbook facts. Frame every topic around a real/relatable human character's emotional journey (e.g., patient facing failure -> crisis -> doctors/science -> twist -> triumph).
- **Double-Hook Retention Loop:**
  - **Hook 1 (`0–3.5s`):** Immediate visual + curiosity/shock hook.
  - **Mid Re-Hook (`~45–55%`):** A sudden twist or obstacle (*"Par teesre din achanak..."*) so retention spikes again before the climax.
- **One-Page Infinite Canvas Illusion:**
  - Instead of jarring hard cuts between disconnected slides, place scenes on a **continuous Remotion world canvas** (panning/zooming smoothly with `interpolate()` + `Easing.bezier(0.25, 0.1, 0.25, 1)` across `scale`, `translateX`, `translateY`), or connect plates with seamless directional camera slides/zooms so it feels like **one single living page**.
- **Anatomical / Subject Camera Locking:**
  - When the voiceover mentions a specific part (e.g., *"vein"*, *"artery"*, *"kidney"*, *"5 cm cut"*), **do NOT stay zoomed out** — smoothly **pan & zoom the camera directly onto that exact coordinate** on the anatomy image, draw an animated **SVG circle / arrow spotlight** around it, and pop the concise label right beside it.

## 2. Literal Visual Mapping (Every Spoken Beat = Exact Visual)
- Say *"patient / mareez"* -> Show human character in GTA/comic-editorial or realistic style (Flow `nano-banana-pro`).
- Say *"Delhi AIIMS / hospital"* -> Show recognizable hospital/OR visual or official clipping.
- Say *"5 cm cut"* -> Show 5-cm surgical incision line on abdomen + glowing anatomy.
- Say *"blood group mismatch"* -> Show two blood-type cards/bags clashing (`A+ ❌ B+`).
- Say *"vein / artery / kidney"* -> Camera glides & zooms directly onto that exact vessel/organ with glowing highlight ring + text callout.
- Say *"7.8 -> 0.9"* -> Animated graph / split-flap counter on the same canvas.

## 3. Visual Style & Asset Rules
- **Style Mix:** Comic / GTA-editorial character art + 3D anatomy plates + Flow AI Veo 3.1 B-roll + clean graphs + bold condensed / kraft editorial text.
- **Zero Watermarks:** Always clean Flow/Gemini marks (`flow-auto clean` or Laplace inpainting — never square patches or destructive cropping).
- **Audio:** ElevenLabs Voice ID `FZkK3TvQ0pjyDmT8fzIW` (`eleven_multilingual_v2`, `-14 LUFS`) with `/with-timestamps` word-level alignment (`word_alignment.json`) so every camera pan, zoom, and highlight triggers on the **exact spoken word**.
- **Engine:** Build in **Remotion** (`useCurrentFrame()`, `interpolate()`, `spring()`, `Easing.bezier()`) so camera movement across the canvas is 60/30fps smooth.

## 4. Pre-Render Checklist
1. Show Manish the **Story + Continuous Camera Map** (where Camera moves at each timestamp + Hook 1 + Mid Re-Hook) first if starting a new video.
2. Verify all plates/clips have zero watermarks (`read_file` on frames).
3. Verify every camera pan/zoom & highlight ring lands on the exact anatomical/subject coordinate.
