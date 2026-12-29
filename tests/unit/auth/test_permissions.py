from papilio_http.auth import Perm


def test_permissions_require_all_requested_bits() -> None:
    required = Perm.read | Perm.update
    assert Perm.allows(7, required)
    assert not Perm.allows(Perm.read, required)
    assert not Perm.allows(15, 0)
    assert not Perm.allows(-1, required)
    assert not Perm.allows(15, -1)
    assert Perm.allows(32, 32)


def test_any_bit_including_custom_masks() -> None:
    assert Perm.allows_any(Perm.read, Perm.read | Perm.update)
    assert Perm.allows_any(32, 33)
    assert not Perm.allows_any(32, 3)
    assert not Perm.allows_any(0, 0)
    assert not Perm.allows_any(-1, 1)
    assert not Perm.allows_any(2, -1)
