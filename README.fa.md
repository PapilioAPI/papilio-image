<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Image">
  </picture>
  <h1>Papilio Image</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

خواندن مشخصات، بررسی ابعاد، ویرایش فریم، تغییر اندازه و تبدیل تصویر با تنظیم کیفیت.

کیفیت را برای فرمت خروجی تنظیم کنید. OCR و libvips فقط برای عملیات مربوط به همان بخش لازم‌اند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from papilio_image import WebP

settings = WebP(quality=80)
assert settings.quality == 80
```

## امکانات اختیاری

`vips`, `ocr`, `all`

نمونهٔ نصب

```sh
python -m pip install "papilio-files @ git+https://github.com/PapilioAPI/papilio-files.git@main" ".[vips]"
```

## بسته‌های مرتبط

[`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [`papilio-av`](https://github.com/PapilioAPI/papilio-av) · [`papilio-pdf`](https://github.com/PapilioAPI/papilio-pdf) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-image/issues)
