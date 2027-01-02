"""A small MCP server for a shop. Any app that speaks MCP can use it.

    python shop_server.py        waits for an app to talk to it (see README.md)
"""

import logging
import os

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

# Never print() in this file. An app talks to this program through its output.
log = logging.getLogger(__name__)
mcp = MCPServer("shop")

ORDERS = [
    {"id": 811, "phone": "01700000001", "item": "Blue saree", "status": "delivered", "day": "2026-12-20"},
    {"id": 812, "phone": "01700000001", "item": "Clay teapot", "status": "shipped", "day": "2026-12-29"},
    {"id": 813, "phone": "01800000002", "item": "Jute bag", "status": "open", "day": "2026-12-30"},
]


def signed_in_phone():
    """Who is using this server? It comes from the settings, and never from the model."""
    return os.environ.get("SHOP_PHONE", "")


def my_orders():
    return [o for o in ORDERS if o["phone"] == signed_in_phone()]


@mcp.tool()
def find_orders(limit: int = 5) -> list[dict]:
    """List my orders, newest first. Use this before cancel_order, to find the order number."""
    newest = sorted(my_orders(), key=lambda o: o["day"], reverse=True)
    log.info("find_orders returned %s orders", len(newest))
    return [{k: o[k] for k in ("id", "item", "status", "day")} for o in newest[:max(1, min(limit, 20))]]


@mcp.tool()
def cancel_order(order_id: int) -> str:
    """Cancel one of my orders. Works only while its status is "open"."""
    order = next((o for o in my_orders() if o["id"] == order_id), None)
    if order is None:
        # A ToolError is read by the model, so it can try something better. Other errors stay in our log.
        # The same answer for "doesn't exist" and "belongs to somebody else", so nobody can guess numbers.
        raise ToolError(f"You have no order {order_id}. Call find_orders to see your orders.")
    if order["status"] != "open":
        raise ToolError(f"Order {order_id} is already {order['status']}, so it can't be cancelled. Offer a return instead.")
    order["status"] = "cancelled"
    return f"Order {order_id} ({order['item']}) is cancelled."


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)     # goes to stderr, which is safe
    mcp.run(transport="stdio")
