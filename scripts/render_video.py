#!/usr/bin/env python3
"""Small wrapper for rendering a HyperFrames short-video project."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a HyperFrames project to MP4.")
    parser.add_argument("project", type=Path, help="Folder containing the HyperFrames composition.")
    parser.add_argument("--output", type=Path, default=Path("output/final.mp4"))
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--composition", default="index.html")
    parser.add_argument("--package", default="hyperframes", help="npx package name or local CLI command.")
    args = parser.parse_args()

    project = args.project.expanduser().resolve()
    if not project.exists():
        print(f"Project folder not found: {project}", file=sys.stderr)
        return 2

    args.output.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "npx",
        args.package,
        "render",
        str(project / args.composition),
        "--output",
        str(args.output),
        "--fps",
        str(args.fps),
        "--width",
        str(args.width),
        "--height",
        str(args.height),
    ]
    print("Running:", " ".join(command))
    result = subprocess.run(command, cwd=project, check=False)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
