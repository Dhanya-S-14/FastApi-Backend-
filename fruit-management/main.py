
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Temporary storage
fruits = []

# Define Fruit model
class Fruit(BaseModel):
    name: str
    price: float
    quantity: int


# Home route
@app.get("/")
def home():
    return {"message": "Welcome to Fruit Management API"}


# Get fruit by ID
@app.get("/fruits/{fruit_id}")
def get_fruit(fruit_id: int):
    return {"fruit_id": fruit_id}


# Get all fruits
@app.get("/fruits")
def get_all_fruits():
    return {
        "total": len(fruits),
        "fruits": fruits
    }


# Add a new fruit
@app.post("/fruits")
def add_fruit(fruit: Fruit):

    new_fruit = {
        "id": len(fruits) + 1,
        "name": fruit.name,
        "price": fruit.price,
        "quantity": fruit.quantity
    }

    fruits.append(new_fruit)

    return {
        "message": "Fruit added successfully",
        "data": new_fruit
    }
