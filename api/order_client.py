from __future__ import annotations

from playwright.sync_api import APIResponse

from api.base_client import BaseClient
from api.endpoints import Endpoints


class OrderClient(BaseClient):
    def create(self, product_id: str, country: str = "Mexico") -> APIResponse:
        return self.post(
            Endpoints.CREATE_ORDER,
            json={"orders": [{"country": country, "productOrderedId": product_id}]},
        )

    def get_for_customer(self, user_id: str) -> APIResponse:
        return self.get(Endpoints.CUSTOMER_ORDERS.format(user_id=user_id))

    def get_detail(self, order_id: str) -> APIResponse:
        return self.get(Endpoints.ORDER_DETAIL, params={"id": order_id})

    def delete_order(self, order_id: str) -> APIResponse:
        return self.delete(Endpoints.DELETE_ORDER.format(order_id=order_id))
