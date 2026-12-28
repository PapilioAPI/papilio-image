from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class ImageInfo:
    format: str | None
    width: int
    height: int
    mode: str
    exif: dict[str, object]
    frames: int = 1
    has_icc: bool = False


def image(path: str | Path, *, exif: bool = False) -> ImageInfo:
    from papilio_files.diagnostics import translate
    from papilio_files.tools.exceptions import MetadataExc
    from PIL import ExifTags, Image

    with (
        translate(MetadataExc, "image", OSError, Image.DecompressionBombError),
        Image.open(path) as src,
    ):
        tags = {ExifTags.TAGS.get(k, str(k)): v for k, v in src.getexif().items()} if exif else {}
        return ImageInfo(
            src.format,
            src.width,
            src.height,
            src.mode,
            tags,
            getattr(src, "n_frames", 1),
            bool(src.info.get("icc_profile")),
        )
