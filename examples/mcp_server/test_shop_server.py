"""Talk to the server as an app would, without starting a second program."""

import asyncio
import copy

import pytest
import shop_server
from mcp import Client

MINA, RAFI = "01700000001", "01800000002"


@pytest.fixture(autouse=True)
def fresh_orders(monkeypatch):
    monkeypatch.setattr(shop_server, "ORDERS", copy.deepcopy(shop_server.ORDERS))


def call(name, as_phone, monkeypatch, **arguments):
    monkeypatch.setenv("SHOP_PHONE", as_phone)

    async def run():
        async with Client(shop_server.mcp) as app:
            return await app.call_tool(name, arguments)

    return asyncio.run(run())


def test_the_app_sees_two_tools_with_descriptions():
    async def run():
        async with Client(shop_server.mcp) as app:
            return (await app.list_tools()).tools

    tools = {t.name: t for t in asyncio.run(run())}
    assert set(tools) == {"find_orders", "cancel_order"}
    assert all(t.description for t in tools.values())
    assert tools["cancel_order"].input_schema["required"] == ["order_id"]


def test_orders_come_newest_first(monkeypatch):
    result = call("find_orders", MINA, monkeypatch)
    assert [o["id"] for o in result.structured_content["result"]] == [812, 811]


def test_nobody_sees_or_cancels_the_order_of_somebody_else(monkeypatch):
    assert [o["id"] for o in call("find_orders", RAFI, monkeypatch).structured_content["result"]] == [813]
    result = call("cancel_order", MINA, monkeypatch, order_id=813)
    assert result.is_error
    assert "You have no order 813" in result.content[0].text


def test_without_a_signed_in_person_there_is_nothing(monkeypatch):
    assert call("find_orders", "", monkeypatch).structured_content["result"] == []


def test_an_open_order_can_be_cancelled(monkeypatch):
    assert "is cancelled" in call("cancel_order", RAFI, monkeypatch, order_id=813).content[0].text


def test_errors_say_what_to_do_next(monkeypatch):
    result = call("cancel_order", MINA, monkeypatch, order_id=812)
    assert result.is_error
    assert "Offer a return" in result.content[0].text
    assert call("cancel_order", MINA, monkeypatch, order_id="the blue one").is_error
