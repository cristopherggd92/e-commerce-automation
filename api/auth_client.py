from __future__ import annotations

from dataclasses import dataclass

from playwright.sync_api import APIResponse

from api.base_client import BaseClient
from api.endpoints import Endpoints


@dataclass(frozen=True)
class AuthSession:
    """Resultado de un login exitoso; se comparte entre tests vía fixture."""
    token: str
    user_id: str
    email: str


class AuthClient(BaseClient):
    def login(self, email: str, password: str) -> APIResponse:
        return self.post(Endpoints.LOGIN, json={"userEmail": email, "userPassword": password})

    def login_and_get_session(self, email: str, password: str) -> AuthSession:
        response = self.login(email, password)
        assert response.ok, f"Login falló ({response.status}): {response.text()}"
        body = response.json()
        assert body.get("token"), f"La respuesta de login no trae token: {body}"
        return AuthSession(token=body["token"], user_id=body["userId"], email=email)

    def register(self, payload: dict) -> APIResponse:
        return self.post(Endpoints.REGISTER, json=payload)
