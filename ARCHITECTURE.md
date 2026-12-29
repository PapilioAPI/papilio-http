# Papilio HTTP architecture

Share authentication, permissions, HTTP error mappings, typed envelopes, filters, pagination, conditional requests and upload policies across web frameworks.

## Usage boundary

Use the shared error and response contracts directly. Choose the FastAPI or Litestar adapter to connect them to a router.

## Package boundary

The repository builds `papilio_http` from the directory of the same name at the repository root. Start at [the public API](papilio_http/__init__.py).

The package groups its public code under [`auth`](docs/auth.md), `errors`, `files`, `pagination`, `ratelimit`, `responses`, `search`, `transport`, `val`.

## Family dependencies

```mermaid
graph LR
    papilio-http -. optional .-> papilio-files
    papilio-http -. optional .-> papilio-helpers
    papilio-http -. optional .-> papilio-redis
```

## Import migration

This project owns the shared functionality extracted from `papilio-api`. Import it through `papilio_http`. [See usage](docs/README.md).
