from collections.abc import Mapping
from sys import version_info
from typing import Literal, NotRequired

if version_info < (3, 12):
    from typing_extensions import TypedDict
else:
    from typing import TypedDict


class ValidationIssueDetails(TypedDict):
    """Public location and message for one failed input rule."""

    location: tuple[str | int, ...]
    detail: NotRequired[str]
    code: NotRequired[str]


class Error(TypedDict):
    """An RFC 9457 error body with optional application codes and validation issues."""

    type: str
    title: str
    status: int
    success: Literal[False]
    detail: str
    instance: NotRequired[str]
    code: NotRequired[str]
    errors: NotRequired[list[ValidationIssueDetails]]
    meta: NotRequired[Mapping[str, object]]
