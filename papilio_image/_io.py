from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from papilio_files.diagnostics import translate
from papilio_files.paths import output
from papilio_files.tools.exceptions import ConversionExc
from PIL import Image, ImageOps

from ._options import Options, settings


@contextmanager
def read(source: str | Path, operation: str) -> Generator[Image.Image, None, None]:
    with (
        translate(ConversionExc, operation, OSError, ValueError, Image.DecompressionBombError),
        Image.open(source) as src,
    ):
        if getattr(src, "n_frames", 1) != 1:
            raise ValueError("Expected a single image")
        yield ImageOps.exif_transpose(src)


def save(
    picture: Image.Image,
    target: str | Path,
    overwrite: bool,
    *,
    quality: int | None = None,
    options: Options | None = None,
    keep_icc: bool = False,
    background: str = "white",
    optimize: bool = False,
    keep_exif: bool = False,
) -> None:
    values = settings(target, options, quality)
    if optimize and options is None:
        values["optimize"] = True
    if keep_icc and "icc_profile" in picture.info:
        values["icc_profile"] = picture.info["icc_profile"]
    if keep_exif and "exif" in picture.info:
        values["exif"] = picture.info["exif"]
    picture.info.pop("exif", None)
    picture.info.pop("icc_profile", None)
    with output(target, overwrite) as temp:
        if temp.suffix.lower() in {".jpg", ".jpeg", ".pdf", ".bmp"} and picture.mode not in {
            "RGB",
            "L",
            "CMYK",
        }:
            layer = picture.convert("RGBA")
            picture = Image.new("RGB", layer.size, background)
            picture.paste(layer, mask=layer.getchannel("A"))
        picture.save(temp, **values)
