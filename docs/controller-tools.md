# Controller tools

## Convert domain errors

Pass `exception_handlers=error_handlers()` to the Papilio application.
FastAPI and Litestar controllers both accept the following declarations.

```python
from papilio_http.errors import ConflictError, NotFoundError


class Reports(Controller):
    path = "/reports"
    failures = (401, 403)
    error_handlers = {(ReportMissing, FolderMissing): NotFoundError}

    @get("/{report_id:int}", error_handlers={ReportMissing: ConflictError})
    async def read(self, report_id: int) -> str:
        return await reports.read(report_id)
```

The route overrides the mapping for `ReportMissing` only. An error class
receives the original exception's `code` and supplies the status for OpenAPI.
Use a converter function when the error needs extra arguments, for example
`lambda exc: UnauthorizedError(challenge="Bearer", code=exc.code)`. Declare
the possible statuses of converters in `failures`. This setting documents a
response and does not enforce authentication or validation.

## Authenticate only the routes you protect

Register the application's token verifier and permission service in Dishka.
The verifier's synchronous `verify(token)` returns an identity or `None`.
The async `authorize(identity, scope, mask)` method must raise on denial.
Map any domain exception it raises with `error_handlers({Denied: ForbiddenError})`.

```python
from papilio_fastapi.dependencies.dishka import authenticate, authorize
from papilio_http.auth import Perm

current = authenticate(Tokens)
require = authorize(current, Policy)


class Reports(Controller):
    @get("/reports", dependencies=[require("reports", Perm.read)])
    async def reports(self) -> list[str]:
        return await service.list_reports()
```

For FastAPI use `Annotated[User, Depends(current)]` to receive the identity.
For Litestar import the two functions from
`papilio_litestar.dependencies.dishka` and set
`guards=[require("reports", Perm.read)]`. The guard populates `request.user`.
The four optional flags are read (1), create (2), update (4) and delete (8).
`Perm.allows(granted, required)` checks every required bit. HTTP methods
do not select a permission automatically.

## Check and stream file content

Install `papilio-http[files]` alongside your framework extra and install the
system libmagic library for MIME detection.

```python
from papilio_http.files import Image, UploadPolicy, Video
from papilio_fastapi.files import binary_request, binary_response, download, iter_upload

media = UploadPolicy(accept=(Image, Video), max_bytes=8 * 1024**2)


async def save(file):
    chunks = await media.open(iter_upload(file))
    return await storage.upload(chunks)
```

Use `request.stream()` for a raw body. The policy checks a prefix, forwards
those bytes and enforces the size limit throughout consumption. Handle
interrupted writes at the destination. A rejected MIME type produces 415
and exceeding the limit produces 413. Content sniffing cannot establish
that a file is safe to execute.

Use `download(chunks, filename=name, media_type=mime, size=length)` with a
source that stays open until the response finishes. Omit size if unknown.
For Litestar import `download` and `iter_upload` from `papilio_litestar.files`.
FastAPI accepts `openapi_extra=binary_request()` for raw uploads and
`responses=binary_response()` with a streaming response class for downloads.

## Declarative access

Use a store per application. With FastAPI and Dishka, bind the verifier and
authorization service at startup. The verifier returns the identity or None.
The service raises on denial. Map domain exceptions through error_handlers.

```python
from papilio_fastapi import Controller, FastAPI, get
from papilio_fastapi.dependencies.dishka import DishkaAuthStore
from papilio_http.auth import Perm

auth = DishkaAuthStore()
auth.bearer()
auth.permission(Perm)


class Reports(Controller):
    scope = "reports"

    @get("/reports", perms=Perm.read)
    async def read(self) -> list[str]:
        return []


app = FastAPI(auth_store=auth, controllers=[Reports])
```

The default Dishka keys are `Verifier` and `Authorizer` from
`papilio_http.auth`. Register the services once in your provider.

```python
from papilio_http.auth import Authorizer, Verifier

provider.alias(Tokens, provides=Verifier)
provider.alias(Policy, provides=Authorizer)
```

If your services use other keys, pass them directly with `auth.bearer(Tokens)`
and `auth.permission(Perm, Policy)`. Both forms resolve the service from the
current request. Connect the request container with `setup_dishka` as usual. Public routes
need no declaration. Set auth=True for identity alone. The verified identity
is available as request.state.identity. A controller requirement and a route
requirement must both pass. No HTTP method selects a permission implicitly.

For either framework, set auth_store on a controller or its base class.
Litestar uses its native handler options and exposes request.user. Register
async callbacks on a papilio_http.auth.AuthStore for custom credentials and
permission objects. Set challenge to the authentication scheme in use.

```python
from enum import Enum

from papilio_http.auth import AuthStore

auth = AuthStore(challenge="Session")


class Action(Enum):
    export = "export"


@auth.authenticate
async def identify(request):
    return await sessions.lookup(request.cookies.get("session"))


@auth.authorize(Action)
async def check(request, user, scope, permission):
    return await policy.allows(user, scope, permission)


class Reports(Controller):
    auth_store = auth
    scope = "reports"

    @get("/export", perms=Action.export)
    async def export(self) -> str:
        return "ready"
```

A missing identity produces 401. Return False for 403 or raise a mapped
exception. Returning True or completing a raise-on-denial check allows access.
An unregistered permission type stops route registration.
