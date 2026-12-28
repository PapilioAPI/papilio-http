from typing import ClassVar, assert_type

from papilio_http.errors import batch_error
from papilio_http.responses import ItemError, dataclass, msgspec, pydantic


class Missing:
    code: ClassVar[str] = "missing"

    def __init__(self, index: int | None) -> None:
        self.index = index


def test_partial_accepts_independent_iterators() -> None:
    result = dataclass.partial(iter([4, 2]), iter([Missing(1)]), "query", "ids")
    assert_type(result, dataclass.PartialResult[list[int]])
    assert result.data == [4, 2]
    assert result.errors == [ItemError(("query", "ids", 1), "missing")]


def test_partial_converts_only_successes() -> None:
    result = pydantic.partial([4, 2], [Missing(0)], "body", "items", transform=str, suffix=("id",))
    assert_type(result, pydantic.PartialResult[list[str]])
    assert result.data == ["4", "2"]
    assert result.errors == [ItemError(("body", "items", 0, "id"), "missing")]


def test_partial_preserves_unindexed_errors() -> None:
    result = msgspec.partial([4], [Missing(None)], "body", "items", transform=str)
    assert_type(result, msgspec.PartialResult[list[str]])
    assert result.data == ["4"]
    assert result.errors == [ItemError(("body", "items"), "missing")]


def test_batch_error_keeps_group_and_item_codes() -> None:
    error = batch_error(iter([Missing(1)]), "body", "items", code="failed", suffix=("id",))
    assert error.to_error()["code"] == "failed"
    assert error.to_error().get("issues") == [
        {"location": ("body", "items", 1, "id"), "code": "missing"}
    ]
