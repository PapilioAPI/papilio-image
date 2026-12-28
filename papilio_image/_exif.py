from collections.abc import Mapping
from pathlib import Path

from papilio_files.paths import output

from ._io import read, save


def set_exif(
    source: str | Path,
    target: str | Path,
    tags: Mapping[int, str | int | bytes],
    *,
    overwrite: bool = False,
) -> None:
    if Path(target).suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp", ".tiff", ".tif"}:
        raise ValueError("Format does not support EXIF")
    with read(source, "set_exif") as src, output(target, overwrite) as temp:
        exif = src.getexif()
        for key, value in tags.items():
            exif[key] = value
        src.save(temp, exif=exif.tobytes())


def strip_metadata(source: str | Path, target: str | Path, *, overwrite: bool = False) -> None:
    with read(source, "strip_metadata") as src:
        src.info.clear()
        save(src, target, overwrite)
