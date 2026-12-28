"""Measure output size and encode time for the same input pixels."""

from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

from PIL import Image

import papilio_image as image


def run() -> None:
    with TemporaryDirectory() as root:
        path = Path(root) / "input.png"
        Image.effect_mandelbrot((1920, 1080), (-2.0, -1.0, 1.0, 1.0), 100).convert("RGB").save(path)
        for setting, suffix in ((image.JPEG, "jpg"), (image.WebP, "webp"), (image.AVIF, "avif")):
            if "." + suffix not in Image.registered_extensions():
                continue
            for quality in (45, 75, 95):
                target = path.with_name(f"sample-{quality}.{suffix}")
                started = perf_counter()
                image.compress(path, target, options=setting(quality=quality))
                elapsed = perf_counter() - started
                with Image.open(target) as result:
                    result.load()
                    assert result.size == (1920, 1080)
                print(suffix, quality, target.stat().st_size, f"{elapsed:.3f}s")


if __name__ == "__main__":
    run()
