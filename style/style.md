# Brand & Video Styling Guide — `[UNCONFIGURED_BRAND]`

> **Instructions for Gemini / Antigravity / AI Agent:**
> If `[UNCONFIGURED_BRAND]` is still present in this file when a user starts working, ask the user for their **Brand Name, Industry/Niche, Target Audience, Visual Theme/Colors, and Call-to-Action** (or extract them from the user's prompt), then **overwrite this file** with their locked-in brand identity before producing reels.

---

## 1. Brand Identity & Core Positioning
- **Brand Name:** `[UNCONFIGURED_BRAND]`
- **Industry / Niche:** `[e.g., AI SaaS / Specialty Coffee / Fashion / Fitness / Real Estate / Creator]`
- **Target Audience:** `[Who the reel targets and what problem or desire they have]`
- **Core Value Proposition:** `[Key benefit, product highlight, or transformation]`
- **Brand Persona:** `[e.g., Sleek & Futuristic / High-Fashion Editorial / Warm & Authentic / Bold & Energetic]`

---

## 2. Visual Theme Presets (Agent Can Pick or Customize Any Palette)

Choose or adapt a palette matching the user's brand:
- **Preset A — Modern Tech / SaaS Dark:** Base `#090D16`, Accent `#3B82F6` / `#06B6D4`, Text `#F8FAFC`
- **Preset B — Warm Luxury & Hospitality:** Base `#0B0B0D`, Accent `#8B0000` / `#D4AF37`, Text `#FFF5CC`
- **Preset C — High-Fashion Editorial Magazine:** Base `#111113`, Accent `#E5C158` / `#FFFFFF`, Text `#FAF7F0` (*Playfair Display Italic* + Bold Display)
- **Preset D — High-Energy Fitness / Streetwear:** Base `#0A0A0A`, Accent `#EF4444` / `#FACC15`, Text `#FFFFFF`
- **Preset E — Clean Aesthetic Lifestyle / Skincare:** Base `#181615`, Accent `#D6B899` / `#F5EFEA`, Text `#FFFFFF`

### Active Brand Palette
- **Primary Background:** `#0B0B0D`
- **Primary Accent:** `#D4AF37`
- **Secondary Accent:** `#3B82F6`
- **Text Primary:** `#FFFFFF`

---

## 3. Video Technical Specifications & Pacing
- **Aspect Ratio & Resolution:** `9:16` Vertical (`1080x1920`, `60fps` constant frame rate)
- **Ideal Duration:** `10 to 15 seconds` (`12.0s` standard high-retention loop)
- **Cut Pacing:** Change clips every `2.5 to 3.5 seconds` (`0.8x` smooth slow-motion speed ramp on fast footage)
- **Camera Motion:** Continuous floating-point sub-pixel `100% -> 108%` slow zoom-in + subtle pan on every clip; zero static frames
- **Transitions:** Smooth cross-dissolves, dark fade-in/out, or warm cinema light-leak transitions

---

## 4. Typography & Safe-Zone Rules
- **Display Headline Font:** Classic Serif (*Cinzel* / *Playfair Display*) or Bold Modern Sans (*Montserrat* / *Inter*), matched to brand persona
- **Subtext & CTA Font:** Clean Sans-Serif (*Montserrat* / *Inter*) with soft drop-shadow (`rgba(0,0,0,0.88)`) for 100% readability
- **Safe Zone (CRITICAL):** Keep all on-screen text and logos strictly within the **center `60%`** of the `1080x1920` canvas (`Y: 288px .. 1536px` — leaving top `15%` and bottom `20%` clear of Instagram Reels / TikTok / YouTube Shorts UI buttons)

---

## 5. Platform Compliance & Content Safety
- Zero explicit/NSFW visuals, zero stock watermarks, zero third-party usernames or burned-in captions.
- Brand-safe, high-converting copy compliant with Instagram, TikTok, and YouTube Community Guidelines.

---

## 6. Standard 4-Beat / 3-Scene Reel Structure (`12.0s`)
1. **Beat 1 — The Hook (`0.0s – 3.2s`):** Stop the scroll by calling out the audience's pain point, desire, or curiosity.
2. **Beat 2 — The Experience / Product (`3.2s – 6.0s`):** Show the product, service, or craft in motion.
3. **Beat 3 — The Proof / Lifestyle (`6.0s – 8.8s`):** Show real-person emotion, transformation, or key differentiator.
4. **Beat 4 — Brand Reveal & CTA (`8.8s – 12.0s`):** Display `raw/brand/logo.png` + Brand Title + Tagline + Clear Call-to-Action button.

---

## 7. Audio & Export Workflow
- **Audio:** Copyright-free / royalty-free instrumental matching the brand mood, normalized via 2-pass EBU R128 to **`-14.0 LUFS`** with `1.0s` fade-in and `1.0s` fade-out.
- **Approval Gate:** Always render a **draft preview + 4-scene storyboard** outside `export/` first. Move to `export/<Brand>_Reel_01.mp4` **only after explicit user approval**.
