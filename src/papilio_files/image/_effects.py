from pathlib import Path

from PIL import ImageFilter, ImageOps

from papilio_files.image._options import Options

from ._io import read, save


def watermark(
    source: str | Path,
    target: str | Path,
    stamp: str | Path,
    *,
    position: tuple[int, int] = (0, 0),
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "watermark") as src, read(stamp, "stamp") as mark:
        layer = src.convert("RGBA")
        layer.alpha_composite(mark.convert("RGBA"), dest=position)
        save(layer, target, overwrite, options=options)


def grayscale(
    source: str | Path,
    target: str | Path,
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "grayscale") as src:
        save(ImageOps.grayscale(src), target, overwrite, options=options)


def blur(
    source: str | Path,
    target: str | Path,
    radius: float,
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "blur") as src:
        save(src.filter(ImageFilter.GaussianBlur(radius)), target, overwrite, options=options)


def sharpen(
    source: str | Path,
    target: str | Path,
    *,
    radius: float = 2,
    percent: int = 150,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "sharpen") as src:
        save(
            src.filter(ImageFilter.UnsharpMask(radius=radius, percent=percent)),
            target,
            overwrite,
            options=options,
        )


def compress(
    source: str | Path,
    target: str | Path,
    *,
    quality: int | None = None,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "compress") as src:
        save(src, target, overwrite, options=options, quality=quality, optimize=True)
