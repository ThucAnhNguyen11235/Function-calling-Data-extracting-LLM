import json

class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, name, fn):
        self._tools[name] = fn

    def run_tool_call(self, tool_call):
        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments or "{}")
        if name not in self._tools:
            raise ValueError(f"Unknown tool: {name}")
        return self._tools[name](**args)