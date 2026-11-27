from __future__ import annotations

from playwright.sync_api import APIResponse

from api.base_client import BaseClient
from api.endpoints import Endpoints


class CartClient(BaseClient):
    def add(self, user_id: str, product: dict) -> APIResponse:
        # La API espera el objeto de producto completo tal como lo devuelve get-all-products.
        return self.post(Endpoints.ADD_TO_CART, json={"_id": user_id, "product": product})

    def get_products(self, user_id: str) -> APIResponse:
        return self.get(Endpoints.CART_PRODUCTS.format(user_id=user_id))

    def get_count(self, user_id: str) -> APIResponse:
        return self.get(Endpoints.CART_COUNT.format(user_id=user_id))

    def remove(self, user_id: str, product_id: str) -> APIResponse:
        return self.delete(Endpoints.REMOVE_FROM_CART.format(user_id=user_id, product_id=product_id))
