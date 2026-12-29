# Papilio HTTP guide

[Authentication and permissions](auth.md)

Share authentication, permissions, HTTP error mappings, typed envelopes, filters, pagination, conditional requests and upload policies across web frameworks.

```python
from papilio_http.errors import NotFoundError

assert NotFoundError().status_code == 404
```

## Guides

- [Controller tools](controller-tools.md)
- [HTTP errors](errors.md)
- [Pagination metadata](pagination.md)
- [Rate limits](rate-limit.md)
- [JSON responses](responses.md)
- [Search metadata](search.md)
- [Validation types](validation.md)

## Optional dependencies

- `pydantic` — `pydantic>=2.9,<3`, `typing-extensions>=4.12,<5`
- `msgspec` — `msgspec>=0.23,<1`
- `rate-limit` — `limits>=5.8,<6`
- `rate-limit-redis` — `papilio-http[rate-limit]`, `papilio-redis==0.1.0.dev0`
- `search` — `papilio-helpers==0.1.0.dev0`
- `files` — `papilio-files==0.1.0.dev0`
- `cursor` — `papilio-http[pydantic]`, `cryptography>=51.0.1,<52`
