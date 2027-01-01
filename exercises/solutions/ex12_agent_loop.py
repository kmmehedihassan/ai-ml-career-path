"""Exercise 12: a safe agent loop. The model is a plain function: no API key."""


def run_agent(model, tools, question, max_steps=5):
    """Run a tool-calling loop and return the final answer as a string.

    model(messages) returns one of:
        {"type": "final", "content": "..."}
        {"type": "tool", "name": "...", "args": {...}}
    tools maps a tool name to a Python function.

    messages starts as [{"role": "user", "content": question}]. For each tool
    request, append {"role": "assistant", "content": reply} and then
    {"role": "tool", "name": name, "content": result_as_str}.

    Real agents fail in boring ways, so handle these:
      - unknown tool: the tool message content is "error: unknown tool NAME"
      - the tool raises: the content is "error: " + str(exception)
      - no final answer after max_steps model calls: raise RuntimeError
    """
    messages = [{"role": "user", "content": question}]
    for _ in range(max_steps):
        reply = model(messages)
        if reply["type"] == "final":
            return reply["content"]
        name = reply["name"]
        if name not in tools:
            result = f"error: unknown tool {name}"
        else:
            try:
                result = str(tools[name](**reply["args"]))
            except Exception as exc:
                result = f"error: {exc}"
        messages.append({"role": "assistant", "content": reply})
        messages.append({"role": "tool", "name": name, "content": result})
    raise RuntimeError(f"no final answer after {max_steps} steps")
