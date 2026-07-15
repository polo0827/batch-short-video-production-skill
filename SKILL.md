---
name: batch-short-video-production
description: General-purpose workflow for batch-producing vertical short videos from a material library. Use when Codex needs to inspect many video clips, identify what each clip expresses, select 3-5 usable clips per finished video, create topics and scripts before editing, design captions/function labels/voiceover/SFX/BGM, generate optional AI images or example diagrams, and render platform-ready videos for Douyin, WeChat Channels, Xiaohongshu, TikTok, Reels, or Shorts across industries such as sports training, education, local business, product review, events, corporate brand, and knowledge explainers.
---

# Batch Short Video Production

Use this skill to turn a folder of raw video materials into multiple short-form videos with clear topics, scripts, captions, labels, music, and export notes.

## Non-Negotiables

1. Analyze the material library before writing scripts.
2. Write a script and storyboard before editing. Do not start by simply stitching clips together.
3. Use only user-owned, licensed, public-domain, or commercially usable external assets.
4. Use AI-generated images or diagrams when an explanation needs a clean visual, but keep real footage as the subject when the user's footage is the main proof.
5. Keep captions readable on phones: no gray text boxes by default, preserve bottom safe area, distinguish ordinary subtitles from key claims with font size, weight, and color.
6. Keep BGM below voiceover. Speech clarity wins over atmosphere.
7. Export an edit note for every finished video, including source clips, selected time ranges, captions, transitions, SFX, music, generated assets, and export parameters.

## Workflow

1. **Inventory**
   - Run or adapt `scripts/analyze_videos.py` to list duration, resolution, frame rate, orientation, codec, and file paths.
   - Run or adapt `scripts/create_contact_sheets.py` when visual skimming is needed.
   - Create asset tags: subject, action, emotion, scene, usable segment, weakness, privacy risk, and best use.

2. **Planning**
   - Pick an industry preset from `references/industry-presets/`.
   - Build a batch plan with `templates/batch-plan-template.md`.
   - For each finished video, choose 3-5 raw clips unless the brief says otherwise.
   - Define the promise, audience, opening hook, proof clips, key message, and closing memory point.

3. **Script First**
   - Fill `templates/video-script-template.md`.
   - Make each row include: time range, footage, narration, on-screen subtitle, function label, transition, SFX, and visual treatment.
   - Keep the first 3 seconds strong. Avoid long setup, generic explanation, and repeated "why" before showing proof.

4. **Edit**
   - Follow the script timeline, then refine rhythm from the footage.
   - Prefer clean cuts, match cuts, motion wipes, speed ramps, whip pans, subtle flash, and graphic reveals.
   - Avoid template-like transition images, cheap stickers, excessive shake, medical claims, and overpromising outcomes.
   - Use generated images only when they clarify a concept better than rough overlays on real footage.

5. **Audio**
   - Put voiceover first, then BGM, then SFX.
   - Use short prompt sounds for captions, labels, hits, switches, and logo reveals.
   - Lower music under narration and automate dips during dense speech.

6. **Output**
   - Export platform version: usually 9:16, 1080x1920, H.264 MP4, 25 or 30 fps.
   - Write `edit_notes.md` from `templates/edit-notes-template.md`.
   - Include licensing notes for all external music, SFX, fonts, stock footage, and generated images.

## Reference Routing

- For the full sequence, read `references/core-workflow.md`.
- For the script-before-editing rule, read `references/script-first-rule.md`.
- For material tagging, read `references/asset-analysis.md`.
- For captions, labels, transitions, pacing, and visual polish, read `references/editing-style-guide.md`.
- For BGM, voiceover, and SFX, read `references/audio-guide.md`.
- For copyright and privacy, read `references/licensing-guide.md`.
- For an industry, read the closest file under `references/industry-presets/`.

## Helper Scripts

- `scripts/analyze_videos.py`: create a machine-readable inventory from a source folder.
- `scripts/create_contact_sheets.py`: create skim sheets for quick visual selection.
- `scripts/render_video.py`: wrapper for rendering a HyperFrames project.

## Default Video Style

Use a clean, modern, brand-safe short-video style:

- vertical 9:16 composition;
- fast proof in the first 1-2 seconds;
- one idea per video;
- visible subject, uncluttered graphics;
- captions with no opaque gray boxes unless required for legibility;
- key labels in orange, blue, or a brand accent;
- transitions motivated by motion or concept, not decorative templates;
- music that supports narration rather than competing with it.
