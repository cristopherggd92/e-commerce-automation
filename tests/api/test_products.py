import allure
import pytest

pytestmark = [pytest.mark.products, allure.epic("API E-commerce"), allure.feature("Productos")]


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Listar productos")
def test_listar_productos(product_client):
    response = product_client.get_all()

    assert response.status == 200
    body = response.json()
    assert body["count"] == len(body["data"]) > 0
    for product in body["data"]:
        assert {"_id", "productName", "productPrice"} <= product.keys()

@allure.title("Detalle de producto")
def test_detalle_de_producto(product_client, any_product):
    response = product_client.get_detail(any_product["_id"])

    assert response.status == 200
    assert response.json()["data"]["productName"] == any_product["productName"]

@allure.title("Buscar producto por nombre")
def test_buscar_producto_por_nombre(product_client, any_product):
    response = product_client.get_all(product_name=any_product["productName"])

    assert response.status == 200
    names = [p["productName"] for p in response.json()["data"]]
    assert any_product["productName"] in names


@pytest.mark.negative
@allure.title("Detalle de producto inexistente")
def test_detalle_de_producto_inexistente(product_client):
    response = product_client.get_detail("000000000000000000000000")
    assert response.status in (400, 404)
