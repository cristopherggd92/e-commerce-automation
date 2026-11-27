import allure
import pytest

from api.base_client import BaseClient
from api.endpoints import Endpoints
from data.test_data import INVALID_LOGIN_CASES

pytestmark = [pytest.mark.auth, allure.epic("API E-commerce"), allure.feature("Autenticación")]


@pytest.mark.smoke
@pytest.mark.auth
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("TC_AUTH-01 Login exitoso devuelve token y userId")
def test_login_exitoso_devuelve_token_y_user_id(auth_client, credentials):
    response = auth_client.login(credentials["email"], credentials["password"])

    assert response.status == 200
    body = response.json()
    assert body["message"] == "Login Successfully"
    assert isinstance(body["token"], str) and len(body["token"]) > 20
    assert body["userId"]


@pytest.mark.smoke
@pytest.mark.auth
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("TC_AUTH-02 Token de sesión permite consumir endpoint protegido")
def test_token_de_sesion_permite_consumir_endpoint_protegido(auth_session, product_client):
    response = product_client.get_all()
    assert response.status == 200


@pytest.mark.negative
@pytest.mark.auth
@pytest.mark.parametrize(
    "email, password",
    [(email, pwd) for _, email, pwd in INVALID_LOGIN_CASES],
    ids=[case_id for case_id, *_ in INVALID_LOGIN_CASES],
)
@allure.title("TC_AUTH-03 Login inválido es rechazado")
def test_login_invalido_es_rechazado(auth_client, credentials, email, password):
    email = credentials["email"] if email is None else email

    response = auth_client.login(email, password)

    assert response.status in (400, 401, 422), response.text()
    assert "token" not in response.json()


@pytest.mark.negative
@pytest.mark.auth
@allure.title("TC_AUTH-04 Endpoint protegido sin token es rechazado")
def test_endpoint_protegido_sin_token_es_rechazado(anon_request):
    response = BaseClient(anon_request).post(Endpoints.ALL_PRODUCTS, json={"productName": ""})
    assert response.status == 401


@pytest.mark.negative
@pytest.mark.auth
@allure.title("TC_AUTH-05 Endpoint protegido con token inválido es rechazado")
def test_endpoint_protegido_con_token_invalido_es_rechazado(anon_request):
    response = BaseClient(anon_request).post(
        Endpoints.ALL_PRODUCTS,
        json={"productName": ""},
        headers={"Authorization": "token.invalido.123"},
    )
    assert response.status in (401, 403)
