from fastapi import FastAPI
from models import Product
from database import session, engine
import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome Olad"


products = [
    Product(id=1, name="phone", description="itel", price=20.00, quantity=3),
    Product(id=2, name="oil", description="goya", price=50.00, quantity=10)
]
@app.get("/products")
def get_all_products():
    db = session()
    db.query()
    return products

@app.get("/product/{id}")
def get_single_product(id: int):
    for product in products:
        if product.id == id:
            return product
        
    return "product not found"


@app.put("/product")
def update_single_product(id:int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product updated successfully"
        
    return "No product found"

@app.delete("/product")
def delete_single_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[id]
            return "Product deleted successfully"
        
    return "No product found"
