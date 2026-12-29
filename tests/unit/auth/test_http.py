import pytest

from papilio_http.auth import AuthStore, Perm, protection
from papilio_http.errors import ForbiddenError, UnauthorizedError


@pytest.mark.anyio
async def test_protection_uses_the_configured_challenge_and_denies_missing_grants() -> None:
    assert protection(None, False) is None
    store = AuthStore(challenge="Basic")

    async def identify(user: object) -> object:
        return user

    async def check(context: object, user: object, scope: str, permission: Perm) -> bool:
        return user == "editor"

    store.authenticate(identify)
    store.authorize(Perm)(check)
    verify = protection(store, False, ("books", Perm.update))
    assert verify is not None
    with pytest.raises(UnauthorizedError) as missing:
        await verify(None)
    assert missing.value.status_code == 401
    assert missing.value.headers == {"WWW-Authenticate": "Basic"}
    with pytest.raises(ForbiddenError) as denied:
        await verify("reader")
    assert denied.value.status_code == 403
    assert await verify("editor") == "editor"
