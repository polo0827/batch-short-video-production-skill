#!/usr/bin/env python3
"""Create contact sheet images for quickly reviewing video folders."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v"}


def find_videos(root: Path) -> list[Path]:
    return sorted(path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in VIDEO_EXTENSIONS)


def make_contact_sheet(video: Path, output_dir: Path, every_seconds: float, columns: int, rows: int, width: int) -> bool:
    output_path = output_dir / f"{video.stem}_sheet.jpg"
    vf = f"fps=1/{every_seconds},scale={width}:-1,tile={columns}x{rows}"
    command = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-i",
        str(video),
        "-frames:v",
        "1",
        "-vf",
        vf,
        str(output_path),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        print(f"Failed: {video}\n{result.stderr.strip()}", file=sys.stderr)
        return False
    print(f"Wrote {output_path}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Create JPG contact sheets from videos.")
    parser.add_argument("input", type=Path, help="Source folder containing video files.")
    parser.add_argument("--output", type=Path, default=Path("output/contact_sheets"), help="Output folder.")
    parser.add_argument("--every-seconds", type=float, default=2.0, help="Sample one frame every N seconds.")
    parser.add_argument("--columns", type=int, default=4)
    parser.add_argument("--rows", type=int, default=5)
    parser.add_argument("--width", type=int, default=240, help="Width of each thumbnail.")
    args = parser.parse_args()

    root = args.input.expanduser().resolve()
    if not root.exists():
        print(f"Input folder not found: {root}", file=sys.stderr)
        return 2

    args.output.mkdir(parents=True, exist_ok=True)
    videos = find_videos(root)
    failures = 0
    for video in videos:
        if not make_contact_sheet(video, args.output, args.every_seconds, args.columns, args.rows, args.width):
            failures += 1

    print(f"Processed {len(videos)} videos, failures: {failures}.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
