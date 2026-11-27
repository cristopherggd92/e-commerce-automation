from __future__ import annotations

from playwright.sync_api import APIResponse

from api.base_client import BaseClient
from api.endpoints import Endpoints


class ProductClient(BaseClient):
    def get_all(self, product_name: str = "", **filters) -> APIResponse:
        payload = {
            "productName": product_name,
            "minPrice": filters.get("min_price"),
            "maxPrice": filters.get("max_price"),
            "productCategory": filters.get("categories", []),
            "productSubCategory": filters.get("sub_categories", []),
            "productFor": filters.get("product_for", []),
        }
        return self.post(Endpoints.ALL_PRODUCTS, json=payload)

    def get_detail(self, product_id: str) -> APIResponse:
        return self.get(Endpoints.PRODUCT_DETAIL.format(product_id=product_id))
