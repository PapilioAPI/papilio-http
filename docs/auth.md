# Authentication and permissions

Use `AuthStore` for HTTP routes. It raises `UnauthorizedError` (401 with a challenge) or `ForbiddenError` (403). Use `BaseAuthStore` when you need the original plain exceptions outside a router. Both stores use the same permission checks.

Register an identity source and typed permission checks. Bind requirements once and evaluate only the requested rules.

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

## Binding and failure behavior

Use `auth.bind()` to require an identity. Attach a bound guard only where access is restricted. Resolve trusted identity through a verified session or token. An absent identity raises `Unauthenticated` before permission evaluation.

- Every required pair must pass. If provided, at least one pair in `any_of` must also pass.
- A callback may return a boolean or raise on denial. A normal return of `None` counts as success. An explicit `False` denies that check.
- Use `auth.bind_permissions(rules)` when the caller already has an identity. Await the result with `(context, user)`.
- Authorizers are selected by the precise type of each permission at bind time. Unknown permission types and empty alternative groups fail during registration.
- `Perm.allows` checks all bits. `Perm.allows_any` checks for overlap. Both reject nonpositive requirements and negative grants. Custom permissions can be ordinary enum members with their own registered callback.

The HTTP adapter decides how a denial becomes a response. Exceptions other than an explicit denial propagate to the application.
