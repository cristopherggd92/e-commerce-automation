"""Cliente base sobre Playwright APIRequestContext. Los clientes de dominio heredan de aquí.

Cada llamada queda registrada como un *step* en Allure con su request y response adjuntos.
"""
from __future__ import annotations

from typing import Any

import allure
from playwright.sync_api import APIRequestContext, APIResponse

from utils.allure_helpers import attach_exchange


class BaseClient:
    def __init__(self, request: APIRequestContext) -> None:
        self.request = request

    def _send(self, method: str, path: str, json: Any = None, **kwargs: Any) -> APIResponse:
        with allure.step(f"{method} {path}"):
            if json is not None:
                kwargs["data"] = json
            response = self.request.fetch(path, method=method, **kwargs)
            attach_exchange(method, path, json if json is not None else kwargs.get("params"), response)
            return response

    def get(self, path: str, **kwargs: Any) -> APIResponse:
        return self._send("GET", path, **kwargs)

    def post(self, path: str, json: Any = None, **kwargs: Any) -> APIResponse:
        return self._send("POST", path, json=json, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> APIResponse:
        return self._send("DELETE", path, **kwargs)
