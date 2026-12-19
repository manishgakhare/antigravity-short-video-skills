---
name: hindi-docu-shorts
description: >-
  Create >1 min (75s-105s) vertical 9:16 Hindi medical & human-body documentary
  collage Shorts featuring 4 visual worlds (dark painterly plates, ruled archival
  parchment flat-lays, chalkboard anatomy, pure-black 2D vector explainer animations),
  top-left editorial chapter headers, strict vo_chunks_manifest sync, real creator
  proof Polaroids, -14 LUFS clean audio mix, and high-CTR cover thumbnails. Use
  whenever Manish asks for a >1 min documentary Short ("Ep 4+", "docu style",
  "meanwhilefact style", "hindi-docu-shorts").
---

# Hindi Documentary Collage Shorts Blueprint (>1 Min, `9:16`)

This skill preserves the complete **`>1 min` 2.5D Documentary Collage** architecture built for `examples/why-kidney-silent-failure/`.
For each new episode, create `<PROJECT_ROOT>\<topic-slug>\` and copy/adapt the reference scripts in `examples/why-kidney-silent-failure/`.

## 1. Story, Tone & Mandatory Creator Signature (`75s–105s`)

Write `SCRIPT_TEXT` in calm, gripping Hindi investigative-documentary narration (`"कभी सोचा है..."` curiosity-gap opener -> lived story -> body mechanism -> myth vs upside-down truth -> personal proof -> actionable advice -> warm CTA + bookend loop):
1. **0.00s Atmospheric Midnight / Human Mystery Hook:** Immediate scene setting + relatable human mistake or shock fact (`0` dead air).
2. **Relatable Everyday Mistake / Scale:** Zoom out from 1 home / 1 lab report to lakhs of families in India + quantified `10x10` or split-flap metric.
3. **`[?]` Reset Beat:** Blank archival parchment + `[?]` postage stamp pausing to ask the central mystery question.
4. **Inside the Body (Chalkboard -> Pure-Black `2D` Vector Diagram):** Move from organ overview into clean step-by-step vector animation explaining the hidden mechanism (`1, 2, 3`).
5. **The Missing Signal / Why Silent:** Highlight the exact anatomical reason symptoms stay hidden until late.
6. **Myth Slashed + Upside-Down Balance Scale:** Confront the common fear/excuse (`MYTH / FEAR` hang-tag + red X slash), then tip the brass scale to the true risk vs safety.
7. **Real Creator Proof (`<USER_HOME>\Dailysis Images`) — When Topic Fits:** Only display Manish's real GPS-cropped Polaroid photos when relevant to kidney/dialysis/transplant episodes — **never** pad non-kidney episodes with forced personal speeches. Keep *"Not a doctor / consult your doctor"* disclaimers in Description/Bio to save watch time & TTS credits.
8. **Actionable Shield & Zero-Fluff Close:**
   - Clear medical test/prevention step + `"doctor se salah lein"` in **1 crisp line**.
   - Close directly on a **tight 2-second comment question/loop hook** (e.g., `"क्या आप नया ब्लेड चेक करते हैं? कमेंट में बताओ!"`) — **no** spoken *"Like/Subscribe"* begging or *"Dialysis-Free India"* slogans so retention holds cleanly and TTS credits stay lean. Keep narration continuous (`max_sil=0.10s`, no drawn-out `...` breaks).

## 2. Voice-First Generation & Exact Chunk Audit

- **Default ElevenLabs Voice ID (Ep 4+):** `F8IvasoAdpDhOjLm5YBm` (`eleven_multilingual_v2`, `stability=0.34`, `similarity_boost=0.84`, `style=0.58`, `use_speaker_boost=True`).
- **API Key Hygiene:** Load `ELEVENLABS_API_KEY` from `.env` via `dotenv` (`encoding="utf-8-sig"`). Never hardcode keys or commit `.env`.
- **Pause tightening (`tighten_pauses`):** Strip leading silence so `0.00s` starts cleanly; clamp long gaps (`max_sil=0.22`).
- **Mandatory Chunk Sync Verification:** Before running the full MP4 encode:
  1. Generate `vo_chunks/` + `vo_chunks_manifest.json`.
  2. Listen to boundary chunks (`vo_chunks/chunk_XX.wav`) to verify the exact millisecond start of every sentence and phrase.
  3. Lock `CUT_TIMES`, `hero_reveal_t`, `2D` sub-mode switches, stamps, and audio SFX to the **verified** spoken timestamps (`±0.08s`). Never guess timings by word count alone!

## 3. Visual Assets (`Flow` + Procedural)

- **Painterly `9:16` Plates (`ASSETS_DIR`):** Bedroom night/sunrise bookend, away-facing doctor desk, chalkboard organ plate, contextual close-ups. `load_plate()` strips outer `8.5%` edges so corner AI watermarks are cleanly removed without blurring.
- **Cutout Archival Props:** Isolated objects (`prop_brass_scale.png`, `prop_india_map.png`, etc.) cleaned via `load_cutout()` onto **Ruled Archival Parchment (`PARCHMENT_BASE`)**.
- **Top-Left Editorial Chapter Headers (`draw_chapter_header`):**
  - Strictly top-left (`x0=68, y0=128`), `max_text_w = W - x0 - 68` auto-fit.
  - Crimson `01..10` index + tracked uppercase label + hairline + bold condensed `Impact` setup line + two-stop vertical gradient punchline (`G_BLUE`, `G_CYAN`, `G_RED`, `G_GOLD`).
  - **No competing bottom subtitles** — keep lower canvas clear for diagrams, Polaroids, Hang-Tags, and Poll Cards.

## 4. Clean Audio Mix & Loudness (`-14 LUFS`, Peak Safe)

- **Clean Tail & Silence Floor:** Fade last `0.35s` of VO cleanly; attenuate silence floor (`np.abs(vo) < 0.008 *= 0.25`) so dynamic normalization never pumps room hiss.
- **Soft Low-Level Bed:** Keep ending sunrise C-major pad gentle (`0.015`, fading out by `DUR - 0.50s`), smooth filtered cut whooshes (`12`-sample box filter), crisp SFX ticks at exact visual events.
- **2-Pass Encode Filter:** `volume=4.0dB,alimiter=limit=0.84:attack=5:release=50:level=disabled` -> 2-pass `loudnorm=I=-14:TP=-1.5:LRA=9:linear=false` -> trailing safety `alimiter=limit=0.83:attack=3:release=50:level=disabled`.
- **QC Checks Before Delivery:**
  1. `python build_story_master.py --check` -> visually inspect `verify_pipeline_sheet.jpg` + critical sync sheet across transitions.
  2. After final render (`-vf noise=alls=4:allf=t`, `libx264 -crf 17`, `aac 192k`), run `ffprobe` + `ebur128=peak=true` (`Peak <= -1.4 dBFS`), extract key sync frames + ending WAV from the final MP4 and verify visually + aurally.

## 5. YouTube / Instagram Publishing Defaults

- **Category:** `Education`
- **Altered or synthetic content / AI Info:** `Yes` (stylized AI art + ElevenLabs voiceover; real hospital proof photos clearly labeled inside the video).
