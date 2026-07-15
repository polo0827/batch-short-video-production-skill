#!/usr/bin/env python3
"""Create a JSON inventory for a folder of video files."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


VIDEO_EXTENSIONS = {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v"}


def run_ffprobe(path: Path) -> dict:
    command = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(path),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        return {"error": result.stderr.strip() or "ffprobe failed"}
    return json.loads(result.stdout)


def parse_fps(rate: str | None) -> float | None:
    if not rate or rate == "0/0":
        return None
    if "/" not in rate:
        try:
            return float(rate)
        except ValueError:
            return None
    numerator, denominator = rate.split("/", 1)
    try:
        denominator_value = float(denominator)
        if denominator_value == 0:
            return None
        return round(float(numerator) / denominator_value, 3)
    except ValueError:
        return None


def extract_metadata(path: Path, root: Path) -> dict:
    probe = run_ffprobe(path)
    if "error" in probe:
        return {
            "file": str(path),
            "relative_file": str(path.relative_to(root)),
            "error": probe["error"],
        }

    streams = probe.get("streams", [])
    video_stream = next((stream for stream in streams if stream.get("codec_type") == "video"), {})
    audio_streams = [stream for stream in streams if stream.get("codec_type") == "audio"]
    fmt = probe.get("format", {})
    width = video_stream.get("width")
    height = video_stream.get("height")
    orientation = "unknown"
    if width and height:
        orientation = "vertical" if height > width else "horizontal" if width > height else "square"

    return {
        "file": str(path),
        "relative_file": str(path.relative_to(root)),
        "duration_seconds": round(float(fmt.get("duration", 0) or 0), 3),
        "width": width,
        "height": height,
        "orientation": orientation,
        "fps": parse_fps(video_stream.get("avg_frame_rate") or video_stream.get("r_frame_rate")),
        "video_codec": video_stream.get("codec_name"),
        "audio_codecs": sorted({stream.get("codec_name") for stream in audio_streams if stream.get("codec_name")}),
        "size_bytes": int(fmt.get("size", 0) or 0),
        "tags": {
            "subject": "",
            "action": "",
            "expression": "",
            "best_use": "",
            "usable_ranges": [],
            "avoid_ranges": [],
            "privacy_risk": "",
            "notes": "",
        },
    }


def find_videos(root: Path) -> list[Path]:
    return sorted(path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in VIDEO_EXTENSIONS)


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze a folder of video files into a JSON inventory.")
    parser.add_argument("input", type=Path, help="Source folder containing video files.")
    parser.add_argument("--output", type=Path, default=Path("output/asset_inventory.json"), help="Output JSON path.")
    args = parser.parse_args()

    root = args.input.expanduser().resolve()
    if not root.exists():
        print(f"Input folder not found: {root}", file=sys.stderr)
        return 2

    videos = find_videos(root)
    inventory = {
        "source_folder": str(root),
        "video_count": len(videos),
        "items": [extract_metadata(path, root) for path in videos],
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(inventory, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {args.output} with {len(videos)} videos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
