from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import Generic, Literal, TypeVar, overload

from ._internal.envelope import IndexedError, ItemError, item_errors
from ._internal.problem import ValidationIssueDetails

_Out = TypeVar("_Out")
_Item = TypeVar("_Item")
_Meta = TypeVar("_Meta")


@dataclass(frozen=True, slots=True)
class Result(Generic[_Item]):
    """The data returned by a successful JSON response."""

    data: _Item
    success: Literal[True] = True


@dataclass(frozen=True, slots=True)
class PartialResult(Generic[_Item]):
    """The completed results and the failures of independently processed items."""

    data: _Item
    errors: list[ItemError]
    success: Literal[True] = True


@overload
def partial(
    items: Iterable[_Item],
    errors: Iterable[IndexedError],
    *location: str | int,
    transform: None = None,
    suffix: tuple[str | int, ...] = (),
) -> PartialResult[list[_Item]]: ...


@overload
def partial(
    items: Iterable[_Item],
    errors: Iterable[IndexedError],
    *location: str | int,
    transform: Callable[[_Item], _Out],
    suffix: tuple[str | int, ...] = (),
) -> PartialResult[list[_Out]]: ...


def partial(
    items: Iterable[_Item],
    errors: Iterable[IndexedError],
    *location: str | int,
    transform: Callable[[_Item], _Out] | None = None,
    suffix: tuple[str | int, ...] = (),
) -> PartialResult[list[_Item]] | PartialResult[list[_Out]]:
    """Build a partial response from independent success and error iterables."""
    issues = item_errors(errors, *location, suffix=suffix)
    if transform is None:
        data = list(items)
        return PartialResult(data=data, errors=issues)
    converted = [transform(item) for item in items]
    return PartialResult(data=converted, errors=issues)


@dataclass(frozen=True, slots=True)
class ResultMeta(Generic[_Item, _Meta]):
    """The data and typed metadata returned by a successful JSON response."""

    data: _Item
    meta: _Meta
    success: Literal[True] = True


@dataclass(frozen=True, slots=True)
class Page(Generic[_Item, _Meta]):
    """A list of items and the application's typed page metadata."""

    data: list[_Item]
    meta: _Meta
    success: Literal[True] = True


@dataclass(frozen=True, slots=True)
class Error(Generic[_Meta]):
    """An RFC 9457 error body with optional typed metadata."""

    type: str
    title: str
    status: int
    detail: str
    instance: str | None = None
    code: str | None = None
    errors: list[ValidationIssueDetails] | None = None
    meta: _Meta | None = None
    success: Literal[False] = False
