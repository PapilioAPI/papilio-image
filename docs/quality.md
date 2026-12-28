# Image quality

## Images

~~~python
import papilio_image as image
from papilio_image import conversion as convertor

image.resize("photo.png", "thumbnail.webp", width=360, options=image.WebP(quality=80))
convertor.convert(
    "photo.png",
    "large.jpg",
    keep_icc=True,
    options=image.JPEG(quality=90, progressive=True, subsampling="4:4:4"),
)
image.compress("photo.png", "archive.png", options=image.PNG(compress_level=9))
image.compress("photo.png", "small.avif", options=image.AVIF(quality=65, speed=6))
chosen = image.fit_bytes("photo.png", "preview.jpg", 256_000)
~~~

JPEG, WebP and AVIF take quality from 1 through 100. PNG compression from 0
through 9 preserves pixels. WebP supports lossless mode and an effort setting
named method. JPEG subsampling affects sharp color edges. Use keep_exif and
keep_icc deliberately. EXIF may contain location data. fit_bytes searches for
a fitting quality at the original dimensions and checks the final size. It
raises FileTooLargeExc when it cannot meet the limit. The search assumes
approximately monotonic encoded size and makes no optimality guarantee.

Use image.adjust, color_space, text, border and background for individual edits.
thumbnails takes a mapping of destinations to bounding boxes. contact_sheet
lays out multiple sources. Pillow may decode the entire image. Use the vips
extra (includes Pillow) and image.large_thumbnail for large sources supported by libvips.
image.formats() lists Pillow's registered encoders.
