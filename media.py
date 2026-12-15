"""Small local FFmpeg presets. Requires Python 3.9+ and ffmpeg on PATH."""
import argparse
import shutil
import subprocess
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["convert", "compress", "resize", "audio"])
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    binary = shutil.which("ffmpeg")
    if not binary:
        parser.error("Install FFmpeg and put it on PATH.")
    if not args.source.is_file() or args.output.exists():
        parser.error("Choose an existing input and a new output path.")
    audio = args.mode == "audio"
    if args.output.suffix.lower() != (".wav" if audio else ".mp4"):
        parser.error("Use .wav for audio or .mp4 for video.")
    opts = ["-map", "0:a:0", "-vn", "-c:a", "pcm_s16le"]
    if not audio:
        scale = "scale=1280:720:force_original_aspect_ratio=decrease:force_divisible_by=2" if args.mode == "resize" else "pad=ceil(iw/2)*2:ceil(ih/2)*2"
        opts = ["-map", "0:v:0", "-map", "0:a:0?", "-vf", scale,
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf",
                "28" if args.mode == "compress" else "20", "-c:a", "aac",
                "-movflags", "+faststart"]
    command = [binary, "-hide_banner", "-n", "-i", str(args.source.resolve()),
               *opts, str(args.output.resolve())]
    raise SystemExit(subprocess.run(command).returncode)

if __name__ == "__main__":
    main()
