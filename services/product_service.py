from typing import Optional

from ..repositories.product_repository import ProductRepository
from ..models import ProductCreate, ProductUpdate, ProductResponse, ProductListResponse

class ProductService:

    def __init__(self, product_repo: ProductRepository):
        self.repo = product_repo

    def create_product(self, data: ProductCreate) -> ProductResponse:
        return self.repo.create(data)

    def get_product(self, product_id: int) -> Optional[ProductResponse]:
        return self.repo.get_by_id(product_id)

    def get_all_products(self, offset: int = 0, limit: int = 10) -> ProductListResponse:
        return self.repo.list_products(offset, limit)

    def update_product(self, product_id: int, product_data: ProductUpdate) -> Optional[ProductResponse]:
        return self.repo.update(product_id, product_data)

    def replace_product(self, product_id: int, product_data: ProductCreate) -> Optional[ProductResponse]:
        return self.repo.replace_product(product_id, product_data)

    def delete_product(self, product_id: int) -> bool:
        return self.repo.delete(product_id)