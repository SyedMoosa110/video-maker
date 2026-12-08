---
name: reel-producer
description: >-
  Universal autonomous Instagram Reel, TikTok & YouTube Shorts (9:16, 1080x1920,
  60fps) production workflow for ANY brand or niche: environment setup (FFmpeg,
  yt-dlp, OpenAI Whisper, HyperFrames, requests, pillow, moviepy), dynamic brand
  onboarding into style/style.md and raw/raw_media_guide.md, watermark-free B-roll
  and real-person video sourcing, Headless Chrome RGBA typography rendering,
  sub-pixel 60fps slow-zoom compositing with -14 LUFS audio, and mandatory draft
  preview approval before saving to export/.
---

# Reel Producer Skill — Universal Multi-Brand Agent Runbook

Activate this skill whenever the user asks to:
1. Set up the machine for automated video editing and media downloading.
2. Onboard a brand, product, creator, or campaign into `style/style.md` and `raw/raw_media_guide.md`.
3. Download, crop, color-grade, or normalize vertical `9:16` clips and background audio.
4. Produce, restyle, preview, or export a `1080x1920` (`60fps`) vertical reel.

---

## Phase 0: Brand Onboarding (Works for Any Brand or Niche)

1. Read `style/style.md` and `raw/raw_media_guide.md`.
2. If `[UNCONFIGURED_BRAND]` is present (fresh clone) or the user wants to switch brands:
   - Extract brand details from the user's prompt, OR ask 3–4 concise questions:
     1. **Brand / Creator Name & Niche** (e.g., *SaaS App, Coffee Brand, Fashion Store, Gym, Agency, Personal Brand*).
     2. **Reel Goal & Target Audience** (e.g., *Product launch, sales, bookings, brand awareness*).
     3. **Visual Style & Brand Colors** (e.g., *Modern Tech Neon, Minimalist Monochrome, High-Fashion Editorial Magazine, Warm Luxury, Bold Streetwear*).
     4. **Logo:** Ask them to place `logo.png` in `raw/brand/` — or offer to generate a bespoke transparent RGBA vector/AI logo into `raw/brand/logo.png`.
   - Write the customized brand guide into `style/style.md` and tailored search queries into `raw/raw_media_guide.md`, and lock them in as active rules.

---

## Phase 1: Environment Setup & Verification (`scripts/setup_environment.py`)

When asked to set up or verify tools on Windows 11, macOS, or Linux:

1. Run `python scripts/setup_environment.py --check` first (or `python scripts/setup_environment.py --install` to auto-install missing dependencies).
2. Required stack:
   - **FFmpeg & FFprobe** (`winget install --id Gyan.FFmpeg -e --silent` on Windows, `brew install ffmpeg` on macOS, `apt install ffmpeg` on Linux).
   - **HyperFrames CLI** (`npm install -g hyperframes`, verified with `hyperframes doctor`).
   - **Python Libraries:** `requests`, `pillow`, `moviepy`, `yt-dlp`, `openai-whisper`.
3. **Windows 11 Store Python Auto-Fixes (Built into `scripts/setup_environment.py --install`):**
   - Registers Python user `Scripts` folder on Windows User `PATH` so `yt-dlp` and `whisper` run globally.
   - Installs clean CPU PyTorch (`torch==2.10.0` from `https://download.pytorch.org/whl/cpu`) on non-CUDA systems to prevent `WinError 206` `MAX_PATH` failures.
   - Resolves `WinError 126` (`c10.dll` missing VC++ runtime) by installing `msvc-runtime` and adding `msvc_runtime_dll.pth` to `site-packages`.
4. Confirm all versions in the terminal (`ffmpeg -version`, `yt-dlp --version`, `hyperframes --version`, `whisper --help`, and Python imports).

---

## Phase 2: Automated Media Sourcing & Visual Watermark QA

1. Ensure `raw/clips/`, `raw/audio/`, and `raw/brand/` exist.
2. Fetch 4 high-resolution (`4K` or `1080p`) watermark-free clips matching the brand's `raw/raw_media_guide.md` beats:
   - **Product / Atmospheric B-Roll:** `yt-dlp` (`ytsearch...` with `--download-sections "*00:00:10-00:00:22"`).
   - **Real-Person / Lifestyle Editorial Footage:** Royalty-free HD stock feeds (Mixkit `720p`/`1080p` direct MP4s, Pexels, Pixabay, or verified Creative Commons `yt-dlp` clips).
3. **Subject-Aware `9:16` Cropping & Color Grading:**
   - Compute horizontal luminance centroid `cx` before cropping `16:9` clips (`crop='ih*9/16:ih:min(iw-ih*9/16,max(0,iw*cx-ih*9/32)):0'`), scale via Lanczos to `1080x1920`, `setsar=1`, `fps=60`, apply unified brand color grading, and encode H.264 (`-crf 17 -an`).
4. **Mandatory Contact-Sheet Visual Audit:**
   - Render a 4-panel contact sheet of the normalized `9:16` clips and inspect the image visually.
   - Immediately replace any clip containing `"PREVIEW"` / stock watermarks, burned-in captions, bad crops, or clashing exposure.
5. **Audio Preparation:**
   - Download a clean instrumental track matching the brand mood (`yt-dlp -x --audio-format mp3 --audio-quality 0`), trim past intro tags, and normalize to `-14 LUFS` (`48 kHz`, `320 kbps`) in `raw/audio/`.

---

## Phase 3: High-DPI Chrome RGBA Typography & 60fps Sub-Pixel Assembly

1. **Typography Overlays (`scripts/render_overlays.mjs`):**
   - Render `1080x1920` transparent RGBA PNG overlays via Headless Chrome (`puppeteer-core`) with custom brand colors (`palette.accent`, `palette.accentLight`, `palette.accentDark`, `palette.bgTint`) and locally cached Google Fonts (*Cinzel*, *Playfair Display* Upright & Italic, *Montserrat*, *Inter*).
   - Built-in layout styles (`spec.style`):
     - `classic-centered` — Centered display headline + accent divider + clean subtext + pill CTA.
     - `editorial-magazine` — Asymmetric lower-third frosted glass card with `5px` brand-accent left bar, tracked chapter index (`01 // ...`), *Playfair Display Italic* lead, and bold display headline.
2. **Sub-Pixel 60fps Compositing (`scripts/assemble_reel.py`):**
   - Uses floating-point `PIL.Image.Transform.EXTENT` (`1.00 -> 1.08` zoom + pan) with `0.8x` slow-motion frame interpolation (eliminating FFmpeg `zoompan` integer pixel jitter), smooth cross-dissolves + optional cinema light-leak pulses, automatic safe-zone clamping (`Y: 288..1536`), and 2-pass EBU R128 `-14.0 LUFS` audio (`15–20 Mbps` H.264 High Profile).

---

## Phase 4: Mandatory Draft Approval Gate -> Final Export

1. Always render drafts outside `export/` (e.g., `_drafts/preview_Reel_01.mp4` or agent scratch/artifact folder). `scripts/assemble_reel.py` blocks unapproved writes to `export/`.
2. Show the user the 4-panel storyboard image and playable draft `.mp4` path, and ask for their approval.
3. If the user asks for changes or a new style, iterate on a new draft preview first.
4. **Only after explicit user approval (`"Approve"`, `"Done"`, `"Proceed"`)**, move the approved `.mp4` into `export/`.
