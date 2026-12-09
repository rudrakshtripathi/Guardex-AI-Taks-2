#!/usr/bin/env python3
"""Render the visually verified boxes in assets/fruit_labels.json."""

import argparse
import json
from pathlib import Path

import cv2
import numpy as np


ROOT = Path(__file__).resolve().parent


def render(labels_path: Path, output_path: Path) -> None:
    data = json.loads(labels_path.read_text(encoding="utf-8"))
    image_path = (ROOT / data["image"]).resolve()
    image = cv2.imread(str(image_path))
    if image is None:
        raise SystemExit(f"Cannot read image: {image_path}")

    pad_top, pad_bottom = 38, 22
    canvas = np.full((image.shape[0] + pad_top + pad_bottom, image.shape[1], 3), 255, dtype=np.uint8)
    canvas[pad_top : pad_top + image.shape[0]] = image
    colors = {"apple": (42, 150, 35), "orange": (0, 126, 242)}

    for item in data["detections"]:
        x0, y0, x1, y1 = item["bbox_xyxy"]
        y0 += pad_top
        y1 += pad_top
        color = colors[item["class"]]
        cv2.rectangle(canvas, (x0, y0), (x1, y1), color, 2, cv2.LINE_AA)
        cx, cy = item["center_xy"]
        cy += pad_top
        cv2.circle(canvas, (cx, cy), 17, color, -1, cv2.LINE_AA)
        cv2.putText(canvas, item["id"], (cx - 15, cy + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 2, cv2.LINE_AA)

    summary = f"REVIEWED INSTANCE LABELS  |  Apples: {data['counts']['apple']}  Oranges: {data['counts']['orange']}"
    cv2.rectangle(canvas, (0, 0), (canvas.shape[1], pad_top), (25, 25, 25), -1)
    cv2.putText(canvas, summary, (12, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (255, 255, 255), 2, cv2.LINE_AA)
    credit = "Source slide 31 | CC BY-SA credit: unknown author"
    cv2.rectangle(canvas, (0, canvas.shape[0] - pad_bottom), (canvas.shape[1], canvas.shape[0]), (255, 255, 255), -1)
    cv2.putText(canvas, credit, (9, canvas.shape[0] - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (40, 40, 40), 1, cv2.LINE_AA)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), canvas, [cv2.IMWRITE_JPEG_QUALITY, 95])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labels", default="assets/fruit_labels.json")
    parser.add_argument("--output", default="output/fruit_labeled.jpg")
    args = parser.parse_args()
    render((ROOT / args.labels).resolve(), (ROOT / args.output).resolve())


if __name__ == "__main__":
    main()
