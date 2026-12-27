from pathlib import Path
from typing import Literal

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

from ._io import read, save
from ._options import Options


def color_space(
    source: str | Path,
    target: str | Path,
    mode: Literal["RGB", "RGBA", "CMYK", "L"],
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "color_space") as src:
        save(src.convert(mode), target, overwrite, options=options)


def adjust(
    source: str | Path,
    target: str | Path,
    *,
    brightness: float = 1,
    contrast: float = 1,
    saturation: float = 1,
    gamma: float = 1,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    if min(brightness, contrast, saturation) < 0 or gamma <= 0:
        raise ValueError("Invalid adjustment")
    with read(source, "adjust") as src:
        picture = src.convert("RGBA")
        for effect, value in (
            (ImageEnhance.Brightness, brightness),
            (ImageEnhance.Contrast, contrast),
            (ImageEnhance.Color, saturation),
        ):
            if value != 1:
                picture = effect(picture).enhance(value)
        if gamma != 1:
            curve = [round(255 * (i / 255) ** (1 / gamma)) for i in range(256)]
            picture = picture.point(curve * 3 + list(range(256)))
        save(picture, target, overwrite, options=options)


def background(
    source: str | Path,
    target: str | Path,
    color: str,
    *,
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "background") as src:
        layer = src.convert("RGBA")
        canvas = Image.new("RGB", src.size, color)
        canvas.paste(layer, mask=layer.getchannel("A"))
        save(canvas, target, overwrite, options=options)


def border(
    source: str | Path,
    target: str | Path,
    padding: int | tuple[int, int, int, int],
    *,
    color: str = "white",
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "border") as src:
        save(ImageOps.expand(src, border=padding, fill=color), target, overwrite, options=options)


def text(
    source: str | Path,
    target: str | Path,
    value: str,
    *,
    font: str | Path,
    size: int,
    position: tuple[int, int] = (0, 0),
    fill: str = "white",
    options: Options | None = None,
    overwrite: bool = False,
) -> None:
    with read(source, "text") as src:
        face = ImageFont.truetype(str(font), size)
        ImageDraw.Draw(src).text(position, value, font=face, fill=fill)
        save(src, target, overwrite, options=options)
