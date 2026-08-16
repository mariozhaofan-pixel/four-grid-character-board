#!/usr/bin/env python3
"""Draw a minimal height scale on a completed back-view character image."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageStat


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Add a local line-art height scale without calling image generation."
    )
    parser.add_argument("--input", required=True, type=Path, help="Clean back-view image")
    parser.add_argument("--output", required=True, type=Path, help="Annotated output image")
    parser.add_argument("--height-cm", required=True, type=float, help="Height in centimeters")
    parser.add_argument(
        "--estimated",
        action="store_true",
        help="Prefix the label with ~ when height is inferred",
    )
    parser.add_argument(
        "--top-ratio",
        type=float,
        default=0.04,
        help="Head-top position as a fraction of image height",
    )
    parser.add_argument(
        "--bottom-ratio",
        type=float,
        default=0.96,
        help="Sole position as a fraction of image height",
    )
    parser.add_argument("--side", choices=("left", "right"), default="right")
    parser.add_argument(
        "--x-ratio",
        type=float,
        help="Optional horizontal scale position as a fraction of image width",
    )
    return parser.parse_args()


def load_font(size: int) -> ImageFont.ImageFont:
    candidates = (
        Path("C:/Windows/Fonts/arial.ttf"),
        Path("C:/Windows/Fonts/segoeui.ttf"),
    )
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    try:
        return ImageFont.truetype("DejaVuSans.ttf", size=size)
    except OSError:
        return ImageFont.load_default()


def choose_colors(image: Image.Image, x: int, top: int, bottom: int) -> tuple[str, str]:
    margin = max(2, image.width // 100)
    sample = image.convert("L").crop(
        (max(0, x - margin), top, min(image.width, x + margin + 1), bottom + 1)
    )
    luminance = ImageStat.Stat(sample).mean[0]
    return ("#202020", "#f2f2f2") if luminance >= 128 else ("#f2f2f2", "#202020")


def main() -> None:
    args = parse_args()
    if args.height_cm <= 0:
        raise SystemExit("--height-cm must be positive")
    if not 0 <= args.top_ratio < args.bottom_ratio <= 1:
        raise SystemExit("Require 0 <= --top-ratio < --bottom-ratio <= 1")
    if args.x_ratio is not None and not 0 <= args.x_ratio <= 1:
        raise SystemExit("--x-ratio must be between 0 and 1")

    image = Image.open(args.input).convert("RGBA")
    width, height = image.size
    top = round(height * args.top_ratio)
    bottom = round(height * args.bottom_ratio)
    default_x = 0.075 if args.side == "left" else 0.925
    x = round(width * (args.x_ratio if args.x_ratio is not None else default_x))

    foreground, outline = choose_colors(image, x, top, bottom)
    draw = ImageDraw.Draw(image)
    line_width = max(2, round(width * 0.0025))
    tick_short = max(10, round(width * 0.018))
    tick_long = max(16, round(width * 0.03))
    direction = 1 if args.side == "left" else -1

    draw.line((x, top, x, bottom), fill=outline, width=line_width + 2)
    draw.line((x, top, x, bottom), fill=foreground, width=line_width)
    for index in range(6):
        y = round(top + (bottom - top) * index / 5)
        length = tick_long if index in (0, 5) else tick_short
        endpoint = x + direction * length
        draw.line((x, y, endpoint, y), fill=outline, width=line_width + 2)
        draw.line((x, y, endpoint, y), fill=foreground, width=line_width)

    rounded_height = round(args.height_cm)
    label = f"{'~' if args.estimated else ''}{rounded_height} cm"
    font = load_font(max(16, round(width * 0.028)))
    box = draw.textbbox((0, 0), label, font=font, stroke_width=1)
    text_width = box[2] - box[0]
    padding = max(8, round(width * 0.012))
    if args.side == "left":
        text_x = min(width - text_width - padding, x + tick_long + padding)
    else:
        text_x = max(padding, x - tick_long - padding - text_width)
    text_y = max(padding, top - (box[3] - box[1]) - padding)
    draw.text(
        (text_x, text_y),
        label,
        font=font,
        fill=foreground,
        stroke_width=max(1, line_width // 2),
        stroke_fill=outline,
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    output = image.convert("RGB") if args.output.suffix.lower() in {".jpg", ".jpeg"} else image
    output.save(args.output)


if __name__ == "__main__":
    main()
