<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio HTTP">
  </picture>
  <h1>Papilio HTTP</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Share authentication, error responses, pagination, conditional requests and upload policies across FastAPI and Litestar. The base package includes identity and permission checks and has no runtime dependencies.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
from papilio_http.errors import NotFoundError

assert NotFoundError().status_code == 404
```

## Authentication and permissions

Use [`AuthStore`](docs/auth.md) to return a 401 challenge for a missing identity and 403 for denied access. Select `BaseAuthStore` for the plain `Unauthenticated` and `Forbidden` exceptions. Bind guards once when registering protected routes.

```python
from papilio_http.auth import AuthStore, Perm

store = AuthStore(challenge="Bearer")
granted = Perm.read | Perm.update
assert Perm.allows(granted, Perm.update)
assert not Perm.allows(granted, Perm.delete)
```

## Optional features

`pydantic`, `msgspec`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cursor`

Example installation

```sh
python -m pip install ".[pydantic]"
```

## Related packages

[`papilio-fastapi`](https://github.com/PapilioAPI/papilio-fastapi) · [`papilio-litestar`](https://github.com/PapilioAPI/papilio-litestar) · [`papilio-files`](https://github.com/PapilioAPI/papilio-files) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-http/issues)
