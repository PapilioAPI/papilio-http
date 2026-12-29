"""Application-owned authentication and typed permission checks."""

from collections.abc import Awaitable, Callable, Iterable
from typing import TypeVar


class Unauthenticated(Exception):
    """The identity source did not return an identity."""


class Forbidden(Exception):
    """A rule denied access to the requested resource."""


_Authenticate = Callable[..., Awaitable[object]]
_Check = Callable[..., Awaitable[bool | None]]
_Rule = tuple[str, object]
_Bound = tuple[_Check, str, object]
_F = TypeVar("_F", bound=_Authenticate)
_C = TypeVar("_C", bound=_Check)


class BaseAuthStore:
    """Register one identity source and one decision function per permission type."""

    def __init__(self) -> None:
        self._identity: _Authenticate | None = None
        self._checks: dict[type, _Check] = {}

    def authenticate(self, callback: _F) -> _F:
        if self._identity is not None:
            raise ValueError("An authenticator is already registered")
        self._identity = callback
        return callback

    def authorize(self, permission_type: type) -> Callable[[_C], _C]:
        def register(callback: _C) -> _C:
            if permission_type in self._checks:
                raise ValueError(f"Duplicate authorizer for {permission_type}")
            self._checks[permission_type] = callback
            return callback

        return register

    def unauthenticated(self) -> Exception:
        return Unauthenticated()

    def forbidden(self) -> Exception:
        return Forbidden()

    def _resolve(self, rules: Iterable[_Rule]) -> tuple[_Bound, ...]:
        checks: list[_Bound] = []
        for scope, permission in rules:
            kind = type(permission)
            check = self._checks.get(kind)
            if check is None:
                raise ValueError(f"No authorizer registered for {kind}")
            checks.append((check, scope, permission))
        return tuple(checks)

    def bind_permissions(
        self, requirements: Iterable[_Rule] = (), *, any_of: Iterable[_Rule] | None = None
    ) -> Callable[[object, object], Awaitable[None]]:
        """Bind checks for a caller that already has an authenticated identity."""
        required = self._resolve(requirements)
        choices = self._resolve(any_of) if any_of is not None else ()
        if any_of is not None and not choices:
            raise ValueError("An alternative permission group cannot be empty")

        async def enforce(context: object, user: object) -> None:
            if user is None:
                raise self.unauthenticated()
            for check, scope, permission in required:
                allowed = await check(context, user, scope, permission)
                if allowed is False:
                    raise self.forbidden()
            if choices:
                for check, scope, permission in choices:
                    allowed = await check(context, user, scope, permission)
                    if allowed is not False:
                        return
                raise self.forbidden()

        return enforce

    def bind(
        self, requirements: Iterable[_Rule] = (), *, any_of: Iterable[_Rule] | None = None
    ) -> _Authenticate:
        """Resolve the identity once, then evaluate the preselected checks."""
        identity = self._identity
        if identity is None:
            raise ValueError("Register an authenticator before adding protected routes")
        enforce = self.bind_permissions(requirements, any_of=any_of)

        async def verify(request: object) -> object:
            user = await identity(request)
            await enforce(request, user)
            return user

        return verify
