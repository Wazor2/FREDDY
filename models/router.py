import logging

from freddy_v2.utils.intent_parser import IntentParser


logger = logging.getLogger(__name__)


class ModelRouter:

    def __init__(self, ollama_interface):

        self.ollama = ollama_interface

        self.parser = IntentParser()

        self.last_action = None

    # =====================================
    # MAIN ROUTER
    # =====================================

    def route_model(
        self,
        user_input,
        tool_registry
    ):

        user_input = (
            user_input
            .strip()
            .lower()
        )

        # =================================
        # QUESTION / CHAT DETECTION
        # =================================

        question_words = [

            "what",
            "how",
            "why",
            "when",
            "where",
            "tell",
            "explain",
            "meaning",
            "define",
            "describe"
        ]

        if any(

            user_input.startswith(q)

            for q in question_words
        ):

            logger.info(
                "💬 Question detected"
            )

            return (
                "llama3",
                user_input,
                "chat",
                None
            )

        # =================================
        # CHAINED COMMANDS
        # =================================

        separators = [
            " and ",
            " then ",
            ","
        ]

        for sep in separators:

            if sep in user_input:

                logger.info(
                    "⛓️ Chained commands detected"
                )

                commands = []

                base_action = None

                words = user_input.split()

                if words:

                    base_action = words[0]

                common_actions = [

                    "open",
                    "close",
                    "restart",
                    "search",
                    "play"
                ]

                for cmd in user_input.split(sep):

                    cmd = cmd.strip()

                    if not cmd:
                        continue

                    first_word = (
                        cmd.split()[0]
                    )

                    if (

                        first_word
                        not in common_actions

                    ):

                        if base_action:

                            cmd = (
                                f"{base_action} {cmd}"
                            )

                    commands.append(cmd)

                return (
                    "chain",
                    commands,
                    "chain",
                    None
                )

        # =================================
        # MEMORY
        # =================================

        if (

            user_input == "again"

            and self.last_action

        ):

            logger.info(
                "🧠 Using memory action"
            )

            return self.last_action

        # =================================
        # PARSE INTENT
        # =================================

        parsed = self.parser.parse(
            user_input
        )

        if not parsed:

            logger.info(
                "💬 Falling back to chat"
            )

            return (
                "llama3",
                user_input,
                "chat",
                None
            )

        action = parsed.get(
            "action"
        )

        # =================================
        # OPEN APPLICATION
        # =================================

        if action == "open_application":

            logger.info(
                "🧠 Parsed app open"
            )

            tool_schema = {

                "tool_name":
                "open_application",

                "args": {

                    "app_name": parsed.get(
                        "target",
                        "chrome"
                    ),

                    "count": parsed.get(
                        "count",
                        1
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # CLOSE APPLICATION
        # =================================

        if action == "close_application":

            logger.info(
                "🧠 Parsed app close"
            )

            tool_schema = {

                "tool_name":
                "close_application",

                "args": {

                    "app_name": parsed.get(
                        "target"
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # RESTART APPLICATION
        # =================================

        if action == "restart_application":

            logger.info(
                "🧠 Parsed app restart"
            )

            tool_schema = {

                "tool_name":
                "restart_application",

                "args": {

                    "app_name": parsed.get(
                        "target"
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # OPEN URL
        # =================================

        if action == "open_url":

            logger.info(
                "🌐 URL open detected"
            )

            tool_schema = {

                "tool_name":
                "open_url",

                "args": {

                    "url": parsed.get(
                        "target"
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # SEARCH GOOGLE
        # =================================

        if action == "search_google":

            logger.info(
                "🔎 Google search detected"
            )

            tool_schema = {

                "tool_name":
                "search_google",

                "args": {

                    "query": parsed.get(
                        "target"
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # OPEN FOLDER
        # =================================

        if action == "open_folder":

            logger.info(
                "📂 Folder open detected"
            )

            tool_schema = {

                "tool_name":
                "open_folder",

                "args": {

                    "folder_name": parsed.get(
                        "target"
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # SCREENSHOT
        # =================================

        if action == "take_screenshot":

            logger.info(
                "📸 Screenshot detected"
            )

            tool_schema = {

                "tool_name":
                "take_screenshot",

                "args": {}
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # PROCESS CONTROL
        # =================================

        if action == "list_processes":

            tool_schema = {

                "tool_name":
                "list_processes",

                "args": {}
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        if action == "kill_process":

            tool_schema = {

                "tool_name":
                "kill_process",

                "args": {

                    "process_name": parsed.get(
                        "target"
                    )
                }
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # VOLUME CONTROL
        # =================================

        if action in [

            "volume_up",
            "volume_down",
            "mute_volume"
        ]:

            tool_schema = {

                "tool_name":
                action,

                "args": {}
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # BRIGHTNESS CONTROL
        # =================================

        if action in [

            "brightness_up",
            "brightness_down",
            "get_brightness"
        ]:

            tool_schema = {

                "tool_name":
                action,

                "args": {}
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # WINDOW CONTROL
        # =================================

        if action in [

            "minimize_all_windows",
            "close_current_window"
        ]:

            tool_schema = {

                "tool_name":
                action,

                "args": {}
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # SYSTEM CONTROL
        # =================================

        system_actions = [

            "shutdown_pc",
            "restart_pc",
            "sleep_pc",
            "lock_pc",
            "logout_pc",
            "shutdown_freddy",
            "restart_freddy"
        ]

        if action in system_actions:

            tool_schema = {

                "tool_name":
                action,

                "args": {}
            }

            result = (
                "tool",
                user_input,
                "ai_tool",
                tool_schema
            )

            self.last_action = result

            return result

        # =================================
        # DEFAULT CHAT
        # =================================

        logger.info(
            "💬 Falling back to chat"
        )

        return (
            "llama3",
            user_input,
            "chat",
            None
        )