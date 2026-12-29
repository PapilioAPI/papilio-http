from enum import IntFlag


class Perm(IntFlag):
    """Standard CRUD bits. Applications may use their own positive integer masks."""

    read = 1
    create = 2
    update = 4
    delete = 8

    @staticmethod
    def allows(granted: int, required: int) -> bool:
        """Require all requested bits and reject empty or negative masks."""
        return granted >= 0 and required > 0 and granted & required == required

    @staticmethod
    def allows_any(granted: int, choices: int) -> bool:
        """Accept at least one requested bit, including application-defined bits."""
        return granted >= 0 and choices > 0 and bool(granted & choices)


def require_mask(scope: str, permission: int) -> None:
    """Check a bitmask declaration once when a route or guard is bound."""
    if not scope or permission <= 0:
        raise ValueError("Expected a scope and a positive permission mask")
