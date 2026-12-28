# Papilio Image

## Image operations

~~~python
import papilio_image as image
from papilio_image import validation


def preview(source, target):
    validation.image(source, max_pixels=40_000_000, verify=True)
    image.resize(source, target, width=800)
~~~

Use crop, rotate, flip, thumbnail, grayscale, blur, sharpen, watermark, compress,
set_exif or strip_metadata separately. Use frames for animation input and
animate for GIF or WebP output. The encoder can buffer multiple frames.
`convertor.image.formats()` lists the encoders in the current Pillow build.
