from collections.abc import AsyncGenerator, AsyncIterable

from papilio_tools.files import CheckedStream, FilePolicy, FileTooLarge, FileTypeRejected

from ..errors import PayloadTooLargeError, UnsupportedMediaTypeError


class UploadPolicy(FilePolicy):
    """Translate both early and mid-stream policy failures to HTTP errors."""

    async def open(self, chunks: AsyncIterable[bytes]) -> CheckedStream:
        try:
            checked = await super().open(chunks)
        except FileTooLarge as exc:
            raise PayloadTooLargeError() from exc
        except FileTypeRejected as exc:
            raise UnsupportedMediaTypeError() from exc

        async def read() -> AsyncGenerator[bytes, None]:
            try:
                async for chunk in checked:
                    yield chunk
            except FileTooLarge as exc:
                raise PayloadTooLargeError() from exc

        chunks = read()
        return CheckedStream(chunks, checked.mime_type)
