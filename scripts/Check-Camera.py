"""Detect a blacked-out chase camera in the standalone English C1 battle capture."""

import argparse
from pathlib import Path


FRAMES = (15390, 15395, 15398, 15400, 15402, 15405, 15410, 15420, 15440, 15460, 15500, 15560)


def inspect(data):
    # The PS2 HUD remains visible over the broken scene. Sample the road and car only.
    for scale in range(1, 5):
        width, height = 640 * scale, 448 * scale
        header = f"P6\n{width} {height}\n255\n".encode("ascii")
        if data.startswith(header):
            break
    else:
        raise ValueError("Expected a binary C1 capture at 640x448 or an integer multiple")
    if len(data) != len(header) + 3 * width * height:
        raise ValueError("Incomplete or oversized capture")
    black = 0
    count = 0
    for y in range(90 * scale, 347 * scale):
        offset = len(header) + (y * width + 154 * scale) * 3
        row = data[offset:offset + 322 * scale * 3]
        black += row.count(0)
        count += len(row)
    # The original failure blanks 84–100% of this area. Flag smaller recurrences too.
    return black / count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    args = parser.parse_args()
    failed = False
    for frame in FRAMES:
        path = args.frames / f"frame_{frame:05}.ppm"
        try:
            fraction = inspect(path.read_bytes())
        except (OSError, ValueError) as error:
            print(f"{path.name} requires review ({error})")
            failed = True
            continue
        if fraction > 0.25:
            print(f"{path.name} requires review ({fraction:.1%} zero colour channels)")
            failed = True
    if not failed:
        print(f"C1 blackout check passed on {len(FRAMES)} frames. Review the rival and road manually.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
