<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio HTTP">
  </picture>
  <h1>Papilio HTTP</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

قراردادهای مشترک خطا، پاسخ، فیلتر، صفحه‌بندی، درخواست شرطی و دریافت فایل در HTTP.

قراردادهای خطا و پاسخ را مستقل استفاده کنید. برای اتصال به روتر، بستهٔ FastAPI یا Litestar را انتخاب کنید.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" .
```

وابستگی‌های خانواده از شاخهٔ اصلی دریافت می‌شوند. برای نصب تکرارپذیر، شناسهٔ کامیت را جایگزین `main` کنید.

## نمونه

```python
from papilio_http.errors import NotFoundError

assert NotFoundError().status_code == 404
```

## امکانات اختیاری

`pydantic`, `msgspec`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cursor`

نمونهٔ نصب

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" ".[pydantic]"
```

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-http/issues)
