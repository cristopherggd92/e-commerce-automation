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


## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # completa USER_EMAIL y USER_PASSWORD de tu cuenta de prueba
```


## Ejecución

```bash
pytest                    # todo
pytest -m smoke           # solo críticos
pytest -m "auth and negative"
pytest tests/api/test_orders.py -v
```


## Reportes Allure

```bash
pytest
allure serve reports/allure-results
```

## Próximas implementaciones

'''
Automatización UI Frontend
CI/CD Github actions


