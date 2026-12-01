from typing import Optional

from fastapi import APIRouter
from starlette import status

from ..models import ProductResponse, ProductUpdate, ProductCreate, ProductListResponse
from ..services.product_service import ProductService
from ..repositories.product_repository import ProductRepository

router = APIRouter(prefix="/products", tags=["Product"])

product_service = ProductService(product_repo=ProductRepository())

@router.post("/",response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate) -> ProductResponse:
    return product_service.create_product(data=product)

@router.get("/{product_id}",response_model=ProductResponse)
def get_product(product_id: int) -> Optional[ProductResponse]:
    return product_service.get_product(product_id)

@router.get("/",response_model=ProductListResponse)
def get_all_products(offset: int = 0, limit: int = 10) -> ProductListResponse:
    return product_service.get_all_products(offset, limit)

@router.patch("/{product_id}",response_model=ProductResponse)
def update_product(product_id: int, product_data: ProductUpdate) -> Optional[ProductResponse]:
    return product_service.update_product(product_id, product_data)

@router.put("/{product_id}",response_model=ProductResponse)
def replace_product(product_id: int, product_data: ProductCreate) -> Optional[ProductResponse]:
    return product_service.replace_product(product_id, product_data)

@router.delete("/{product_id}",response_model=bool)
def delete_product(product_id: int) -> bool:
    return product_service.delete_product(product_id)