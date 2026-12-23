from fastapi import FastAPI, Request
from data import products
from dtos import ProductDTO
app=FastAPI()

@app.get("/")
def home():
    return "Welcome to Home page"
@app.get("/contact")
def contact():
    return "Welcome to Contact page"

@app.get("/product/{product_id}")
def get_products(product_id:int):
    product=None
    for p in products:
        if p.get("id")==product_id:
            return p
    return {
        "error":"no product found"
    }
@app.get("/products")
def get_data(name:str, age:int):
    return f"Hello {name}, Your age is {age} years"

@app.get("/greet")
def greet(req: Request):
    qParams= dict(req.query_params)

    return f"Name-{qParams.get('name')}, Age- {qParams.get('age')}"

@app.post("/create_product")
def create_product(data: ProductDTO):
    data=data.model_dump()
    print(data)
    return "product created successfully"

@app.put("/update_product/{product_id}")
def update_product(data: ProductDTO, product_id: int):
    for idx,p in enumerate(products):
        if p.get("id")== product_id:
            products[idx]=data.model_dump()
            return {
                "status": "product updated successfully",
                "data": products
            }
    return f"product with product id: {product_id} not found"
@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    for idx,p in enumerate(products):
        if p.get("id")==product_id:
            deleted_product=products.pop(idx)
            return {
                "status": "product deleted successfully",
                "data": products
            }

    return {
        "status": "product not found"
    }