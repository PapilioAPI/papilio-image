# Papilio Image guide

Read image metadata, validate dimensions, edit frames, resize and encode images with format-specific quality options.

```python
from papilio_image import WebP

settings = WebP(quality=80)
assert settings.quality == 80
```

## Guides

- [Papilio Image](processing.md)
- [Image quality](quality.md)

## Optional dependencies

- `vips` — `pyvips[binary]>=3.1,<4`
- `ocr` — `tesserocr>=2.9,<3`
- `all` — `papilio-image[ocr,vips]`
