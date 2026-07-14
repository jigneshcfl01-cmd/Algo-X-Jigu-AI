from datetime import UTC, datetime
from typing import Any


def api_response(
    *,
    data: Any = None,
    message: str = "Success",
    code: str = "SUCCESS",
    request_id: str = "",
    correlation_id: str = "",
    api_version: str = "v1",
) -> dict[str, Any]:
    return {
        "success": True,
        "code": code,
        "message": message,
        "data": data if data is not None else {},
        "errors": [],
        "meta": {
            "request_id": request_id,
            "correlation_id": correlation_id,
            "timestamp": datetime.now(UTC).isoformat(),
            "api_version": api_version,
        },
    }


def error_response(
    *,
    code: str,
    message: str,
    errors: list[dict[str, str]] | None = None,
) -> dict[str, Any]:
    return {
        "success": False,
        "code": code,
        "message": message,
        "data": {},
        "errors": errors or [],
        "meta": {
            "request_id": "",
            "correlation_id": "",
            "timestamp": datetime.now(UTC).isoformat(),
            "api_version": "v1",
        },
    }
