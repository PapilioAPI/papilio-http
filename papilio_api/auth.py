"""Application-owned authentication and typed permission checks."""

from collections.abc import Awaitable, Callable
from typing import TypeVar

from .errors import ForbiddenError, UnauthorizedError

_Authenticate = Callable[..., Awaitable[object]]
_Check = Callable[..., Awaitable[bool | None]]
_F = TypeVar("_F", bound=_Authenticate)
_C = TypeVar("_C", bound=_Check)


class AuthStore:
    """Register one identity source and one decision function per permission type."""

    def __init__(self, *, challenge: str = "Bearer") -> None:
        self.challenge = challenge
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

    def bind(self, requirements: list[tuple[str, object]]) -> _Authenticate:
        identity = self._identity
        if identity is None:
            raise ValueError("Register an authenticator before adding protected routes")
        checks: list[tuple[_Check, str, object]] = []
        for scope, permission in requirements:
            kind = type(permission)
            if kind not in self._checks:
                raise ValueError(f"No authorizer registered for {kind}")
            checks.append((self._checks[kind], scope, permission))

        async def verify(request: object) -> object:
            user = await identity(request)
            if user is None:
                raise UnauthorizedError(challenge=self.challenge)
            for check, scope, permission in checks:
                allowed = await check(request, user, scope, permission)
                if allowed is False:
                    raise ForbiddenError()
            return user

        return verify


def protection(
    store: AuthStore | None,
    authenticated: bool,
    *rules: tuple[str, object],
) -> _Authenticate | None:
    requirements = [(scope, perm) for scope, perm in rules if perm is not None]
    if not authenticated and not requirements:
        return None
    if store is None:
        raise ValueError("Protected routes require an AuthStore")
    return store.bind(requirements)
