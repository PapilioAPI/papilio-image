from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, ClassVar, Literal

from PIL import Image


@dataclass(frozen=True, slots=True, kw_only=True)
class JPEG:
    suffixes: ClassVar = (".jpg", ".jpeg")
    quality: int = 85
    progressive: bool = False
    optimize: bool = False
    subsampling: Literal["4:4:4", "4:2:2", "4:2:0"] = "4:2:0"


@dataclass(frozen=True, slots=True, kw_only=True)
class WebP:
    suffixes: ClassVar = (".webp",)
    quality: int = 85
    lossless: bool = False
    method: int = 4


@dataclass(frozen=True, slots=True, kw_only=True)
class AVIF:
    suffixes: ClassVar = (".avif",)
    quality: int = 85
    speed: int = 6


@dataclass(frozen=True, slots=True, kw_only=True)
class PNG:
    suffixes: ClassVar = (".png",)
    compress_level: int = 6


Options = JPEG | WebP | AVIF | PNG


def settings(
    target: str | Path, options: Options | None, quality: int | None = None
) -> dict[str, Any]:
    suffix = Path(target).suffix.lower()
    if options is not None:
        if suffix not in options.suffixes or quality is not None:
            raise ValueError("Provide settings for the target format only once")
        values = asdict(options)
    elif suffix in {".jpg", ".jpeg", ".webp", ".avif"}:
        values = {"quality": 85 if quality is None else quality}
    elif quality is not None:
        raise ValueError("This format does not accept quality")
    else:
        return {}
    for key, low, high in (
        ("quality", 1, 100),
        ("compress_level", 0, 9),
        ("method", 0, 6),
        ("speed", 0, 10),
    ):
        if key in values and not low <= values[key] <= high:
            raise ValueError(f"{key} must be in {low}..{high}")
    return values


def formats() -> tuple[str, ...]:
    Image.init()
    return tuple(sorted(Image.SAVE))
