import allure
import pytest

pytestmark = [pytest.mark.cart, allure.epic("API E-commerce"), allure.feature("Carrito")]


@pytest.mark.smoke
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Agregar y eliminar producto del carrito")
def test_agregar_y_eliminar_producto_del_carrito(cart_client, auth_session, any_product):
    user_id, product_id = auth_session.user_id, any_product["_id"]

    added = cart_client.add(user_id, any_product)
    try:
        assert added.status == 200, added.text()
        assert added.json()["message"] == "Product Added To Cart"

        cart = cart_client.get_products(user_id)
        assert cart.status == 200
        assert product_id in [p["_id"] for p in cart.json()["products"]]
    finally:
        removed = cart_client.remove(user_id, product_id)
        assert removed.status == 200, removed.text()
