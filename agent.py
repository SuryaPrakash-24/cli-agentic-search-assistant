import anthropic

from tools import calculator, web_search

TOOLS = [
    {
        "name": "calculator",
        "description": "Perform arithmetic operations.",
        "input_schema": {
            "type": "object",
            "properties": {
                "operation": {"type": "string"},
                "a": {"type": "number"},
                "b": {"type": "number"},
            },
            "required": ["operation", "a", "b"],
        },
    },
    {
        "name": "web_search",
        "description": "Search the web and return recent snippets.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
            },
            "required": ["query"],
        },
    },
]


TOOL_MAP = {
    "calculator": calculator,
    "web_search": web_search,
}


class ClaudeAgent:
    def __init__(self, model: str = "claude-haiku-4-5"):
        self.client = anthropic.Anthropic()
        self.model = model

    def run(self, user_input: str) -> str:
        messages = [{"role": "user", "content": user_input}]

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            tools=TOOLS,
            tool_choice={"type": "auto", "disable_parallel_tool_use": True},
            messages=messages,
        )

        iteration = 0

        while response.stop_reason == "tool_use":
            iteration += 1

            if iteration > 5:
                return "Stopped after reaching the maximum tool iterations."

            tool_use = next(
                block for block in response.content if block.type == "tool_use"
            )

            tool_name = tool_use.name
            inputs = tool_use.input

            try:
                result = TOOL_MAP[tool_name](**inputs)
            except Exception as e:
                result = f"Error: {e}"

            messages.extend(
                [
                    {"role": "assistant", "content": response.content},
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "tool_result",
                                "tool_use_id": tool_use.id,
                                "content": str(result),
                            }
                        ],
                    },
                ]
            )

            response = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                tools=TOOLS,
                tool_choice={"type": "auto", "disable_parallel_tool_use": True},
                messages=messages,
            )

        final_text = next(block for block in response.content if block.type == "text")
        return final_text.text
