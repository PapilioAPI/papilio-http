"""Translate authentication decisions to HTTP challenges and denials."""

from collections.abc import Awaitable, Callable

from papilio_auth import AuthStore as BaseAuthStore

from .errors import ForbiddenError, UnauthorizedError


class AuthStore(BaseAuthStore):
    def __init__(self, *, challenge: str = "Bearer") -> None:
        super().__init__()
        self.challenge = challenge

    def unauthenticated(self) -> UnauthorizedError:
        return UnauthorizedError(challenge=self.challenge)

    def forbidden(self) -> ForbiddenError:
        return ForbiddenError()


def protection(
    store: AuthStore | None,
    authenticated: bool,
    *rules: tuple[str, object],
) -> Callable[..., Awaitable[object]] | None:
    requirements = [(scope, perm) for scope, perm in rules if perm is not None]
    if not authenticated and not requirements:
        return None
    if store is None:
        raise ValueError("Protected routes require an AuthStore")
    return store.bind(requirements)
