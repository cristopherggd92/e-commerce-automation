"""Adjunta cada request/response al reporte Allure, ocultando datos sensibles."""
from __future__ import annotations

import json
from typing import Any

import allure
from playwright.sync_api import APIResponse

SENSITIVE_KEYS = {"authorization", "userpassword", "confirmpassword", "password", "token"}
MASK = "***"


def _mask(value: Any) -> Any:
    if isinstance(value, dict):
        return {k: (MASK if k.lower() in SENSITIVE_KEYS else _mask(v)) for k, v in value.items()}
    if isinstance(value, list):
        return [_mask(v) for v in value]
    return value


def _pretty(value: Any) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False)


def attach_exchange(method: str, path: str, payload: Any, response: APIResponse) -> None:
    allure.attach(
        _pretty({"method": method, "url": response.url, "body": _mask(payload)}),
        name=f"Request {method} {path}",
        attachment_type=allure.attachment_type.JSON,
    )
    try:
        body: Any = _mask(response.json())
    except Exception:
        body = response.text()
    allure.attach(
        _pretty({"status": response.status, "headers": _mask(response.headers), "body": body}),
        name=f"Response {response.status}",
        attachment_type=allure.attachment_type.JSON,
    )
