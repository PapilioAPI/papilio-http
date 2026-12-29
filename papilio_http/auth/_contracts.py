from typing import Protocol, TypeVar

_Identity = TypeVar("_Identity", covariant=True)
_User = TypeVar("_User", contravariant=True)


class Verifier(Protocol[_Identity]):
    def verify(self, token: str, /) -> _Identity | None: ...


class Authorizer(Protocol[_User]):
    async def authorize(self, user: _User, scope: str, permission: int, /) -> None:
        """Return normally when allowed. Raise on denial."""
        ...
