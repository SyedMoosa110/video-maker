#!/usr/bin/env python3
"""
Cross-platform & Windows 11 Environment Checker / Auto-Installer for AI Video Maker Studio.
Verifies (and optionally installs):
  - FFmpeg & FFprobe
  - Node.js & HyperFrames CLI
  - Python packages: requests, pillow, moviepy, yt-dlp, openai-whisper
  - Windows Store Python Scripts PATH + CPU PyTorch + VC++ msvc-runtime DLL fix

Usage:
  python scripts/setup_environment.py --check
  python scripts/setup_environment.py --install
"""

import argparse
import importlib.metadata as md
import importlib.util
import os
import platform
import shutil
import site
import subprocess
import sys


def run_quiet(cmd):
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True, timeout=20)
        return True, out.strip().splitlines()[0] if out.strip() else "OK"
    except Exception as exc:
        return False, str(exc)


def ensure_windows_user_scripts_on_path():
    if platform.system() != "Windows":
        return
    sp = site.getusersitepackages()
    scripts_dir = os.path.join(os.path.dirname(sp), "Scripts")
    if not os.path.isdir(scripts_dir):
        return
    ps_cmd = (
        f"$s = '{scripts_dir}'; "
        "$u = [Environment]::GetEnvironmentVariable('Path', 'User'); "
        "if ($u -notlike \"*$s*\") { "
        "[Environment]::SetEnvironmentVariable('Path', ($u.TrimEnd(';') + ';' + $s), 'User'); "
        "Write-Output 'ADDED' } else { Write-Output 'PRESENT' }"
    )
    ok, msg = run_quiet(["powershell", "-NoProfile", "-Command", ps_cmd])
    if ok and "ADDED" in msg:
        print(f"[PATH] Added Python Scripts directory to Windows User PATH: {scripts_dir}")
    os.environ["PATH"] = os.environ.get("PATH", "") + os.pathsep + scripts_dir


def ensure_windows_torch_and_vcredist():
    if platform.system() != "Windows":
        return
    # Check if NVIDIA GPU exists; if not, install clean CPU wheel torch==2.10.0 to avoid Store MAX_PATH overflow
    has_nvidia, _ = run_quiet(["nvidia-smi", "-L"])
    if not importlib.util.find_spec("torch"):
        print("[PyTorch] Installing PyTorch...")
        if has_nvidia:
            subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "torch"], check=True)
        else:
            subprocess.run([
                sys.executable, "-m", "pip", "install", "--quiet",
                "torch==2.10.0", "--index-url", "https://download.pytorch.org/whl/cpu"
            ], check=True)

    # Test importing torch; if WinError 126 (missing VC++ DLLs), install msvc-runtime and configure .pth
    test = subprocess.run([sys.executable, "-c", "import torch"], capture_output=True, text=True)
    if test.returncode != 0 and ("WinError 126" in test.stderr or "c10.dll" in test.stderr):
        print("[VC++ Fix] Configuring msvc-runtime DLL directory for PyTorch/Whisper...")
        subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "msvc-runtime"], check=True)
        sp = site.getusersitepackages()
        os.makedirs(sp, exist_ok=True)
        pth_path = os.path.join(sp, "msvc_runtime_dll.pth")
        with open(pth_path, "w", encoding="ascii") as f:
            f.write("import os, site; p = os.path.join(site.USER_BASE, 'Scripts'); os.path.isdir(p) and os.add_dll_directory(p)\n")
        print(f"[VC++ Fix] Wrote {pth_path}")


def install_missing():
    is_win = platform.system() == "Windows"
    if not shutil.which("ffmpeg"):
        if is_win and shutil.which("winget"):
            print("[FFmpeg] Installing Gyan.FFmpeg via winget...")
            subprocess.run([
                "winget", "install", "--id", "Gyan.FFmpeg", "-e", "--source", "winget",
                "--accept-package-agreements", "--accept-source-agreements", "--silent"
            ], check=False)
        else:
            print("[FFmpeg] Please install ffmpeg via your OS package manager (brew/apt/winget).")

    if not shutil.which("hyperframes") and shutil.which("npm"):
        print("[HyperFrames] Installing hyperframes globally via npm...")
        subprocess.run(["npm", "install", "-g", "hyperframes", "--no-audit", "--no-fund"], shell=is_win, check=True)

    ensure_windows_torch_and_vcredist()

    print("[Python] Installing/verifying requests, pillow, moviepy, yt-dlp, openai-whisper...")
    subprocess.run([
        sys.executable, "-m", "pip", "install", "--upgrade", "--quiet",
        "requests", "pillow", "moviepy", "yt-dlp", "openai-whisper"
    ], check=True)

    ensure_windows_user_scripts_on_path()


def check_all():
    print("=== AI Video Maker Studio — Environment Audit ===")
    print(f"OS      : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python  : {sys.version.splitlines()[0]}")

    cli_checks = [
        ("FFmpeg", ["ffmpeg", "-version"]),
        ("FFprobe", ["ffprobe", "-version"]),
        ("yt-dlp CLI", ["yt-dlp", "--version"]),
        ("HyperFrames", ["hyperframes.cmd" if platform.system() == "Windows" and shutil.which("hyperframes.cmd") else "hyperframes", "--version"]),
        ("Whisper CLI", ["whisper", "--help"]),
    ]

    all_ok = True
    for label, cmd in cli_checks:
        exe = shutil.which(cmd[0])
        if not exe:
            print(f"  [MISSING] {label:<14} -> '{cmd[0]}' not found on PATH")
            all_ok = False
        else:
            ok, line = run_quiet([exe] + cmd[1:])
            status = "OK" if (ok or "usage: whisper" in line.lower()) else "WARN"
            print(f"  [{status:<7}] {label:<14} -> {line[:72]}")

    py_pkgs = [
        ("requests", "requests"),
        ("pillow", "PIL"),
        ("moviepy", "moviepy"),
        ("yt-dlp", "yt_dlp"),
        ("openai-whisper", "whisper"),
    ]
    for dist_name, mod_name in py_pkgs:
        try:
            __import__(mod_name)
            ver = md.version(dist_name)
            print(f"  [OK     ] py:{dist_name:<14} -> v{ver}")
        except Exception as exc:
            print(f"  [MISSING] py:{dist_name:<14} -> {exc}")
            all_ok = False

    for folder in ["style", "raw/clips", "raw/audio", "raw/brand", "export", "_drafts"]:
        os.makedirs(folder, exist_ok=True)
    logo_files = [f for f in os.listdir("raw/brand") if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".svg"))]
    print(f"  [{'OK     ' if logo_files else 'NOTICE '}] Brand Logo      -> {logo_files if logo_files else 'No logo in raw/brand/ yet'}")
    print("=================================================")
    return 0 if all_ok else 1


def main():
    parser = argparse.ArgumentParser(description="Verify or install AI Video Maker Studio dependencies.")
    parser.add_argument("--install", action="store_true", help="Install missing tools and libraries before checking.")
    parser.add_argument("--check", action="store_true", help="Check installed tools and print versions.")
    args = parser.parse_args()

    if args.install:
        install_missing()
    sys.exit(check_all())


if __name__ == "__main__":
    main()
