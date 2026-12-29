<div align="center">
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
    <a href="https://github.com/PapilioAPI/papilio-http/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-http/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Share authentication, error responses, pagination, conditional requests and upload policies across FastAPI and Litestar. The base package includes identity and permission checks and has no runtime dependencies.

## Installation

```sh
python -m pip install papilio-http
```

## Quickstart

Bind a permission check once. The sample user can read and update books, so the guard returns that user.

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

## Authentication and permissions

Use [`AuthStore`](https://github.com/PapilioAPI/papilio-http/blob/main/docs/auth.md) to return a 401 challenge for a missing identity and 403 for denied access. Select `BaseAuthStore` for the plain `Unauthenticated` and `Forbidden` exceptions. Bind guards once when registering protected routes.

```python
from papilio_http.auth import AuthStore, Perm

store = AuthStore(challenge="Bearer")
granted = Perm.read | Perm.update
assert Perm.allows(granted, Perm.update)
assert not Perm.allows(granted, Perm.delete)
```

## Optional features

`pydantic`, `msgspec`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cursor`

```sh
python -m pip install "papilio-http[pydantic]"
```

## Guides

- [Controller tools](https://github.com/PapilioAPI/papilio-http/blob/main/docs/controller-tools.md)
- [HTTP errors](https://github.com/PapilioAPI/papilio-http/blob/main/docs/errors.md)
- [Pagination metadata](https://github.com/PapilioAPI/papilio-http/blob/main/docs/pagination.md)
- [Rate limits](https://github.com/PapilioAPI/papilio-http/blob/main/docs/rate-limit.md)
- [JSON responses](https://github.com/PapilioAPI/papilio-http/blob/main/docs/responses.md)

## Related packages

[`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-http/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-http/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-http/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-http/blob/main/SECURITY.md)
