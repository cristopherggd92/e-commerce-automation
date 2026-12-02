import allure
import pytest

pytestmark = [pytest.mark.orders, allure.epic("API E-commerce"), allure.feature("Órdenes")]


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Crear orden")
def test_crear_orden(created_order):
    assert created_order


@allure.title("Orden aparece en historial del cliente")
def test_orden_aparece_en_historial_del_cliente(order_client, auth_session, created_order):
    response = order_client.get_for_customer(auth_session.user_id)

    assert response.status == 200
    assert created_order in [o["_id"] for o in response.json()["data"]]


@allure.title("Detalle de orden")
def test_detalle_de_orden(order_client, created_order, any_product):
    response = order_client.get_detail(created_order)

    assert response.status == 200
    assert response.json()["data"]["productName"] == any_product["productName"]


@allure.title("Eliminar orden")
def test_eliminar_orden(order_client, any_product):
    order_id = order_client.create(any_product["_id"]).json()["orders"][0]

    response = order_client.delete_order(order_id)

    assert response.status == 200, response.text()
    assert response.json()["message"] == "Orders Deleted Successfully"
