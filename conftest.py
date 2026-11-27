"""Fixtures globales: contextos de API, login reutilizable y clientes de dominio.

Flujo:
    anon_request  -> contexto SIN token (tests de login / negativos)
    auth_session  -> hace login UNA vez por sesión y guarda token + userId
    api_request   -> contexto con header Authorization: <token> (para el resto de requests)
"""
from __future__ import annotations

from collections.abc import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Playwright

from api.auth_client import AuthClient, AuthSession
from api.cart_client import CartClient
from api.order_client import OrderClient
from api.product_client import ProductClient
from config.settings import settings

JSON_HEADERS = {"Content-Type": "application/json", "Accept": "application/json"}


def _new_context(playwright: Playwright, extra_headers: dict | None = None) -> APIRequestContext:
    return playwright.request.new_context(
        base_url=settings.base_url,
        extra_http_headers={**JSON_HEADERS, **(extra_headers or {})},
        timeout=settings.timeout_ms,
    )


@pytest.fixture(scope="session")
def credentials() -> dict:
    if not settings.has_credentials:
        pytest.skip("Faltan USER_EMAIL / USER_PASSWORD en el entorno o en .env")
    return {"email": settings.user_email, "password": settings.user_password}


@pytest.fixture(scope="session")
def anon_request(playwright: Playwright) -> Iterator[APIRequestContext]:
    ctx = _new_context(playwright)
    yield ctx
    ctx.dispose()


@pytest.fixture(scope="session")
def auth_session(anon_request: APIRequestContext, credentials: dict) -> AuthSession:
    """Login exitoso reutilizable: se ejecuta una sola vez por corrida."""
    return AuthClient(anon_request).login_and_get_session(credentials["email"], credentials["password"])


@pytest.fixture(scope="session")
def api_request(playwright: Playwright, auth_session: AuthSession) -> Iterator[APIRequestContext]:
    # Esta API recibe el token "crudo" en Authorization (sin el prefijo Bearer).
    ctx = _new_context(playwright, {"Authorization": auth_session.token})
    yield ctx
    ctx.dispose()


# ---- Clientes de dominio -------------------------------------------------
@pytest.fixture
def auth_client(anon_request) -> AuthClient:
    return AuthClient(anon_request)


@pytest.fixture
def product_client(api_request) -> ProductClient:
    return ProductClient(api_request)


@pytest.fixture
def cart_client(api_request) -> CartClient:
    return CartClient(api_request)


@pytest.fixture
def order_client(api_request) -> OrderClient:
    return OrderClient(api_request)


# ---- Datos compartidos ---------------------------------------------------
@pytest.fixture(scope="session")
def any_product(api_request) -> dict:
    """Primer producto del catálogo, usado como dato para carrito y órdenes."""
    response = ProductClient(api_request).get_all()
    assert response.ok, response.text()
    products = response.json()["data"]
    assert products, "El catálogo está vacío"
    return products[0]


@pytest.fixture
def created_order(order_client, any_product) -> Iterator[str]:
    """Crea una orden y la elimina al terminar el test (cleanup)."""
    response = order_client.create(any_product["_id"])
    assert response.status == 201, response.text()
    order_id = response.json()["orders"][0]
    yield order_id
    order_client.delete_order(order_id)


# ---- Allure: datos del ambiente en el reporte ----------------------------
def pytest_sessionfinish(session):
    alluredir = session.config.getoption("--alluredir", default=None)
    if not alluredir:
        return
    import os
    import platform
    from importlib.metadata import version

    os.makedirs(alluredir, exist_ok=True)
    with open(os.path.join(alluredir, "environment.properties"), "w", encoding="utf-8") as f:
        f.write(f"Base.URL={settings.base_url}\n")
        f.write(f"Python={platform.python_version()}\n")
        f.write(f"Playwright={version("playwright")}\n")
        f.write(f"OS={platform.system()} {platform.release()}\n")
