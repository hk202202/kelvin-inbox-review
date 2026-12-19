"""Live review desk. Serves the Thursday pack. Nothing is sent."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Iterable, List, Tuple

from inbox_review.pipeline import DEFAULT_INPUT, load_sample, review_inbox

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"

StartResponse = Callable[[str, List[Tuple[str, str]]], None]


def _response(
    start_response: StartResponse,
    status: str,
    body: bytes,
    content_type: str,
) -> Iterable[bytes]:
    start_response(
        status,
        [
            ("Content-Type", content_type),
            ("Content-Length", str(len(body))),
            ("Cache-Control", "no-store"),
        ],
    )
    return [body]


def _file(start_response: StartResponse, path: Path, content_type: str) -> Iterable[bytes]:
    return _response(start_response, "200 OK", path.read_bytes(), content_type)


def app(environ: dict, start_response: StartResponse) -> Iterable[bytes]:
    path = environ.get("PATH_INFO") or "/"
    method = environ.get("REQUEST_METHOD") or "GET"

    if method not in {"GET", "HEAD"}:
        return _response(
            start_response,
            "405 Method Not Allowed",
            b"This desk only reads the review pack.",
            "text/plain; charset=utf-8",
        )

    if path == "/":
        return _file(start_response, WEB / "index.html", "text/html; charset=utf-8")
    if path == "/app.css":
        return _file(start_response, WEB / "app.css", "text/css; charset=utf-8")
    if path == "/app.js":
        return _file(start_response, WEB / "app.js", "text/javascript; charset=utf-8")
    if path in {"/favicon.ico", "/favicon.svg"}:
        return _file(start_response, WEB / "favicon.svg", "image/svg+xml")
    if path == "/api/review":
        result = review_inbox(load_sample(DEFAULT_INPUT))
        body = json.dumps(result, ensure_ascii=False).encode("utf-8")
        return _response(start_response, "200 OK", body, "application/json; charset=utf-8")

    return _response(
        start_response,
        "404 Not Found",
        b"Not found.",
        "text/plain; charset=utf-8",
    )
