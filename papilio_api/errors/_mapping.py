from collections.abc import Callable, Mapping, Sequence
from inspect import signature
from typing import TypeAlias, TypeGuard

from ._http import HTTPError

Error: TypeAlias = HTTPError[Mapping[str, object] | None]
FailureStatus: TypeAlias = int | type[Error]
Converter: TypeAlias = Callable[..., Error]
ErrorHandlers: TypeAlias = Mapping[type[Exception] | tuple[type[Exception], ...], Converter]


def _is_error(handler: Converter) -> TypeGuard[type[Error]]:
    return isinstance(handler, type) and issubclass(handler, HTTPError)


def mappings(*layers: ErrorHandlers) -> dict[type[Exception], Converter]:
    """Resolve grouped declarations and overrides once during route registration."""
    result: dict[type[Exception], Converter] = {}
    for layer in layers:
        for keys, handler in layer.items():
            if _is_error(handler):
                try:
                    signature(handler).bind(code=None)
                except TypeError as exc:
                    raise TypeError(f"Provide a converter for {handler.__name__}") from exc
            for key in keys if isinstance(keys, tuple) else (keys,):
                result[key] = handler
    return result


def statuses(
    handlers: Mapping[type[Exception], Converter], failures: Sequence[FailureStatus]
) -> set[int]:
    result = {int(f if isinstance(f, int) else f.status_code) for f in failures}
    for handler in handlers.values():
        if _is_error(handler):
            result.add(handler.status_code.value)
    if any(code < 400 or code > 599 for code in result):
        raise ValueError("Failure status must be between 400 and 599")
    return result


def convert(handler: Converter, exc: Exception) -> Error:
    if _is_error(handler):
        code = getattr(exc, "code", None)
        return handler(code=code)
    return handler(exc)
