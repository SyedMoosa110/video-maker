# AI Video Maker Studio — Universal Autonomous Reel Engine (Gemini, Antigravity & Multi-Agent Ready)

Turn **Google Antigravity IDE**, **Gemini CLI**, or **any AI coding agent** (**Claude Code, Cursor, OpenAI Codex, Windsurf**) into an autonomous **9:16 Vertical Short-Form Video & Instagram Reel Production Studio** for **any brand, product, creator, or industry**.

Whether you are building reels for a **SaaS startup, e-commerce store, specialty coffee shop, clothing brand, fitness gym, restaurant, real estate agency, or personal creator brand**, your AI agent handles the entire production pipeline through natural conversation:

1. **Dynamic Brand Onboarding (`GEMINI.md`):** Interviews you (or reads your prompt) to configure `style/style.md` and `raw/raw_media_guide.md` for your exact brand colors, fonts, target audience, and niche keywords.
2. **One-Command Toolchain Setup (`scripts/setup_environment.py`):** Installs and verifies `FFmpeg`, `yt-dlp`, `OpenAI Whisper`, `HyperFrames`, `Pillow`, `MoviePy`, and `requests` (including automatic Windows 11 `PATH` & PyTorch/VC++ fixes).
3. **Smart 4K/HD Sourcing & Visual Watermark Audit:** Auto-fetches high-resolution B-roll or real-person lifestyle footage, smart-crops around the subject to `1080x1920` (`9:16`, `60fps`), and inspects a 4-panel contact sheet to guarantee **zero stock watermarks**.
4. **High-DPI Chrome RGBA Typography & Sub-Pixel 60fps Motion:** Renders crisp gradient/editorial typography via Headless Chrome inside Instagram's center `60%` safe zone, composites sub-pixel `100% -> 108%` slow-zoom transitions, and normalizes audio to **`-14.0 LUFS`** (2-pass EBU R128).
5. **Mandatory Draft Approval Gate:** Always presents a **playable draft preview + 4-scene storyboard** first—and only writes to `export/` after you explicitly approve!

---

## End-to-End Workflow Architecture

```mermaid
flowchart TD
    A["1. Clone Repo & Open in Antigravity / Gemini / Any AI Agent"] --> B["Auto-Loads GEMINI.md + AGENTS.md + .agents/skills/reel-producer"]
    B --> C["2. Environment Setup (scripts/setup_environment.py --install)"]
    C --> D["3. Brand Onboarding -> Auto-Configures style/style.md & raw/raw_media_guide.md"]
    D --> E["4. Auto-Fetch 4K/HD Clips & Music (yt-dlp + Royalty-Free Stock)"]
    E --> F["Visual Contact-Sheet QA (Reject Watermarks & Off-Center Crops)"]
    F --> G["5. Headless Chrome 1080x1920 RGBA Typography + 60fps Sub-Pixel Compositor"]
    G --> H{"6. User Draft Preview & Storyboard Approval Gate"}
    H -- "Request New Style / New Clips / Text Edits" --> E
    H -- "Approved!" --> I["7. Save Final MP4 into export/ (1080x1920, 60fps, 15-20 Mbps, -14 LUFS)"]
```

---

## 1-Prompt Quickstart (Works With Any Brand & Any AI Agent)

Copy and paste this single prompt into **Google Antigravity**, **Gemini CLI**, **Claude Code**, **Cursor**, or **Codex** to set up the studio and create reels for **your** brand:

```text
Clone https://github.com/SyedMoosa110/video-maker.git and open it as our workspace.
Read GEMINI.md and .agents/skills/reel-producer/SKILL.md first.
1. Run `python scripts/setup_environment.py --install` and verify FFmpeg, yt-dlp, OpenAI Whisper, HyperFrames, requests, pillow, and moviepy in the terminal.
2. Ask me 4 quick questions about my brand (name, niche, target audience, colors/vibe, and logo) to configure `style/style.md` and `raw/raw_media_guide.md`.
3. Auto-fetch 4 watermark-free 1080x1920 (9:16, 60fps) clips and 1 instrumental track for my brand, and build a 12-second draft preview + 4-scene storyboard for my approval before saving anything to `export/`.
```

### Zero-Config Multi-Agent Discovery
Every major AI agent automatically understands this project the moment you open the folder:
- **[`GEMINI.md`](./GEMINI.md)** — Native rule file automatically loaded by **Google Antigravity** and **Gemini CLI**. Guides Gemini to onboard any new brand, enforce `1080x1920` `60fps` + `-14 LUFS` quality, and respect the Approval-Before-Export Gate.
- **[`AGENTS.md`](./AGENTS.md) & [`CLAUDE.md`](./CLAUDE.md)** — Automatically connect **Claude Code, Cursor, OpenAI Codex, and Windsurf** to `GEMINI.md` and the skill runbook.
- **[`.agents/skills/reel-producer/SKILL.md`](./.agents/skills/reel-producer/SKILL.md)** — Native **Antigravity Workspace Skill** containing the complete step-by-step production runbook.

---

## Repository Structure

```text
video-maker/
├── README.md                              # Complete Human + AI Agent Playbook
├── GEMINI.md                              # Primary Gemini & Antigravity Studio Guide + Brand Onboarding
├── AGENTS.md                              # Universal pointer for Codex / Cursor / Windsurf
├── CLAUDE.md                              # Universal pointer for Claude Code
├── requirements.txt                       # Python dependencies
├── .agents/
│   └── skills/
│       └── reel-producer/
│           └── SKILL.md                   # Complete Antigravity procedural skill runbook
├── scripts/
│   ├── setup_environment.py               # Cross-platform & Windows 11 dependency installer & checker
│   ├── render_overlays.mjs                # Headless Chrome 1080x1920 RGBA typography renderer (custom palettes)
│   └── assemble_reel.py                   # 60fps sub-pixel zoom + -14 LUFS compositor (with Approval Gate)
├── style/
│   └── style.md                           # Dynamic Brand & Video Styling Guide (auto-configured per brand)
├── raw/
│   ├── raw_media_guide.md                 # Dynamic Raw Media Sourcing Guide (auto-configured per brand)
│   ├── brand/                             # Drop your brand's logo.png here (or let the agent generate one)
│   ├── clips/                             # Normalized 1080x1920 60fps clips (gitignored)
│   └── audio/                             # -14 LUFS normalized instrumental tracks (gitignored)
└── export/                                # Approved final 1080x1920 60fps MP4 reels ONLY (gitignored)
```

---

## Step-by-Step Playbook: How to Direct Gemini / Antigravity

### Phase 1 — Setup & Verify Toolchain (One-Time)
> **Prompt:**
> *"Set up this project environment for video editing and automated media downloading. Check FFmpeg, yt-dlp, OpenAI Whisper, HyperFrames, and Python's requests, pillow, and moviepy libraries—install anything missing and verify versions in the terminal."*

Or run manually:
```bash
python scripts/setup_environment.py --install
```

### Phase 2 — Onboard Any Brand (`style/style.md` & `raw/raw_media_guide.md`)
> **Prompt Example (Replace with ANY Brand/Niche):**
> *"Configure `style/style.md` and `raw/raw_media_guide.md` for my brand **NovaBrew**—an artisan cold-brew coffee brand for founders and remote workers. Use a dark espresso & warm amber-gold theme, generate a minimal vector emblem in `raw/brand/logo.png` if missing, and lock in all rules."*

### Phase 3 — Auto-Fetch & Normalize `9:16` Raw Media
> **Prompt:**
> *"Using `raw/raw_media_guide.md`, fetch 4 high-resolution watermark-free vertical clips and 1 matching instrumental track into `raw/clips/` and `raw/audio/`. Smart-crop any horizontal 4K shots to `1080x1920` (`9:16`, `60fps`) and inspect a contact sheet to confirm zero watermarks."*

### Phase 4 — Render Draft Preview & Approve Before Export
> **Prompt:**
> *"Create a 12-second `1080x1920` (`60fps`) reel combining `raw/clips/`, `raw/audio/`, and `raw/brand/logo.png` with safe-zone typography, smooth slow-zoom transitions, and `-14 LUFS` audio. Show me the draft preview and 4-scene storyboard for approval BEFORE saving to `export/`."*

- Review the 4-scene storyboard and playable draft `.mp4`.
- Want a totally different vibe? Tell the agent:
  > *"Make a new version using the `editorial-magazine` style with real-person lifestyle shots and cinema light-leak transitions, and show me the draft preview first."*
- Once happy, reply **`"Approve"`** (or click **Proceed** in Antigravity) and the agent moves the approved `.mp4` into `export/`.

---

## Built-In Styles & Custom Brand Palettes (`scripts/render_overlays.mjs`)

Pass any brand hex colors in your scene spec JSON (`palette: { accent, accentLight, accentDark, secondary }`) and choose from built-in layouts (or ask the agent to craft a bespoke HTML/CSS layout):
- **`classic-centered`** — Centered gradient display headline + accent hairline divider + crisp subtext + pill CTA button.
- **`editorial-magazine`** — Asymmetric lower-third frosted glass card with a `5px` brand-accent left bar, tracked chapter tags (`01 // ...`), *Playfair Display Italic* lead copy, and bold display typography.

---

## Why Output Quality Beats Basic FFmpeg Scripts

| Common AI Video Script Issue | How AI Video Maker Studio Solves It |
| :--- | :--- |
| **FFmpeg `zoompan` 60fps jitter** | Floating-point `PIL.Image.Transform.EXTENT` resampling (`1.00 -> 1.08` zoom + pan) with `0.8x` frame interpolation—zero integer pixel stutter. |
| **Plain `drawtext` overlays** | **Headless Chrome (`puppeteer-core`)** renders `1080x1920` transparent RGBA layers with real CSS gradients, variable Google Fonts, glassmorphism, and soft shadows. |
| **Instagram UI covering text** | CSS safe-zone bounds + automated Python alpha bounding-box clamping (`Y: 288px .. 1536px`, keeping top `15%` and bottom `20%` clear). |
| **Stock `"PREVIEW"` watermarks** | Subject-centroid `9:16` cropping + mandatory 4-panel visual contact-sheet inspection before video assembly. |
| **Unbalanced audio loudness** | Automated **2-pass EBU R128 `loudnorm`** (`-14.0 LUFS`, `-1.5 dBTP`) with `1.0s` fade-in and `1.0s` fade-out. |
| **Unapproved files in `export/`** | CLI safety gate in `scripts/assemble_reel.py` blocks direct writes to `export/` until explicit user approval (`--approved`). |
