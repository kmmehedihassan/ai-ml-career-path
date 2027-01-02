# An MCP server for a shop

Two tools, `find_orders` and `cancel_order`, that any app can use if it speaks MCP. Read [lesson 18](../../lessons/18-mcp.md) first. You need Python 3.10 or newer.

## Test it

```bash
cd examples/mcp_server
pip install -r requirements.txt pytest
pytest
```

The tests talk to the server as an app would. Look at `test_nobody_sees_or_cancels_the_order_of_somebody_else`, because that is the most important one.

## Connect it to an app

Apps that support MCP usually have a settings file for servers on your own computer. Many use this form. Write the full paths:

```json
{
  "mcpServers": {
    "shop": {
      "command": "python",
      "args": ["/full/path/to/examples/mcp_server/shop_server.py"],
      "env": { "SHOP_PHONE": "01700000001" }
    }
  }
}
```

Start the app again, and ask: "Where is my teapot?" Then: "Cancel order 813." That one belongs to somebody else.

## Look at these details

- **Who is signed in** comes from the settings. The model can't choose another phone number, because no tool asks for one.
- **Errors are advice:** "Offer a return instead" tells the model what to do next. Only a `ToolError` reaches the model. Any other error stays in the log, because it could contain something secret.
- **`logging`, and never `print()`.** The app and the server talk through the program's output.
- **The number of rows is limited,** whatever the model asks for.

## Make it yours

Replace `ORDERS` with something real: your expenses from [week 8](../first_api/README.md), your notes, or a public API. Add one tool, and a test that tries to misuse it.
