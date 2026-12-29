<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Image">
  </picture>
  <h1>Papilio Image</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-image/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-image?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-image/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-image/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Read image metadata, validate dimensions, edit frames, resize and encode images with format-specific quality options.

Pick output quality per image format. Install OCR or libvips support only for operations using those backends.

## Installation

```sh
python -m pip install papilio-image
```

## Quickstart

Resize a local image to 160 pixels wide. Check the dimensions of the saved WebP file after conversion.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
from papilio_image import resize

with TemporaryDirectory() as folder:
    source = Path(folder) / "cover.png"
    target = Path(folder) / "thumb.webp"
    Image.new("RGB", (640, 320), "navy").save(source)
    resize(source, target, width=160)
    with Image.open(target) as thumbnail:
        assert thumbnail.size == (160, 80)
```

## Optional features

`vips`, `ocr`, `all`

```sh
python -m pip install "papilio-image[vips]"
```

## Guides

- [Papilio Image](https://github.com/PapilioAPI/papilio-image/blob/main/docs/processing.md)
- [Image quality](https://github.com/PapilioAPI/papilio-image/blob/main/docs/quality.md)

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-av`](https://github.com/PapilioAPI/papilio-av) · [`papilio-pdf`](https://github.com/PapilioAPI/papilio-pdf) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-image/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-image/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-image/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-image/blob/main/SECURITY.md)
