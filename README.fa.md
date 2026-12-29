<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio HTTP">
  </picture>
  <h1>Papilio HTTP</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-http/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-http?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-http/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-http/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

احراز هویت، بررسی مجوز، پاسخ خطا، صفحه‌بندی، درخواست شرطی و سیاست دریافت فایل را بین FastAPI و Litestar به اشتراک بگذارید. احراز هویت و مجوزها در نصب پایه و بدون وابستگی خارجی در دسترس‌اند.

## نصب

<div dir="ltr">

```sh
python -m pip install papilio-http
```

</div>

## نمونهٔ استفاده

شرط مجوز را یک بار تعریف کنید. کاربر مثال امکان خواندن و ویرایش کتاب را دارد و بررسی دسترسی خود کاربر را برمی‌گرداند.

<div dir="ltr">

```python
import asyncio
from papilio_http.auth import BaseAuthStore, Perm

auth = BaseAuthStore()

@auth.authenticate
async def identity(context):
    return context.get("user")

@auth.authorize(Perm)
async def allowed(context, user, scope, permission):
    return Perm.allows(user.get(scope, 0), permission)

edit = auth.bind([("books", Perm.read)], any_of=[
    ("books", Perm.update), ("books", Perm.create),
])
user = {"books": Perm.read | Perm.update}
assert asyncio.run(edit({"user": user})) is user
```

</div>

## احراز هویت و مجوزها

با [`AuthStore`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md) نبود هویت به پاسخ ۴۰۱ همراه با هدر احراز هویت و رد دسترسی به ۴۰۳ تبدیل می‌شود. برای دریافت مستقیم خطاهای `Unauthenticated` و `Forbidden` از `BaseAuthStore` استفاده کنید. قواعد دسترسی را یک بار هنگام ثبت مسیرهای محافظت‌شده متصل کنید.

<div dir="ltr">

```python
from papilio_http.auth import AuthStore, Perm

store = AuthStore(challenge="Bearer")
granted = Perm.read | Perm.update
assert Perm.allows(granted, Perm.update)
assert not Perm.allows(granted, Perm.delete)
```

</div>

## امکانات اختیاری

`pydantic`, `msgspec`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cursor`

<div dir="ltr">

```sh
python -m pip install "papilio-http[pydantic]"
```

</div>

## راهنماهای کاربردی

- [Controller tools](https://github.com/PapilioAPI/papilio-http/blob/main/docs/controller-tools.md)
- [HTTP errors](https://github.com/PapilioAPI/papilio-http/blob/main/docs/errors.md)
- [Pagination metadata](https://github.com/PapilioAPI/papilio-http/blob/main/docs/pagination.md)
- [Rate limits](https://github.com/PapilioAPI/papilio-http/blob/main/docs/rate-limit.md)
- [JSON responses](https://github.com/PapilioAPI/papilio-http/blob/main/docs/responses.md)

## بسته‌های مرتبط

[`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-http/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-http/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-http/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-http/blob/main/SECURITY.md)

</div>
