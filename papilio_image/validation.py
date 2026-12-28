from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.tools.exceptions import FilePropertyExc, ValidationExc

from . import metadata


def image(
    path: str | Path,
    *,
    min_width: int = 1,
    min_height: int = 1,
    max_width: int | None = None,
    max_height: int | None = None,
    max_frames: int | None = None,
    max_pixels: int | None = None,
    verify: bool = False,
) -> metadata.ImageInfo:
    result = metadata.image(path)
    for name, value, lower, upper in (
        ("width", result.width, min_width, max_width),
        ("height", result.height, min_height, max_height),
        ("frames", result.frames, 1, max_frames),
        ("pixels", result.width * result.height, 1, max_pixels),
    ):
        if value < lower:
            raise FilePropertyExc(name, value, lower)
        if upper is not None and value > upper:
            raise FilePropertyExc(name, value, upper)
    if verify:
        from PIL import Image

        with (
            translate(ValidationExc, "verify", OSError, SyntaxError, ValueError),
            Image.open(path) as src,
        ):
            src.verify()
        with (
            translate(ValidationExc, "decode", OSError, SyntaxError, ValueError, EOFError),
            Image.open(path) as src,
        ):
            for index in range(result.frames):
                src.seek(index)
                for name, value, limit in (
                    ("width", src.width, max_width),
                    ("height", src.height, max_height),
                    ("pixels", src.width * src.height, max_pixels),
                ):
                    if limit is not None and value > limit:
                        raise FilePropertyExc(name, value, limit)
                src.load()
    return result
