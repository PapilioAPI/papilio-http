from collections.abc import AsyncGenerator

import pytest

from papilio_http.errors import PayloadTooLargeError, UnsupportedMediaTypeError
from papilio_http.files import PDF, Image, UploadPolicy


async def chunks(*parts: bytes) -> AsyncGenerator[bytes, None]:
    for part in parts:
        yield part


@pytest.mark.anyio
async def test_content_check_replays_the_signature() -> None:
    checked = await UploadPolicy(accept=(PDF,)).open(chunks(b"%PD", b"F-1.6\n"))
    assert checked.mime_type == PDF
    assert b"".join([part async for part in checked]) == b"%PDF-1.6\n"


@pytest.mark.anyio
async def test_unsupported_content_returns_415() -> None:
    with pytest.raises(UnsupportedMediaTypeError) as raised:
        await UploadPolicy(accept=(Image,)).open(chunks(b"%PDF-1.6\n"))
    assert raised.value.status_code == 415


@pytest.mark.anyio
async def test_size_limit_applies_during_consumption() -> None:
    checked = await UploadPolicy(max_bytes=3).open(chunks(b"abc", b"d"))
    with pytest.raises(PayloadTooLargeError) as raised:
        async for _ in checked:
            pass
    assert raised.value.status_code == 413
