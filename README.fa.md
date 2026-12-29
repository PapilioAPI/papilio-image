<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Image">
  </picture>
  <h1>Papilio Image</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-image/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-image?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-image/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-image/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-image/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

خواندن مشخصات، بررسی ابعاد، ویرایش فریم، تغییر اندازه و تبدیل تصویر با تنظیم کیفیت.

کیفیت را برای فرمت خروجی تنظیم کنید. OCR و libvips فقط برای عملیات مربوط به همان بخش لازم‌اند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-image
```

</div>

## نمونهٔ استفاده

عرض تصویر را به ۱۶۰ پیکسل برسانید و ابعاد فایل WebP خروجی را بررسی کنید.

<div dir="ltr">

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

</div>

## امکانات اختیاری

`vips`, `ocr`, `all`

<div dir="ltr">

```sh
python -m pip install "papilio-image[vips]"
```

</div>

## راهنماهای کاربردی

- [Papilio Image](https://github.com/PapilioAPI/papilio-image/blob/main/docs/processing.md)
- [Image quality](https://github.com/PapilioAPI/papilio-image/blob/main/docs/quality.md)

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-av`](https://github.com/PapilioAPI/papilio-av) · [`papilio-pdf`](https://github.com/PapilioAPI/papilio-pdf) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-image/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-image/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-image/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-image/blob/main/SECURITY.md)

</div>
