# Raw Media & Asset Fetching Guide — `[UNCONFIGURED_BRAND]`

> **Instructions for Gemini / Antigravity / AI Agent:**
> When onboarding a user's brand in `style/style.md`, automatically populate **Section 4** below with tailored search queries for their exact niche, product, or story concept before downloading media.

---

## 1. Purpose of the `raw/` Directory
This guide instructs the AI Agent how to automatically source, filter, audit, and normalize raw video clips, brand logos, and background music inside `raw/` before assembling a reel using `style/style.md`.

---

## 2. Folder Organization Inside `raw/`
- **`raw/clips/`** — Normalized `1080x1920` (`9:16`, `60fps`, H.264, watermark-free) vertical `.mp4` video clips.
- **`raw/audio/`** — Royalty-free instrumental tracks normalized to `-14 LUFS` (`.mp3` or `.wav`).
- **`raw/brand/`** — Official transparent brand logo (`logo.png` / `logo.jpg`).

---

## 3. Automated Video Sourcing & Quality Filters
When auto-fetching footage via `yt-dlp` or royalty-free stock libraries (Mixkit, Pexels, Pixabay, Creative Commons):
- **Resolution & Orientation:** Strictly `1080x1920` (`9:16` vertical) or `4K` / `1080p` horizontal footage smart-cropped around the subject's horizontal centroid (`cx`) and scaled to `1080x1920` @ `60fps`.
- **Watermark Policy:** **Zero watermarks** (`PREVIEW`, `Shutterstock`, `VideoHive`, etc.), zero burned-in subtitles, and zero third-party creator handles.
- **Visual Contact-Sheet Audit (Mandatory):** Always extract mid-frames of all candidate clips onto a single contact sheet and visually inspect them before video assembly. Immediately replace any clip with a watermark or mismatched lighting.
- **Clip Length:** Fetch `6 to 15 second` segments (`yt-dlp --download-sections "*00:00:10-00:00:22"`) so each scene uses the cleanest `2.8–3.5s` motion window.

---

## 4. Dynamic Search Keywords by Scene Type (Populate Per Brand)
- **Beat 1 — Hook Footage:**
  - `"[niche] problem or attention-grabbing cinematic 4k free stock video"`
  - `"[target audience] lifestyle aesthetic moody 4k"`
- **Beat 2 — Product / Craft / Process Footage:**
  - `"[product/service] close up slow motion 4k free stock video"`
  - `"[industry] detail macro shot aesthetic 4k"`
- **Beat 3 — Lifestyle / Real-Person Emotion Footage:**
  - `"[happy/relaxed/focused customer] using [product/service] free stock video"`
- **Beat 4 — Brand Reveal Backdrop:**
  - `"[brand colors] minimal luxury abstract motion background 4k loop"`
- **Background Music (`raw/audio/`):**
  - `"[brand mood: cinematic ambient / modern lo-fi / upbeat electronic / luxury instrumental] no copyright music"`

---

## 5. Pre-Edit Preparation Checklist (Agent Execution)
1. **Standardize Resolution:** Smart-crop and normalize all selected clips in `raw/clips/` to `1080x1920` (`9:16`, `60fps`, H.264).
2. **Unified Color Grade:** Match contrast, exposure, and brand color temperature across all 4 clips so cuts feel cohesive.
3. **Speed Ramp:** Apply `0.8x` smooth slow-motion interpolation on fast clips.
4. **Logo Check:** Confirm `raw/brand/logo.png` exists (ask user to drop their logo, or offer to generate a bespoke transparent RGBA vector/AI logo into `raw/brand/logo.png`).
