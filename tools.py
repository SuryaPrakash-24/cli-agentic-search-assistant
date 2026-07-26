from ddgs import DDGS


def calculator(operation: str, a: float, b: float) -> float:
    if operation == "Add":
        return a + b
    elif operation == "Subtract":
        return a - b
    elif operation == "Multiply":
        return a * b
    elif operation == "Divide":
        if b == 0:
            raise ZeroDivisionError("Division by zero not allowed!")
        return a / b
    else:
        raise ValueError(f"Unsupported operation: {operation}")


def web_search(query: str) -> str:
    results = DDGS().text(
        query=query,
        region="wt-wt",
        safesearch="on",
        timelimit="7d",
        max_results=10,
    )

    snippets = [r.get("body", "") for r in results if r.get("body")]
    return "\\n".join(snippets)
