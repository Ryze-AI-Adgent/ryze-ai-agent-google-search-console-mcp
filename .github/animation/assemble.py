"""Assemble the four comparison frames. Requires Pillow."""

import sys
from pathlib import Path

from PIL import Image


def build_gif(frame_directory, output):
    frames = []
    for frame in range(4):
        with Image.open(frame_directory / f"{frame}.png") as image:
            frames.append(image.convert("RGB"))
    frames[0].save(
        output,
        save_all=True,
        append_images=frames[1:],
        duration=[1300, 2000, 2400, 3600],
        loop=0,
        optimize=True,
    )


if __name__ == "__main__":
    build_gif(Path(sys.argv[1]), Path(sys.argv[2]))
