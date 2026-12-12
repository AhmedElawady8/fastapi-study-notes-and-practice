from enum import Enum
from fastapi import FastAPI


# STEP 1: Create the FastAPI application
app = FastAPI(title="Food Items API")


# STEP 2: Create a simple GET endpoint
@app.get("/hello")
async def hello():
    return "Welcome to FastAPI"


# STEP 3: Create an endpoint with a dynamic path parameter
@app.get("/hello/{name}")
async def hello_name(name: str):
    return f"Welcome to FastAPI {name}"


# STEP 4: Store food items for each country in a dictionary
food_items = {
    "Egyptian": ["koshari", "hawawshi"],
    "Italian": ["pizza", "pasta"],
    "American": ["apple pie", "hot dog"],
}


# STEP 5: Define the allowed countries using Enum
class AvailableCountries(str, Enum):
    EGYPTIAN = "Egyptian"
    AMERICAN = "American"
    ITALIAN = "Italian"


# STEP 6: Create an endpoint that validates the country automatically
@app.get("/get_items/{country}")
async def get_items(country: AvailableCountries):
    return {
        "country": country.value,
        "items": food_items[country.value],
    }


# STEP 7: Store coupon codes and their discount amounts
coupon_codes = {
    1: "10%",
    2: "40%",
    3: "50%",
}


# STEP 8: Create an endpoint to retrieve a discount using a coupon code
@app.get("/get_coupon/{code}")
async def get_coupon(code: int):
    return {"discount_amount": coupon_codes.get(code)}
