<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio HTTP">
  </picture>
  <h1>Papilio HTTP</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Share HTTP error mappings, typed envelopes, filters, pagination, conditional requests and upload policies across web frameworks.

Use the shared error and response contracts directly. Choose the FastAPI or Litestar adapter to connect them to a router.

## Install from source

Development build • Python >=3.11. Run in a virtual environment from the repository root.

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from papilio_http.errors import NotFoundError

assert NotFoundError().status_code == 404
```

## Optional features

`pydantic`, `msgspec`, `rate-limit`, `rate-limit-redis`, `search`, `files`, `cursor`

Example installation

```sh
python -m pip install "papilio-auth @ git+https://github.com/PapilioAPI/papilio-auth.git@main" ".[pydantic]"
```

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-http/issues)
