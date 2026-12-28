from collections.abc import Iterable, Mapping
from pathlib import Path

from papilio_files.paths import output
from papilio_files.tools.exceptions import FileTooLargeExc
from PIL import Image, ImageOps

from ._io import read, save
from ._options import Options


def thumbnails(
    source: str | Path,
    targets: Mapping[str | Path, tuple[int, int]],
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "thumbnails") as src:
        for path, bounds in targets.items():
            copy = src.copy()
            copy.thumbnail(bounds, Image.Resampling.LANCZOS)
            save(copy, path, overwrite, options=options)


def contact_sheet(
    sources: Iterable[str | Path],
    target: str | Path,
    *,
    columns: int,
    cell: tuple[int, int],
    background: str = "white",
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    paths = list(sources)
    if not paths or columns < 1 or min(cell) < 1:
        raise ValueError("Invalid grid")
    rows = (len(paths) + columns - 1) // columns
    canvas = Image.new("RGB", (columns * cell[0], rows * cell[1]), background)
    for i, path in enumerate(paths):
        with read(path, "contact_sheet") as src:
            tile = ImageOps.pad(src.convert("RGBA"), cell)
            canvas.paste(tile, (i % columns * cell[0], i // columns * cell[1]), tile)
    save(canvas, target, overwrite, options=options)


def fit_bytes(
    source: str | Path, target: str | Path, max_bytes: int, *, overwrite: bool = False
) -> int:
    """Find a fitting lossy quality. The dimensions remain fixed."""
    with read(source, "fit_bytes") as src, output(target, overwrite) as temp:
        low, high, best = 1, 100, 0
        while low <= high:
            quality = (low + high) // 2
            save(src, temp, True, quality=quality)
            if temp.stat().st_size <= max_bytes:
                best = quality
                low = quality + 1
            else:
                high = quality - 1
        if not best:
            raise FileTooLargeExc(max_bytes)
        save(src, temp, True, quality=best)
        if temp.stat().st_size > max_bytes:
            raise FileTooLargeExc(max_bytes)
        return best
