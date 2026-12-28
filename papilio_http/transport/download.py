from urllib.parse import quote


def download_headers(filename: str, size: int | None, inline: bool) -> dict[str, str]:
    if (
        not filename
        or filename in {".", ".."}
        or any(c in "/\\" or ord(c) < 32 or ord(c) == 127 for c in filename)
    ):
        raise ValueError("Expected a file name without path or control characters")
    mode = "inline" if inline else "attachment"
    encoded = quote(filename, safe="")
    name = f'filename="{filename}"' if encoded == filename else f"filename*=UTF-8''{encoded}"
    headers = {"Content-Disposition": f"{mode}; {name}", "X-Content-Type-Options": "nosniff"}
    if size is not None:
        if size < 0:
            raise ValueError("size must be non-negative")
        headers["Content-Length"] = str(size)
    return headers
