import pytest
from papilio_files.tools.exceptions import FilePropertyExc
from papilio_files.validation import extension

from papilio_image import validation

pillow = pytest.importorskip("PIL.Image")
image = pytest.importorskip("papilio_image")


@pytest.fixture
def photo(tmp_path):
    path = tmp_path / "a.png"
    pillow.new("RGB", (80, 40), "red").save(path)
    return path


@pytest.fixture
def dest(tmp_path):
    return tmp_path / "b.png"


def test_resize(photo, dest):
    image.resize(photo, dest, width=32)
    with pillow.open(dest) as result:
        assert result.size == (32, 16)


def test_rotate(photo, dest):
    image.rotate(photo, dest, 90)
    with pillow.open(dest) as result:
        assert result.size == (40, 80)


def test_watermark(photo, dest, tmp_path):
    stamp = tmp_path / "stamp.png"
    pillow.new("RGBA", (1, 1), "blue").save(stamp)
    image.watermark(photo, dest, stamp, position=(1, 1))
    with pillow.open(dest) as result:
        assert result.getpixel((1, 1)) == (0, 0, 255, 255)


def test_animation(photo, dest, tmp_path):
    image.grayscale(photo, dest)
    out = tmp_path / "movie.gif"
    image.animate([photo, dest], out)
    assert len(list(image.frames(out))) == 2


def test_policy(photo):
    extension(photo, (".png",), verify=True)
    assert validation.image(photo, verify=True).height == 40
    with pytest.raises(FilePropertyExc):
        validation.image(photo, max_pixels=10)


def test_exif(photo, dest, tmp_path):
    from papilio_image.metadata import image as inspect

    image.set_exif(photo, dest, {315: "author"})
    assert inspect(dest, exif=True).exif["Artist"] == "author"
    clean = tmp_path / "clean.png"
    image.strip_metadata(dest, clean)
    assert inspect(clean, exif=True).exif == {}


def test_quality(photo, tmp_path):
    from papilio_files.tools.exceptions import ConversionExc, FileTooLargeExc

    lossless = tmp_path / "lossless.webp"
    image.resize(photo, lossless, width=40, options=image.WebP(lossless=True))
    with pillow.open(lossless) as file:
        assert file.getpixel((0, 0)) == (255, 0, 0)
    with pytest.raises(ConversionExc):
        image.compress(photo, tmp_path / "bad.png", quality=50)
    with pytest.raises(FileTooLargeExc):
        image.fit_bytes(photo, tmp_path / "tiny.jpg", 5)
    assert not (tmp_path / "tiny.jpg").exists()


def test_many_thumbnails(photo, tmp_path):
    targets = {tmp_path / "small.jpg": (20, 20), tmp_path / "large.jpg": (50, 50)}
    image.thumbnails(photo, targets, options=image.JPEG(progressive=True, quality=88))
    for path, bounds in targets.items():
        with pillow.open(path) as file:
            assert file.width == bounds[0] and file.info["progressive"]


def test_large_image(tmp_path):
    pytest.importorskip("pyvips")
    from PIL import Image

    import papilio_image as image

    path = tmp_path / "test.jpg"
    Image.new("RGB", (640, 320)).save(path)
    target = tmp_path / "small.jpg"
    image.large_thumbnail(path, target, 160)
    with Image.open(target) as im:
        assert im.size == (160, 80)


def test_appended_zip(tmp_path):
    from zipfile import ZipFile

    from papilio_files import detection
    from PIL import Image

    path = tmp_path / "x.png"
    Image.new("RGB", (16, 16)).save(path)
    with ZipFile(path, "a") as archive:
        archive.writestr("a.txt", "hello")
    assert detection.signatures(path) == ("image/png", "application/zip")
    assert detection.encrypted(path) is False


def test_image_frames(tmp_path):
    from papilio_files.tools.exceptions import FilePropertyExc
    from PIL import Image

    from papilio_image import validation

    path = tmp_path / "animated.gif"
    Image.new("RGB", (8, 8), "blue").save(
        path, save_all=True, append_images=[Image.new("RGB", (8, 8), "red")]
    )
    assert validation.image(path, verify=True).frames == 2
    with pytest.raises(FilePropertyExc):
        validation.image(path, max_frames=1)


def test_avif(photo, tmp_path):
    from PIL import Image

    import papilio_image as image

    if ".avif" not in Image.registered_extensions():
        pytest.skip("AVIF unavailable")
    path = tmp_path / "small.avif"
    image.resize(photo, path, width=16, options=image.AVIF(quality=65))
    with Image.open(path) as result:
        assert result.width == 16
