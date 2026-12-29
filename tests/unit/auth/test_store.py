import pytest

from papilio_http.auth import BaseAuthStore, Forbidden, Perm, Unauthenticated


@pytest.mark.anyio
async def test_authentication_and_permission_are_distinct() -> None:
    store = BaseAuthStore()

    async def identify(value: object) -> object:
        return value

    async def check(context: object, user: object, scope: str, permission: Perm) -> bool:
        return user == "editor" and scope == "articles" and permission == Perm.update

    store.authenticate(identify)
    store.authorize(Perm)(check)
    verify = store.bind([("articles", Perm.update)])
    with pytest.raises(Unauthenticated):
        await verify(None)
    with pytest.raises(Forbidden):
        await verify("reader")
    assert await verify("editor") == "editor"


@pytest.mark.anyio
async def test_required_rules_precede_alternatives_and_short_circuit() -> None:
    store = BaseAuthStore()
    seen: list[object] = []

    async def identify(context: object) -> object:
        seen.append("identity")
        return context

    async def check(context: object, user: object, scope: str, permission: Perm) -> bool:
        seen.append(permission)
        return permission in (Perm.read, Perm.update)

    store.authenticate(identify)
    store.authorize(Perm)(check)
    choices = [("book", Perm.create), ("book", Perm.update), ("book", Perm.delete)]
    verify = store.bind([("book", Perm.read)], any_of=choices)
    assert await verify(0) == 0
    assert seen == ["identity", Perm.read, Perm.create, Perm.update]
    seen.clear()
    denied = store.bind_permissions([("book", Perm.delete)], any_of=choices)
    with pytest.raises(Forbidden):
        await denied(None, "member")
    assert seen == [Perm.delete]
    seen.clear()
    with pytest.raises(Unauthenticated):
        await denied(None, None)
    assert not seen


@pytest.mark.anyio
async def test_custom_permissions_can_reuse_a_verified_identity() -> None:
    store = BaseAuthStore()

    async def check(context: object, user: object, scope: str, permission: str) -> bool:
        if permission == "broken":
            raise RuntimeError("authorization failed")
        return user == "editor" and permission == "revise"

    store.authorize(str)(check)
    verify = store.bind_permissions(any_of=[("doc", "revise"), ("doc", "publish")])
    await verify(None, "editor")
    with pytest.raises(Forbidden):
        await verify(None, "reader")
    broken = store.bind_permissions(any_of=[("doc", "broken"), ("doc", "revise")])
    with pytest.raises(RuntimeError, match="authorization failed"):
        await broken(None, "editor")


def test_registration_rejects_empty_choices_and_unknown_or_duplicate_checkers() -> None:
    store = BaseAuthStore()
    with pytest.raises(ValueError, match="empty"):
        store.bind_permissions(any_of=[])
    with pytest.raises(ValueError, match="No authorizer"):
        store.bind_permissions([("doc", 1)])
    with pytest.raises(ValueError, match="authenticator"):
        store.bind()

    async def grant(*args: object) -> None:
        pass

    store.authorize(Perm)(grant)
    with pytest.raises(ValueError, match="Duplicate"):
        store.authorize(Perm)(grant)
    store.authenticate(grant)
    with pytest.raises(ValueError, match="already"):
        store.authenticate(grant)
