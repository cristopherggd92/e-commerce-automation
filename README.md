# E-commerce API Automation (Python + Pytest + Playwright)

Framework de automatización de API para https://rahulshettyacademy.com/client
(backend: `https://rahulshettyacademy.com/api/ecom/`) usando `APIRequestContext` de Playwright.

## Estructura

```
ecommerce-api-framework/
├── config/settings.py      # BASE_URL, credenciales y timeout desde variables de entorno / .env
├── api/                    # Capa de servicios (un cliente por dominio)
│   ├── endpoints.py        # Rutas centralizadas
│   ├── base_client.py      # Wrapper GET/POST/DELETE sobre APIRequestContext
│   ├── auth_client.py      # login, register, AuthSession(token, user_id)
│   ├── product_client.py
│   ├── cart_client.py
│   └── order_client.py
├── utils/allure_helpers.py # Adjunta request/response (enmascarados) al reporte Allure
├── data/test_data.py       # Datos no sensibles (casos negativos, país de orden...)
├── conftest.py             # Fixtures: anon_request, auth_session, api_request, clientes, cleanup
├── tests/api/              # test_auth, test_products, test_cart, test_orders
├── docs/casos_de_prueba.md # Matriz de casos propuestos
└── docs/allure.md          # Guía de reportes Allure
```

## Cómo funciona el login reutilizable

1. `anon_request`: contexto de Playwright **sin** token (para probar login y negativos).
2. `auth_session` (scope `session`): hace `POST auth/login` **una sola vez** por corrida y guarda `token` y `userId`.
3. `api_request` (scope `session`): nuevo contexto con `Authorization: <token>` en `extra_http_headers`,
   así cada cliente (`product_client`, `cart_client`, `order_client`) ya va autenticado sin repetir código.

> Esta API espera el token "crudo" en `Authorization` (sin `Bearer`).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # completa USER_EMAIL y USER_PASSWORD de tu cuenta de prueba
```

No hace falta `playwright install`: las pruebas de API no abren navegador.

## Ejecución

```bash
pytest                    # todo
pytest -m smoke           # solo críticos
pytest -m "auth and negative"
pytest tests/api/test_orders.py -v
```

Si faltan `USER_EMAIL` / `USER_PASSWORD`, los tests que necesitan sesión se marcan como **skipped** (no fallan).
En CI, define esas variables como secretos del pipeline; tienen prioridad sobre el `.env`.

## Reportes Allure

```bash
pytest
allure serve reports/allure-results
```
Guía completa (instalación de Java y CLI, historial, troubleshooting): [docs/allure.md](docs/allure.md).

## Próximos pasos sugeridos

- Validación de contratos con JSON Schema / Pydantic por endpoint.
- Ejecución en paralelo (`pytest-xdist`, un login por worker).
- Capa UI reutilizando `auth_session`: inyectar el token en `localStorage` del navegador para saltar el login de UI.
