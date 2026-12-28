from collections.abc import Callable, Iterable
from typing import Generic, Literal, TypeVar, overload

from ._internal.envelope import IndexedError, ItemError, item_errors
from ._internal.problem import ValidationIssueDetails

try:
    from msgspec import UNSET, Struct, UnsetType
except ModuleNotFoundError as error:
    if error.name != "msgspec":
        raise
    raise ModuleNotFoundError(
        "Install papilio-http[msgspec] to use msgspec response models.", name=error.name
    ) from error

_Out = TypeVar("_Out")
_Item = TypeVar("_Item")
_Meta = TypeVar("_Meta")


class Result(Struct, Generic[_Item], frozen=True):
    """The data returned by a successful JSON response."""

    data: _Item
    success: Literal[True] = True


class PartialResult(Struct, Generic[_Item], frozen=True):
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


class ResultMeta(Struct, Generic[_Item, _Meta], frozen=True):
    """The data and typed metadata returned by a successful JSON response."""

    data: _Item
    meta: _Meta
    success: Literal[True] = True


class Page(Struct, Generic[_Item, _Meta], frozen=True):
    """A list of items and the application's typed page metadata."""

    data: list[_Item]
    meta: _Meta
    success: Literal[True] = True


class Error(Struct, Generic[_Meta], frozen=True):
    """An RFC 9457 error body with optional typed metadata."""

    type: str
    title: str
    status: int
    detail: str
    instance: str | UnsetType = UNSET
    code: str | UnsetType = UNSET
    errors: list[ValidationIssueDetails] | UnsetType = UNSET
    meta: _Meta | UnsetType = UNSET
    success: Literal[False] = False


DefaultError = Error[dict[str, object]]
