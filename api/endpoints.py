"""Rutas de la API relativas a BASE_URL (sin barra inicial)."""


class Endpoints:
    LOGIN = "auth/login"
    REGISTER = "auth/register"

    ALL_PRODUCTS = "product/get-all-products"
    PRODUCT_DETAIL = "product/get-product-detail/{product_id}"

    ADD_TO_CART = "user/add-to-cart"
    CART_PRODUCTS = "user/get-cart-products/{user_id}"
    CART_COUNT = "user/get-cart-count/{user_id}"
    REMOVE_FROM_CART = "user/remove-from-cart/{user_id}/{product_id}"

    CREATE_ORDER = "order/create-order"
    CUSTOMER_ORDERS = "order/get-orders-for-customer/{user_id}"
    ORDER_DETAIL = "order/get-orders-details"
    DELETE_ORDER = "order/delete-order/{order_id}"
