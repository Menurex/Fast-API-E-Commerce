from datetime import datetime
from typing import Dict, Optional

from ..models import ProductCreate, ProductResponse, ProductUpdate, ProductListResponse

class ProductRepository:

    def __init__(self):
        self.products: Dict[str, ProductResponse] = {}
        self.counter: int = 1

    def get_by_id(self, product_id: int) -> Optional[ProductResponse]:
        return self.products.get(str(product_id))

    def create(self, product_create: ProductCreate):

        product = ProductResponse(
            id=self.counter,
            name=product_create.name,
            description=product_create.description,
            price=product_create.price,
            category=product_create.category,
            sku=f"{product_create.name}-{product_create.category.value}-{self.counter}",
            in_stock=product_create.in_stock,
            tags=product_create.tags,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        self.products[str(self.counter)] = product
        self.counter += 1
        return product

    def update(self, product_id: int, data: ProductUpdate) -> Optional[ProductResponse]:

        if str(product_id) not in self.products:
            return None

        changed_val = data.model_dump(exclude_unset=True)
        changed_val["updated_at"] = datetime.now()

        updated_val : ProductResponse = self.products[str(product_id)].model_copy(update=changed_val)
        self.products[str(product_id)] = updated_val
        return updated_val

    def replace_product(self, product_id: int, product_data: ProductCreate) -> Optional[ProductResponse]:
        self.get_by_id(product_id)

        update_product = ProductResponse(
            id=product_id,
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            category=product_data.category,
            sku=f"{product_data.name}-{product_data.category}-{self.counter}",
            in_stock=product_data.in_stock,
            tags=product_data.tags,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        self.products[str(product_id)] = update_product
        return update_product

    def list_products(self, offset: int = 0, limit: int = 10) -> ProductListResponse:

        products_list = [product for product in self.products.values()]
        return ProductListResponse(products=products_list[offset: offset + limit + 1],
                                   total=len(products_list),
                                   offset=offset,
                                   limit=limit)

    def delete(self, product_id: int) -> bool:
        if str(product_id) not in self.products:
            return False

        del self.products[str(product_id)]
        return True
