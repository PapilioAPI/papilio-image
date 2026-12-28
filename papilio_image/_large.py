from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc


def large_thumbnail(
    source: str | Path,
    target: str | Path,
    width: int,
    *,
    height: int | None = None,
    overwrite: bool = False,
    **options: object,
) -> None:
    import pyvips

    with (
        translate(ConversionExc, "large_thumbnail", OSError, pyvips.Error),
        output(target, overwrite) as temp,
    ):
        image = pyvips.Image.thumbnail(str(source), width, height=height or width)
        image.write_to_file(str(temp), **options)
