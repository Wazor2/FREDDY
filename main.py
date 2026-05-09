import logging
import time

from freddy_v2.models.router import ModelRouter
from freddy_v2.models.ollama_interface import OllamaInterface

from freddy_v2.tools.tool_registry import ToolRegistry
from freddy_v2.tools.tool_dispatcher import ToolDispatcher


# =========================================
# APP CONTROL
# =========================================

from freddy_v2.pc_control.app_control import (
    open_application,
    close_application,
    restart_application
)

# =========================================
# SYSTEM CONTROL
# =========================================

from freddy_v2.pc_control.system_control import (
    shutdown_pc,
    restart_pc,
    sleep_pc,
    lock_pc,
    logout_pc,
    shutdown_freddy,
    restart_freddy
)

# =========================================
# BROWSER CONTROL
# =========================================

from freddy_v2.pc_control.browser_control import (
    open_url,
    search_google
)

# =========================================
# FILE CONTROL
# =========================================

from freddy_v2.pc_control.file_control import (
    open_folder,
    take_screenshot
)

# =========================================
# PROCESS CONTROL
# =========================================

from freddy_v2.pc_control.process_control import (
    list_processes,
    kill_process
)

# =========================================
# VOLUME CONTROL
# =========================================

from freddy_v2.pc_control.volume_control import (
    volume_up,
    volume_down,
    mute_volume
)

# =========================================
# BRIGHTNESS CONTROL
# =========================================

from freddy_v2.pc_control.brightness_control import (
    get_brightness,
    brightness_up,
    brightness_down
)

# =========================================
# WINDOW CONTROL
# =========================================

from freddy_v2.pc_control.window_control import (
    minimize_all_windows,
    close_current_window
)

# =========================================
# INTERNET TOOLS
# =========================================

from freddy_v2.internet_tools.web_scraper import (
    search_web,
    scrape_url
)

# =========================================
# CODE EXECUTION
# =========================================

from freddy_v2.code_assistant.code_executor import (
    execute_python_code
)


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


# =========================================
# INITIALIZE FREDDY
# =========================================

def initialize_freddy():

    ollama_interface = OllamaInterface()

    model_router = ModelRouter(
        ollama_interface
    )

    tool_registry = ToolRegistry()

    tools = {

        # APP
        "open_application": open_application,
        "close_application": close_application,
        "restart_application": restart_application,

        # SYSTEM
        "shutdown_pc": shutdown_pc,
        "restart_pc": restart_pc,
        "sleep_pc": sleep_pc,
        "lock_pc": lock_pc,
        "logout_pc": logout_pc,
        "shutdown_freddy": shutdown_freddy,
        "restart_freddy": restart_freddy,

        # BROWSER
        "open_url": open_url,
        "search_google": search_google,

        # FILE
        "open_folder": open_folder,
        "take_screenshot": take_screenshot,

        # PROCESS
        "list_processes": list_processes,
        "kill_process": kill_process,

        # VOLUME
        "volume_up": volume_up,
        "volume_down": volume_down,
        "mute_volume": mute_volume,

        # BRIGHTNESS
        "brightness_up": brightness_up,
        "brightness_down": brightness_down,
        "get_brightness": get_brightness,

        # WINDOW
        "minimize_all_windows": minimize_all_windows,
        "close_current_window": close_current_window,

        # INTERNET
        "search_web": search_web,
        "scrape_url": scrape_url,

        # CODE
        "execute_python_code": execute_python_code
    }

    for name, func in tools.items():

        tool_registry.register_tool(
            name,
            func
        )

    tool_dispatcher = ToolDispatcher(
        tool_registry
    )

    return (

        ollama_interface,
        model_router,
        tool_dispatcher,
        tool_registry
    )


# =========================================
# SMOOTH STREAMING
# =========================================

def smooth_stream(

    ollama_interface,
    model_name,
    prompt

):

    print(
        "\nFreddy: Thinking...\n"
    )

    print(
        "Freddy: ",
        end="",
        flush=True
    )

    sentence_buffer = ""

    last_print = time.time()

    for chunk in (

        ollama_interface
        .generate_stream(
            model_name,
            prompt
        )
    ):

        sentence_buffer += chunk

        current_time = time.time()

        should_flush = (

            "." in sentence_buffer
            or "!" in sentence_buffer
            or "?" in sentence_buffer
            or "\n" in sentence_buffer
            or len(sentence_buffer) >= 60
            or (
                current_time - last_print
            ) > 0.3
        )

        if should_flush:

            print(
                sentence_buffer,
                end="",
                flush=True
            )

            sentence_buffer = ""

            last_print = current_time

    # FINAL BUFFER

    if sentence_buffer:

        print(
            sentence_buffer,
            end="",
            flush=True
        )

    print("\n")


# =========================================
# EXECUTE TOOL
# =========================================

def execute_tool(
    tool_dispatcher,
    tool_schema
):

    tool_name = tool_schema.get(
        "tool_name",
        "task"
    )

    readable_name = (

        tool_name
        .replace("_", " ")
        .title()
    )

    # =====================================
    # DYNAMIC STATUS
    # =====================================

    print(
        f"\nFreddy: Performing {readable_name}...\n"
    )

    result = (

        tool_dispatcher
        .dispatch_tool(
            tool_schema
        )
    )

    print(
        f"Freddy: Completed {readable_name}.\n"
    )

    print(
        f"Freddy: {result}\n"
    )


# =========================================
# MAIN
# =========================================

def main():

    logger.info(
        "Freddy v2 is starting..."
    )

    (

        ollama_interface,
        model_router,
        tool_dispatcher,
        tool_registry

    ) = initialize_freddy()

    print(
        "\nFreddy v2 ready.\n"
        "Type 'exit' to quit.\n"
    )

    while True:

        try:

            user_input = input(
                "You: "
            ).strip()

            # =================================
            # EXIT
            # =================================

            if user_input.lower() == "exit":

                print(
                    "\nFreddy: Goodbye!\n"
                )

                break

            # =================================
            # ROUTER
            # =================================

            (

                model_name,
                refined_prompt,
                action_type,
                tool_schema

            ) = model_router.route_model(
                user_input,
                tool_registry
            )

            # =================================
            # CHAINED COMMANDS
            # =================================

            if action_type == "chain":

                for cmd in refined_prompt:

                    (

                        model_name_2,
                        refined_prompt_2,
                        action_type_2,
                        tool_schema_2

                    ) = model_router.route_model(
                        cmd,
                        tool_registry
                    )

                    # =========================
                    # TOOL
                    # =========================

                    if action_type_2 == "ai_tool":

                        execute_tool(

                            tool_dispatcher,
                            tool_schema_2
                        )

                    # =========================
                    # CHAT
                    # =========================

                    else:

                        smooth_stream(

                            ollama_interface,
                            model_name_2,
                            refined_prompt_2
                        )

                continue

            # =================================
            # SINGLE TOOL
            # =================================

            if action_type == "ai_tool":

                execute_tool(

                    tool_dispatcher,
                    tool_schema
                )

            # =================================
            # CHAT RESPONSE
            # =================================

            else:

                smooth_stream(

                    ollama_interface,
                    model_name,
                    refined_prompt
                )

        except Exception as e:

            logger.error(e)

            print(
                f"\nFreddy Error: {e}\n"
            )


# =========================================
# START
# =========================================

if __name__ == "__main__":
    main()