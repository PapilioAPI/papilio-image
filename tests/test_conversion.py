
import pytest

from papilio_image import metadata


def test_image(tmp_path):
    pillow = pytest.importorskip("PIL.Image")
    from papilio_image import conversion as image

    src = tmp_path / "example.png"
    dst = tmp_path / "result.jpg"
    pillow.new("RGBA", (100, 50)).save(src)
    image.convert(src, dst, fit=(50, 50))
    info = metadata.image(dst)
    assert (info.format, info.width, info.height) == ("JPEG", 50, 25)
