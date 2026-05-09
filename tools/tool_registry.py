import logging

logger = logging.getLogger(__name__)

class ToolRegistry:
    def __init__(self):
        self.tools = {}
        self.tool_schemas = {}

    def register_tool(self, name, func, schema=None):
        if name in self.tools:
            logger.warning(f"Tool '{name}' already registered. Overwriting.")
        self.tools[name] = func
        self.tool_schemas[name] = schema if schema else {"name": name, "description": f"A tool for {name}"}
        logger.info(f"Tool '{name}' registered successfully.")

    def get_tool(self, name):
        return self.tools.get(name)

    def get_tool_schema(self, name=None):
        if name:
            return self.tool_schemas.get(name)
        return list(self.tool_schemas.values())
