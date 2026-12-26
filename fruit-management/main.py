
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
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

#get fruit name  through name
@app.get("/fruits/{name}")
def get_fruit(name: str):

    for fruit in fruits:
        if fruit.name.lower() == name.lower():
            return fruit

    raise HTTPException(
        status_code=404,
        detail="Fruit not found"
    )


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
    
# Delete a fruit by name
@app.delete("/fruits/{fruit_name}")
def delete_fruit(fruit_name: str):

    for fruit in fruits:
        if fruit["name"].lower() == fruit_name.lower():

            fruits.remove(fruit)

            return {
                "message": "Fruit deleted successfully",
                "deleted_fruit": fruit
            }

    return {
        "message": "Fruit not found"
    }
@app.get("/fruits")
def get_fruits(min_price: int):
    result = []

    for fruit in fruits:
        if fruit["price"] >= min_price:
            result.append(fruit)

    return result

@app.get("/fruits/search")
def search_fruit(name: str):

    result = []

    for fruit in fruits:
        if name.lower() in fruit["name"].lower():
            result.append(fruit)

    return result

@app.get("/fruits/price-range")
def search_by_price_range(min_price: float, max_price: float):

    result = []

    for fruit in fruits:
        if min_price <= fruit["price"] <= max_price:
            result.append(fruit)

    return result
@app.get("/fruits/quantity")
def search(min_quantity: int):
    result = []

    for i in fruits:
        if i["quantity"] >= min_quantity:
            result.append(i)

    if len(result) == 0:
        return {"message": "No fruits found"}

    return result
@app.get("/fruits/low-stock")
def low_stock(limit: int):
    result = []

    for one in fruits:
        if one["quantity"] <= limit:
            result.append({
                "name": one["name"],
                "quantity": one["quantity"]
            })

    if len(result) == 0:
        return {"message": "No low stock fruits"}

    return {
        "message": "Low stock fruits found",
        "fruits": result
    }
@app.get("/fruits/search/{fruit_name}")
def search_fruit(fruit_name: str):

    for fruit in fruits:
        if fruit["name"].lower() == fruit_name.lower():
            return fruit

    return {"message": "Fruit not found"}

@app.get("/fruits/search/{name}")
def search_fruit(name: str):
    for one in fruits:
        if one.name.lower() == name.lower():
            return one

    return {"message": "Fruit not found"}

@app.get("/fruits/low-stock")
def low_stock():
    result = []

    for fruit in fruits:
        if fruit.quantity < 5:
            result.append(fruit)

    return {
        "message": "Low stock fruits",
        "count": len(result),
        "fruits": result
    }



@app.get("/fruits/search/{fruit_name}")
def return_fruit(fruit_name: str):
    result = []

    for i in fruits:
        if i.name.lower() == fruit_name.lower():
            result.append(i)

    if len(result) == 0:
        raise HTTPException(
            status_code=404,
            detail="Not found. Check fruit name again"
        )

    return result


@app.get("/fruits/search/quantity")
def get_fruit(min_quantity: int, max_quantity: int):

    result = []

    for i in fruits:
        if i.quantity >= min_quantity and i.quantity <= max_quantity:
            result.append(i.name)

    if len(result) == 0:
        raise HTTPException(status_code=404, detail="Not found")

    return result
@app.get("/fruits/inventory")
def total():
    fruit_inventory = {}
    totals = 0

    for i in fruits:
        value = i.price * i.quantity

        fruit_inventory[i.name] = value

        totals += value

    return {
        "fruit_inventory": fruit_inventory,
        "total_inventory_value": totals
    }
@app.get("/fruits/sort-by-price")
def sort_fruits():
    if len(fruits) == 0:
        raise HTTPException(
            status_code=404,
            detail="No fruits available"
        )
@app.get("/fruits/total-quantity")
def total_quantity():
    total = 0

    for i in fruits:
        total += i.quantity

    return {"total_quantity": total}
    result = sorted(fruits, key=lambda x: x.price, reverse=True)

    return {
        "sorted_fruits": result
    }
@app.get("/fruits/most-expensive")
def max_fruit():
    max = float('-inf')

    for i in fruits:
        if max < i["price"]:
            max = i["price"]

    if len(fruits) == 0:
        raise HTTPException(status_code=404, detail="Not found")

    result = []

    for k in fruits:
        if max == k["price"]:
            result.append(k)

    return result
