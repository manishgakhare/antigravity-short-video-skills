---
name: hindi-story-shorts
description: >-
  Create vertical 9:16 Hindi 1st-person POV cautionary and story YouTube Shorts
  following Manish's master pipeline (Kraft paper textures, floating 3D Flow props,
  Veo 9:16 B-roll, ElevenLabs pause-tightened voiceover, word-synced English
  kinetic headlines, Hindi Devanagari ASS subtitles, procedural ECG/timer/check
  overlays, heartbeat/ICU/hope-pad/whoosh SFX mix, -14 LUFS loudness, and stacked
  dual-color thriller thumbnail). Use whenever the user asks for a Hindi story
  Short, kidney/dialysis POV Short, "next topic" for Shorts, or references
  build_story_master.py or hindi-story-shorts.
---

# Hindi POV Story Shorts Blueprint

This skill preserves the complete production pattern from `examples/stage4-fistula-mistake/`.
For every new Short, create a fresh folder `<PROJECT_ROOT>\<topic-slug>\` and adapt
the reference scripts in `examples/stage4-fistula-mistake/`.

## 1. Story & Script Structure (`35–48s`, High-Emotion Suspense Hindi 1st-Person POV)

Write `SCRIPT_TEXT` like a **gripping midnight thriller / emotional confession** (first-person `"मैंने ये गलती की, आप मत करना"` tone) — **always build and approve the dramatic voiceover FIRST before creating Flow visuals**:
1. **0.00s Midnight Suspense Hook (First 3s for Maximum Retention):** Open directly at `0.00s` (zero greeting, zero dead air) using either:
   - **Real Personal Proof Hook (`<USER_HOME>\Dailysis Images`):** Fast `0.5s` Ken Burns flash-cuts of Manish's real dialysis/transplant journey photos (`2021–2026`), automatically **cropping out bottom-left GPS/Lat-Long watermarks** (`>15%` bottom crop or zoom `>=1.18x`) and applying `ImageOps.exif_transpose` — avoid raw intubation/shirtless wound shots (`20260706_*`) on IG/FB to prevent sensitive-content downranking; use covered dialysis chair selfies + recovery smiles (`9 Apr 2026` transplant win) for platform-safe emotional shock!
   - **OR Moving 9:16 B-Roll / Ken Burns Scene:** Dramatic immediate danger visual so viewers stay hooked wondering *"what happens next?"*.
2. **Blame / Warning (2–4s):** Personal confession + viewer stake (`"सच बताऊँ... ये मेरी अपनी गलती थी, जो आपकी भी..."`).
3. **Hidden Signals / Setup (3–4s):** The quiet clues the body gave earlier before the crash.
4. **Overconfidence / Mistake (3–4s):** Relatable denial (`"दर्द तो है ही नहीं... बस गैस होगी!"`).
5. **Emotional Regret + Silent Fact (4–6s):** `"काश मैं समझ जाता..."` + **one real fact/number** (e.g., `"70% चुपचाप ख़त्म, बिना एक दर्द दिए"`).
6. **Climax & Doctor's Gut-Punch (6–8s):** Emergency spike + doctor's heartbreaking line (`"सिर्फ 6 महीने पहले... तो आधी बच जाती"`).
7. **Raw Reality + CTA + Seamless Loop (5–6s):** Honest emotional reality, urgent warning, `"comment में बताओ..."`, **series CTA (`"पार्ट टू के लिए फॉलो और सब्सक्राइब कर लो!"`)**, and a cliffhanger ending (`"वरना..."`) looping seamlessly into `0.00s`.

## 2. Voiceover First & Timing (`examples/stage4-fistula-mistake/generate_story_vo.py`)

- **Create & verify the story voice BEFORE generating Flow props or B-roll** so every cut, emotion, and visual prompt matches the exact spoken rhythm.
- **TTS engine:** ElevenLabs `eleven_multilingual_v2` (default `VOICE_ID = "P1bg08DkjqiVEzOn76yG"`, expressive story settings `stability=0.24`, `similarity_boost=0.82`, `style=0.68`, `use_speaker_boost=True`, using `...`, `—`, `!` for dramatic suspense).
- **API Key security:** Always read `ELEVENLABS_API_KEY` from the environment or a `.gitignore`d `.env` file (`encoding="utf-8-sig"` on Windows). Never hardcode API keys in committed files.
- **Pause tightening (`tighten_pauses`):** Strip leading silence (`0.00s` instant hook) and trim internal silences `>0.22s` down to `0.11s` with smooth midpoint crossfades.
- **Chunk manifest (`slice_chunks`):** Split `story_vo.wav` into `vo_chunks/` and write `vo_chunks_manifest.json` so every cut, English kinetic word, and Hindi ASS caption syncs cleanly to spoken timestamps.

## 3. Visual Assets via Google Flow (`flow-auto`)

1. **7 Isolated 3D Props (`gen_story_props.py`):**
   - `flow-auto generate create flow-text-to-image --aspect-ratio 1:1 --model nano-banana-2 --outputs 1 --folder <slug>-props`
   - Pass `--new-project` **only on index 1**.
   - Prompt each prop as cleanly isolated on a **pure solid white studio background**, centered with margin, no text/watermarks.
   - `build_story_master.py` flood-fills white out (`extract_prop_cutout`) and caches PNG cutouts in `cached_props/`.
2. **7 Vertical 9:16 B-Roll Clips (`gen_story_broll.py`):**
   - `flow-auto generate create flow-text-to-video --aspect-ratio 9:16 --model veo-3.1-lite --resolution 720p --outputs 1 --folder <slug>-broll`
   - Clean Flow watermark with `flow-auto clean <clip> --mark flow -o <tag>_clean.mp4`.
3. **Optional Die-Cut Stickers (`create_story_stickers.py`):**
   - Procedural white-bordered stickman + sign stickers in `stickers/`.

## 4. Master Assembly & Motion Pattern (`examples/stage4-fistula-mistake/build_story_master.py`)

- **Canvas & Pacing:** `1080×1920`, `30 FPS`. Cut every **`1.3s–2.3s`** (`CUT_TIMES`) with a **`0.16s` vertical slide wipe** (`WIPE_DUR`).
- **Alternating Visual Rhythm:** Alternate between **3 procedural Kraft paper bases** (`PAPER_CRISIS`, `PAPER_TAN`, `PAPER_HOPE`) with floating/bobbing 3D props (`paste_floating` + `ease_pop`) and **7 Veo B-roll clips** (`BrollReader`), all under `VIG_OV` (top/bottom scrims + soft vignette — **never** draw a `crease_x` vertical white line across frames).
- **Dual-Language Text:**
  - **Top:** Word-synced uppercase English kinetic headlines (`draw_kinetic_words` using `ariblk.ttf`, active word highlighted inside a colored rounded pill).
  - **Bottom:** Hindi Devanagari ASS subtitles (`story_subtitles.ass`, `Nirmala UI`, size `76–78`, `MarginV=275`, styles `BigWhite`, `BigYellow`, `BigRed`, `BigGreen`).
- **Procedural Story Overlays:** `draw_ecg_pulse`, `draw_timer_bar`, `draw_red_x_cross`, `draw_vector_check_badge`, `draw_comment_pill`, `draw_alert_flash`.
- **Procedural Audio Mix (`build_audio_mix`):** Layer `story_vo.wav` with:
  - Tension heartbeat pulse (`0.62s` period) during crisis/setup (and returning on the final loop beat)
  - Subtle `920 Hz` ICU beeps during hospital/emergency moments
  - Warm C-major pad (`261.63 / 329.63 / 392.00 Hz`) during resolution/safe outcome
  - Crisp `0.14s` whip/whoosh SFX at every cut in `CUT_TIMES`
- **Mandatory QC before final render:**
  1. `python build_story_master.py --check-props` → visually inspect `verify_props_sheet.jpg` (clean cutouts, no stray white islands or clipped edges).
  2. `python build_story_master.py --check` → visually inspect `verify_pipeline_sheet.jpg` and full-res `check_*.png` frames (no overlapping captions/props/headlines).
  3. Final encode (`python build_story_master.py`): `libx264` (`-preset fast`, `-crf 17`, `yuv420p`), AAC `192k`, transparent peak limiting (`volume=8.5dB, alimiter=limit=0.84:attack=5:release=50:level=disabled`) + 2-pass `loudnorm=I=-14:TP=-1.5:LRA=9` so the rendered MP4 actually lands right on `-14 LUFS`.

## 5. Viral Cover Thumbnail (`examples/stage4-fistula-mistake/make_viral_thumbnail.py`)

- Vertical `9:16` dark-teal & crimson atmospheric background with clean dark negative space in the top ~38%.
- Top dark-teal scrim + crimson glow behind headline zone.
- Stacked condensed `Impact` headline (`v_stretch` `1.14–1.20`, heavy black stroke, `3.0°` tilt, 3D drop shadow):
  - Line 1: Golden yellow gradient (`FISTULA TALA?` style short 2-word hook)
  - Line 2: Pure white + fiery red-orange split (`SIDHA ICU?` style punch)
  - Tapered crimson brush swipe underline underneath.

## Reference Files

See [examples/stage4-fistula-mistake/](examples/stage4-fistula-mistake/) for the complete working reference scripts, subtitle stylesheet, and chunk manifest.
