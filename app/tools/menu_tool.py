from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

# Input schema
class MenuInput(BaseModel):
    category: str = Field(..., description="Type of food. Example: breakfast, lunch, dinner")

# Menu function
def get_menu(category: str) -> str:
    if category.lower() == "breakfast":
        return "Breakfast Menu: Pancakes, Omelette, Coffee"
    elif category.lower() == "lunch":
        return "Lunch Menu: Burger, Salad, Soda"
    elif category.lower() == "dinner":
        return "Dinner Menu: Steak, Pasta, Wine"
    else:
        return "Sorry, we don't have a menu for that category."

# StructuredTool
menu_tool = StructuredTool.from_function(
    func=get_menu,
    name="get_menu",
    description="Returns the menu for the given category {breakfast, lunch, dinner}.",
    return_direct=True,
    args_schema=MenuInput
)