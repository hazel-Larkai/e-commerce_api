from fastapi import FastAPI, HTTPException
from products import products
from pydantic import BaseModel


class EventsModel(BaseModel):
    username: str
    password: str


class ProductUpdate(BaseModel):
    name: str
    description: str
    price: float


app = FastAPI()


@app.get("/")
def get_home():
    return {"message": "Welcome to our E-commerce API"}


users = []


@app.post("/register")
def register(username: str, password: str):
    # check if user exists
    for user in users:
        if user["username"] == username:
            raise HTTPException(status_code=400, detail="User already exists")

    new_user = {"username": username, "password": password}
    users.append(new_user)
    return f"User '{username}' registered successfully"


@app.post("/login")
def login(username: str, password: str):
    for user in users:
        if user["username"] == username and user["password"] == password:
            return f"Welcome back, {username}!"
    raise HTTPException(status_code=401, detail="Invalid username or password")


# lists of sample products
@app.get("/products")
def get_products():
    return {"products": products}


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int):
    # return {"product_id": product_id}
    for product in products:
        if product["id"] == product_id:
            return {"products": product}


@app.patch("/products/{product_id}")
def update_product(product_id: int, update_data: ProductUpdate):
    for product in products:
        if product["id"] == product_id:
            product.update(update_data.model_dump())
            return {"message": "Product updated", "product": product}
    raise HTTPException(status_code=404, detail="Product not found")



# # Delete a product by id
# @app.delete("/products/{product_id}")
# def delete_product(product_id: int):
#     for index, product in enumerate(products):
#         if product["id"] == product_id:
#             del products[index]
#             return {"message": f"Product {product_id} deleted successfully"}
#     raise HTTPException(status_code=404, detail="Product not found")



@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)   
            return {"message": f"Product {product_id} deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")
