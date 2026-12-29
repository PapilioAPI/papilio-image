<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Image">
  </picture>
  <h1>Papilio Image</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Read image metadata, validate dimensions, edit frames, resize and encode images with format-specific quality options.

Pick output quality per image format. Install OCR or libvips support only for operations using those backends.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from papilio_image import WebP

settings = WebP(quality=80)
assert settings.quality == 80
```

## Optional features

`vips`, `ocr`, `all`

Example installation

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[vips]"
```

## Related packages

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-av`](https://github.com/PapilioAPI/papilio-av) · [`papilio-pdf`](https://github.com/PapilioAPI/papilio-pdf) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-image/issues)
