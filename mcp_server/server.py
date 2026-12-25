import json
from pathlib import Path
import os

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Twiggy Genie")

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

API_URL = f"http://127.0.0.1:{os.getenv('PORT', '8000')}"

with open(DATASET_DIR / "restaurants.json", encoding="utf-8") as file:
    restaurants = json.load(file)

with open(DATASET_DIR / "dishes.json", encoding="utf-8") as file:
    dishes = json.load(file)


# 1. Search restaurants
@mcp.tool()
def search_restaurants(city: str = "", cuisine: str = ""):
    results = []

    for restaurant in restaurants:
        if city and city.lower() not in restaurant["city"].lower():
            continue
        if cuisine and cuisine.lower() not in restaurant["cuisine"].lower():
            continue
        results.append(restaurant)

    return results


# 2. Get restaurant menu
@mcp.tool()
def get_menu(restaurant_id: str):
    return [
        dish for dish in dishes
        if dish["restaurant_id"] == restaurant_id
    ]


# 3. Search dishes
@mcp.tool()
def search_dishes(name: str = "", veg_type: str = ""):
    results = []

    for dish in dishes:
        if name and name.lower() not in dish["name"].lower():
            continue
        if veg_type and veg_type.lower() != dish["veg_type"].lower():
            continue
        results.append(dish)

    return results


# 4. Add dish to cart
@mcp.tool()
def add_to_cart(dish_id: str, quantity: int = 1):
    response = httpx.post(
        f"{API_URL}/cart/add",
        params={"dish_id": dish_id, "quantity": quantity}
    )
    return response.json()


# 5. View cart
@mcp.tool()
def view_cart():
    response = httpx.get(f"{API_URL}/cart")
    return response.json()


# 6. Remove dish from cart
@mcp.tool()
def remove_from_cart(dish_id: str):
    response = httpx.delete(
        f"{API_URL}/cart/remove/{dish_id}"
    )
    return response.json()


# 7. Preview order
@mcp.tool()
def preview_order():
    response = httpx.get(f"{API_URL}/cart")
    return {
        "message": "Review your order before confirming.",
        "order_summary": response.json()
    }


# 8. Place order - requires explicit confirmation
@mcp.tool()
def place_order(confirm_order: bool = False):
    if confirm_order is not True:
        return {
            "message": "Order not placed. Explicit confirmation is required."
        }

    response = httpx.post(f"{API_URL}/order/place")
    return response.json()


# 9. Track order
@mcp.tool()
def track_order(order_id: str):
    response = httpx.get(
        f"{API_URL}/order/track/{order_id}"
    )
    return response.json()


# 10. Cancel order
@mcp.tool()
def cancel_order(order_id: str):
    response = httpx.put(
        f"{API_URL}/order/cancel/{order_id}"
    )
    return response.json()


if __name__ == "__main__":
    mcp.run()