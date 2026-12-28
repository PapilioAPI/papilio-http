from collections.abc import AsyncGenerator, AsyncIterable

from papilio_files.tools.exceptions import FileTooLargeExc, FileTypeExc
from papilio_files.validation.aio import CheckedStream, FilePolicy

from ..errors import PayloadTooLargeError, UnsupportedMediaTypeError


class UploadPolicy(FilePolicy):
    """Translate both early and mid-stream policy failures to HTTP errors."""

    async def open(self, chunks: AsyncIterable[bytes]) -> CheckedStream:
        try:
            checked = await super().open(chunks)
        except FileTooLargeExc as exc:
            raise PayloadTooLargeError() from exc
        except FileTypeExc as exc:
            raise UnsupportedMediaTypeError() from exc

        async def read() -> AsyncGenerator[bytes, None]:
            try:
                async for chunk in checked:
                    yield chunk
            except FileTooLargeExc as exc:
                raise PayloadTooLargeError() from exc

        chunks = read()
        return CheckedStream(chunks, checked.mime_type)
