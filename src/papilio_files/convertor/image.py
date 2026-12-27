from pathlib import Path

from PIL import Image

from papilio_files.image._options import Options

from ..image import formats as formats
from ..image._io import read, save


def convert(
    source: str | Path,
    target: str | Path,
    *,
    fit: tuple[int, int] | None = None,
    quality: int | None = None,
    background: str = "white",
    keep_icc: bool = False,
    keep_exif: bool = False,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "convert") as src:
        if fit:
            src.thumbnail(fit, Image.Resampling.LANCZOS)
        save(
            src,
            target,
            overwrite,
            options=options,
            quality=quality,
            background=background,
            keep_icc=keep_icc,
            keep_exif=keep_exif,
        )
