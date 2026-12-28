from collections.abc import Generator, Iterable
from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc
from PIL import Image, ImageSequence

from ._options import WebP, settings


def frames(source: str | Path) -> Generator[Image.Image, None, None]:
    with (
        translate(ConversionExc, "frames", OSError, ValueError, Image.DecompressionBombError),
        Image.open(source) as src,
    ):
        for frame in ImageSequence.Iterator(src):
            yield frame.convert("RGBA")


def animate(
    sources: Iterable[str | Path],
    target: str | Path,
    *,
    duration: int = 100,
    loop: int = 0,
    options: WebP | None = None,
    overwrite: bool = False,
) -> None:
    def pictures() -> Generator[Image.Image, None, None]:
        for path in sources:
            yield from frames(path)

    if duration < 1 or loop < 0:
        raise ValueError("Invalid animation timing")
    with (
        translate(ConversionExc, "animate", OSError, ValueError),
        output(target, overwrite) as temp,
    ):
        stream = pictures()
        first = next(stream, None)
        if first is None:
            raise ValueError("Expected at least one frame")
        first.save(
            temp,
            save_all=True,
            append_images=stream,
            duration=duration,
            loop=loop,
            **settings(target, options),
        )
