from typing import Optional

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field

app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class ProductSpecifications(BaseModel):
    size: str
    color: str
    material: str


class ProductSpecificationsUpdate(BaseModel):
    size: Optional[str] = None
    color: Optional[str] = None
    material: Optional[str] = None


class ProductCreate(BaseModel):
    name: str
    price: float = Field(gt=0)
    specifications: ProductSpecifications


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    specifications: Optional[ProductSpecificationsUpdate] = None


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float


class ProductDetailResponse(ProductResponse):
    specifications: ProductSpecifications


@app.post("/products", status_code=status.HTTP_201_CREATED, response_model=ProductDetailResponse)
def create_product(product: ProductCreate):
    global product_id_counter
    stored = {"id": product_id_counter, **product.model_dump()}
    product_list.append(stored)
    product_id_counter += 1
    return stored


@app.get("/products", response_model=list[ProductResponse])
def get_products(min_price: Optional[float] = Query(None, ge=0)):
    if min_price is None:
        return product_list
    return [product for product in product_list if product["price"] >= min_price]


@app.patch("/products/{product_id}", response_model=ProductDetailResponse)
def update_product(product_id: int, product_update: ProductUpdate):
    for product in product_list:
        if product["id"] != product_id:
            continue

        updates = product_update.model_dump(exclude_unset=True)
        spec_updates = updates.pop("specifications", None)
        product.update(updates)
        if spec_updates:
            product["specifications"].update(
                {key: value for key, value in spec_updates.items() if value is not None}
            )
        return product

    raise HTTPException(status_code=404, detail="Product not found")
# END
