import requests
from typing import Optional
from langchain_core.tools import tool

from app.config import settings


@tool
def menu_search(query: str, limit: int = 5) -> str:
    """
    Search for menu items using a natural language query.
    Use this tool first when you need to semantically find menu items
    matching a user's description (e.g. 'spicy chicken', 'light salad').

    Args:
        query: A natural language description of what the user wants.
        limit: Maximum number of results to return (default 5).

    Returns:
        A JSON list of matching menu items with their IDs, names, and prices.
    """
    try:
        resp = requests.get(
            f"{settings.menu_service_url}/menu.search",
            params={"query": query, "limit": limit},
            timeout=5,
        )
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        return f"Error calling menu.search: {str(e)}"


@tool
def menu_details(item_id: str) -> str:
    """
    Fetch the complete details of a specific menu item by its ID.
    Use this tool when you need full information about a specific item
    the user has expressed interest in (ingredients, description, price).

    Args:
        item_id: The unique ID of the menu item (e.g., '1', '2').

    Returns:
        A JSON object with full details including name, description, price,
        ingredients, category, and availability status.
    """
    try:
        resp = requests.get(
            f"{settings.menu_service_url}/menu.details",
            params={"id": item_id},
            timeout=5,
        )
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        return f"Error calling menu.details: {str(e)}"


@tool
def menu_filter(
    max_price: Optional[float] = None,
    dietary: Optional[str] = None,
    category: Optional[str] = None,
) -> str:
    """
    Filter menu items using structured criteria like price limits,
    dietary restrictions, or food category.
    Use this tool when the user specifies hard constraints
    (e.g. 'under $15', 'dairy-free', 'vegan', 'desserts only').

    Args:
        max_price: Maximum price in USD (e.g., 15.0 for 'under $15').
        dietary: A dietary requirement string (e.g., 'vegan', 'dairy-free',
                 'gluten-free', 'high-protein').
        category: A food category slug (e.g., 'main-course', 'desserts',
                  'appetizers').

    Returns:
        A JSON list of menu items matching all specified filters.
    """
    params = {}
    if max_price is not None:
        params["max_price"] = max_price
    if dietary:
        params["dietary"] = dietary
    if category:
        params["category"] = category

    try:
        resp = requests.get(
            f"{settings.menu_service_url}/menu.filter",
            params=params,
            timeout=5,
        )
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        return f"Error calling menu.filter: {str(e)}"


@tool
def web_search(query: str) -> str:
    """
    Search the web for real-time information about food products,
    nutritional facts, food origins, or health benefits.
    Use this tool when you need more context about a specific dish or ingredient
    that is not available in the local menu database.

    Args:
        query: The search query (e.g., 'nutritional facts of chicken tikka', 'origin of pasta').

    Returns:
        A summary of search results found on the web.
    """
    try:
        resp = requests.get(
            f"{settings.search_service_url}/search",
            params={"q": query},
            timeout=10,
        )
        resp.raise_for_status()
        return resp.text
    except Exception as e:
        return f"Error calling web.search: {str(e)}"


ALL_TOOLS = [menu_search, menu_details, menu_filter, web_search]
