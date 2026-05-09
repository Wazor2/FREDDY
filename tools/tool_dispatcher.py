import json
import logging

logger = logging.getLogger(__name__)


class ToolDispatcher:

    def __init__(self, tool_registry):

        self.tool_registry = tool_registry

    # =========================================
    # DISPATCH TOOL
    # =========================================
    def dispatch_tool(self, tool_call):

        try:

            # =====================================
            # HANDLE JSON STRING
            # =====================================
            if isinstance(tool_call, str):

                tool_call = json.loads(
                    tool_call
                )

            # =====================================
            # HANDLE DICT
            # =====================================
            elif not isinstance(tool_call, dict):

                return {
                    "status": "error",
                    "result": (
                        "Invalid tool format."
                    )
                }

            tool_name = tool_call.get(
                "tool_name"
            )

            tool_args = tool_call.get(
                "args",
                {}
            )

            tool_func = (
                self.tool_registry
                .get_tool(tool_name)
            )

            if not tool_func:

                logger.warning(
                    f"Tool not found: "
                    f"{tool_name}"
                )

                return {
                    "status": "error",
                    "result": (
                        f"Tool '{tool_name}' "
                        f"not found."
                    )
                }

            logger.info(
                f"Dispatching tool: "
                f"{tool_name} "
                f"with args: "
                f"{tool_args}"
            )

            result = tool_func(
                **tool_args
            )

            return {
                "status": "success",
                "result": result
            }

        except Exception as e:

            logger.error(
                f"Error executing tool: {e}"
            )

            return {
                "status": "error",
                "result": (
                    f"Error executing tool: "
                    f"{e}"
                )
            }