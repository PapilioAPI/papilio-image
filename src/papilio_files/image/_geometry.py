from pathlib import Path

from PIL import Image, ImageOps

from papilio_files.image._options import Options

from ._io import read, save


def resize(
    source: str | Path,
    target: str | Path,
    *,
    resample: Image.Resampling = Image.Resampling.LANCZOS,
    width: int | None = None,
    height: int | None = None,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    if width is None and height is None:
        raise ValueError("Provide width or height")
    with read(source, "resize") as src:
        if height is None and width is not None:
            height = max(1, round(width * src.height / src.width))
        if width is None and height is not None:
            width = max(1, round(height * src.width / src.height))
        if not width or not height or min(width, height) < 1:
            raise ValueError("Invalid dimensions")
        save(src.resize((width, height), resample), target, overwrite, options=options)


def thumbnail(
    source: str | Path,
    target: str | Path,
    bounds: tuple[int, int],
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "thumbnail") as src:
        src.thumbnail(bounds, Image.Resampling.LANCZOS)
        save(src, target, overwrite, options=options)


def crop(
    source: str | Path,
    target: str | Path,
    box: tuple[int, int, int, int],
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "crop") as src:
        save(src.crop(box), target, overwrite, options=options)


def rotate(
    source: str | Path,
    target: str | Path,
    degrees: float,
    *,
    expand: bool = True,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "rotate") as src:
        save(src.rotate(degrees, expand=expand), target, overwrite, options=options)


def flip(
    source: str | Path,
    target: str | Path,
    *,
    horizontal: bool = True,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "flip") as src:
        save(
            ImageOps.mirror(src) if horizontal else ImageOps.flip(src),
            target,
            overwrite,
            options=options,
        )
