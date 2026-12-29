<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio HTTP">
  </picture>
  <h1>Papilio HTTP</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

احراز هویت، بررسی مجوز، پاسخ خطا، صفحه‌بندی، درخواست شرطی و سیاست دریافت فایل را بین FastAPI و Litestar به اشتراک بگذارید. احراز هویت و مجوزها در نصب پایه و بدون وابستگی خارجی در دسترس‌اند.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_http.errors import NotFoundError

assert NotFoundError().status_code == 404
```

## احراز هویت و مجوزها

با [`AuthStore`](docs/auth.md) نبود هویت به پاسخ ۴۰۱ همراه با هدر احراز هویت و رد دسترسی به ۴۰۳ تبدیل می‌شود. برای دریافت مستقیم خطاهای `Unauthenticated` و `Forbidden` از `BaseAuthStore` استفاده کنید. قواعد دسترسی را یک بار هنگام ثبت مسیرهای محافظت‌شده متصل کنید.

```python
from papilio_http.auth import AuthStore, Perm

store = AuthStore(challenge="Bearer")
granted = Perm.read | Perm.update
assert Perm.allows(granted, Perm.update)
assert not Perm.allows(granted, Perm.delete)
```

## امکانات اختیاری

`pydantic`, `msgspec`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cursor`

نمونهٔ نصب

```sh
python -m pip install ".[pydantic]"
```

## بسته‌های مرتبط

[`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-http/issues)
