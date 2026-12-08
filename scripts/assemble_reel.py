#!/usr/bin/env python3
"""
Reusable 1080x1920 (9:16) 60fps Sub-Pixel Slow-Zoom & -14 LUFS Reel Compositor.

Features:
  - Enforces the Draft-Approval Gate: refuses to write directly into `export/` unless `--approved` is passed.
  - Sub-pixel floating-point `1.00 -> 1.08` continuous slow zoom + gentle pan (`PIL.Image.Transform.EXTENT`).
  - `0.8x` slow-motion frame interpolation.
  - Optional custom-colored cinema light-leak pulse across transitions (`--light-leak` or `leakColors` in config).
  - Automatic Instagram 9:16 safe-zone clamping (`Y: 288..1536`) on all RGBA overlays.
  - Two-pass EBU R128 `-14.0 LUFS` audio normalization with 1.0s fade-in and 1.0s fade-out.
  - Automatic 4-panel storyboard generation (`<output>_storyboard.jpg`) for visual approval review.

Usage:
  python scripts/assemble_reel.py --config _drafts/reel_config.json --out _drafts/preview_Reel_01.mp4
"""

import argparse
import json
import os
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
FPS = 60


def smoothstep(edge0, edge1, x):
    if x <= edge0:
        return 0.0
    if x >= edge1:
        return 1.0
    u = (x - edge0) / (edge1 - edge0)
    return u * u * (3.0 - 2.0 * u)


def decode_clip_frames(mp4_path, start_sec, needed_src_sec):
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-ss", f"{start_sec:.2f}", "-t", f"{needed_src_sec:.2f}",
        "-i", mp4_path,
        "-vf", f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
    ]
    raw = subprocess.check_output(cmd)
    frame_bytes = W * H * 3
    n = len(raw) // frame_bytes
    return [Image.frombytes("RGB", (W, H), raw[i * frame_bytes:(i + 1) * frame_bytes]) for i in range(n)]


def sample_segment(seg, t, speed_ramp):
    dur = seg["t1"] - seg["t0"]
    u = max(0.0, min(1.0, (t - seg["t0"]) / dur))
    f_pos = (t - seg["t0"]) * speed_ramp * FPS
    idx0 = min(len(seg["frames"]) - 1, int(f_pos))
    idx1 = min(len(seg["frames"]) - 1, idx0 + 1)
    frac = f_pos - int(f_pos)
    base = seg["frames"][idx0] if frac < 0.02 or idx0 == idx1 else Image.blend(seg["frames"][idx0], seg["frames"][idx1], frac)

    z0, z1 = seg.get("zoom", [1.00, 1.08])
    z = z0 + (z1 - z0) * u
    px0, px1 = seg.get("pan_x", [0.0, 0.0])
    py0, py1 = seg.get("pan_y", [6.0, -6.0])
    px = px0 + (px1 - px0) * u
    py = py0 + (py1 - py0) * u

    cw, ch = W / z, H / z
    x0 = max(0.0, min(W - cw, W * 0.5 + px - cw * 0.5))
    y0 = max(0.0, min(H - ch, H * 0.5 + py - ch * 0.5))
    return base.transform((W, H), Image.Transform.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.Resampling.BILINEAR)


def normalize_audio_two_pass(src_audio, duration, work_dir):
    prep_wav = os.path.join(work_dir, "_prep_faded.wav")
    norm_wav = os.path.join(work_dir, "_norm_14lufs.wav")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", src_audio, "-t", f"{duration:.2f}",
        "-af", f"afade=t=in:st=0:d=1.0,afade=t=out:st={max(0.0, duration - 1.0):.2f}:d=1.0",
        "-ar", "48000", "-ac", "2", prep_wav
    ], check=True)

    p1 = subprocess.run([
        "ffmpeg", "-hide_banner", "-i", prep_wav,
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    st = p1.stderr
    ln = json.loads(st[st.rfind("{"):st.rfind("}") + 1])

    af = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:"
        f"measured_I={ln['input_i']}:measured_TP={ln['input_tp']}:"
        f"measured_LRA={ln['input_lra']}:measured_thresh={ln['input_thresh']}:"
        f"offset={ln['target_offset']}:linear=true"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", prep_wav, "-af", af, "-ar", "48000", "-ac", "2", norm_wav
    ], check=True)
    return norm_wav


def main():
    parser = argparse.ArgumentParser(description="Assemble 1080x1920 60fps vertical reel for any brand.")
    parser.add_argument("--config", required=True, help="JSON reel timeline configuration.")
    parser.add_argument("--out", required=True, help="Output MP4 path (use _drafts/ before approval!).")
    parser.add_argument("--approved", action="store_true", help="Allow writing directly into export/ after user approval.")
    parser.add_argument("--light-leak", action="store_true", help="Enable cinema light-leak transitions.")
    args = parser.parse_args()

    out_abs = os.path.abspath(args.out)
    export_abs = os.path.abspath("export")
    if out_abs.startswith(export_abs) and not args.approved:
        print("ERROR: Approval Gate Active — Do NOT render directly into `export/` before user approval!", file=sys.stderr)
        print("Render to `_drafts/preview_<name>.mp4` first, show storyboard to user, then move to `export/` once approved.", file=sys.stderr)
        sys.exit(2)

    cfg = json.loads(open(args.config, "r", encoding="utf-8").read())
    duration = float(cfg.get("duration", 12.0))
    speed_ramp = float(cfg.get("speedRamp", 0.80))
    total_frames = int(round(duration * FPS))

    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)
    work_dir = os.path.dirname(out_abs) or "_drafts"

    overlays = []
    for ov_cfg in cfg["overlays"]:
        im = Image.open(ov_cfg["path"]).convert("RGBA")
        bbox = im.getbbox()
        if bbox and (bbox[1] < 288 or bbox[3] > 1536):
            bh, bw = bbox[3] - bbox[1], bbox[2] - bbox[0]
            max_h = 1520 - 300
            scale = min(1.0, max_h / bh)
            nw, nh = int(bw * scale), int(bh * scale)
            resized = im.crop(bbox).resize((nw, nh), Image.Resampling.LANCZOS)
            fixed = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            fixed.paste(resized, ((W - nw) // 2, 300 + (max_h - nh) // 2))
            im = fixed
        overlays.append((im, ov_cfg))

    segs = cfg["segments"]
    for s in segs:
        dur = s["t1"] - s["t0"]
        s["frames"] = decode_clip_frames(s["clip"], s.get("srcOffset", 0.3), dur * speed_ramp + 0.5)

    norm_wav = normalize_audio_two_pass(cfg["audio"], duration, work_dir)

    leak_base = None
    if args.light_leak or cfg.get("lightLeak"):
        c1, c2 = cfg.get("leakColors", [[59, 130, 246, 125], [212, 175, 55, 115]])
        leak_base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(leak_base)
        ld.ellipse((-220, 180, 760, 1480), fill=tuple(c1))
        ld.ellipse((340, 420, 1280, 1740), fill=tuple(c2))
        leak_base = leak_base.filter(ImageFilter.GaussianBlur(radius=95))

    transition_centers = [(segs[i]["t1"] + segs[i + 1]["t0"]) * 0.5 for i in range(len(segs) - 1)]
    obsidian = Image.new("RGB", (W, H), (11, 11, 13))

    proc = subprocess.Popen([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", norm_wav,
        "-c:v", "libx264", "-profile:v", "high", "-level", "4.2",
        "-pix_fmt", "yuv420p", "-preset", "fast",
        "-b:v", "17.5M", "-minrate", "15M", "-maxrate", "20M", "-bufsize", "35M",
        "-r", str(FPS),
        "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
        "-shortest", "-movflags", "+faststart",
        out_abs
    ], stdin=subprocess.PIPE)

    for frame_idx in range(total_frames):
        t = frame_idx / FPS
        active = [s for s in segs if s["t0"] <= t <= s["t1"]]
        if len(active) == 1:
            frame_rgb = sample_segment(active[0], t, speed_ramp)
        else:
            s_prev, s_next = active[0], active[1]
            alpha = smoothstep(s_next["t0"], s_prev["t1"], t)
            frame_rgb = Image.blend(sample_segment(s_prev, t, speed_ramp), sample_segment(s_next, t, speed_ramp), alpha)

        if leak_base:
            for tc in transition_centers:
                dist = abs(t - tc)
                if dist < 0.28:
                    pulse = 1.0 - smoothstep(0.0, 0.28, dist)
                    rc, gc, bc, ac = leak_base.split()
                    ac = ac.point(lambda p: int(p * pulse * 0.72))
                    frame_rgb = Image.alpha_composite(frame_rgb.convert("RGBA"), Image.merge("RGBA", (rc, gc, bc, ac))).convert("RGB")

        for ov_im, ocfg in overlays:
            w0, win, wout, w1 = ocfg["window"]
            is_horiz = bool(ocfg.get("horizontalSlide", False))
            if w0 <= t <= w1:
                if t < win:
                    op = smoothstep(w0, win, t)
                    delta = int(round(-28.0 * (1.0 - op))) if is_horiz else int(round(16.0 * (1.0 - op)))
                elif t > wout:
                    op = 1.0 - smoothstep(wout, w1, t)
                    delta = int(round(18.0 * (1.0 - op))) if is_horiz else int(round(-10.0 * (1.0 - op)))
                else:
                    op, delta = 1.0, 0
                if op > 0.005:
                    ov_f = ov_im
                    if delta != 0:
                        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                        sh.paste(ov_im, (delta, 0) if is_horiz else (0, delta))
                        ov_f = sh
                    if op < 0.995:
                        rc, gc, bc, ac = ov_f.split()
                        ac = ac.point(lambda p: int(p * op))
                        ov_f = Image.merge("RGBA", (rc, gc, bc, ac))
                    frame_rgb = Image.alpha_composite(frame_rgb.convert("RGBA"), ov_f).convert("RGB")

        if t < 0.40:
            frame_rgb = Image.blend(obsidian, frame_rgb, smoothstep(0.0, 0.40, t))
        elif t > duration - 0.50:
            frame_rgb = Image.blend(frame_rgb, obsidian, smoothstep(duration - 0.50, duration, t))

        proc.stdin.write(frame_rgb.tobytes())

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("FFmpeg encoding failed.")

    # Auto-generate 4-panel storyboard image alongside draft MP4
    panels = []
    sample_ts = [ (s["t0"] + s["t1"]) * 0.5 for s in segs[:4] ]
    for i, ts in enumerate(sample_ts):
        fp = f"{out_abs}_scene_{i+1}.jpg"
        subprocess.run([
            "ffmpeg", "-y", "-ss", f"{ts:.2f}", "-i", out_abs,
            "-frames:v", "1", "-vf", "scale=360:640", "-q:v", "2", fp
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        panels.append(Image.open(fp))
    sheet = Image.new("RGB", (360 * len(panels), 640))
    for i, im in enumerate(panels):
        sheet.paste(im, (i * 360, 0))
    sb_path = f"{out_abs}_storyboard.jpg"
    sheet.save(sb_path, quality=90)
    print(f"Rendered draft: {out_abs} | Storyboard: {sb_path}")


if __name__ == "__main__":
    main()
