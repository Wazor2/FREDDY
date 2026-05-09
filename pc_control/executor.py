import logging

from freddy_v2.tools.tool_registry import ToolRegistry

# =========================================
# APP CONTROL
# =========================================

from .app_control import (
    open_application,
    close_application,
    restart_application
)

# =========================================
# SYSTEM CONTROL
# =========================================

from .system_control import (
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

from .browser_control import (
    open_url,
    search_google
)

# =========================================
# FILE CONTROL
# =========================================

from .file_control import (
    open_folder,
    create_folder,
    take_screenshot
)

# =========================================
# PROCESS CONTROL
# =========================================

from .process_control import (
    list_processes,
    kill_process
)

# =========================================
# VOLUME CONTROL
# =========================================

from .volume_control import (
    volume_up,
    volume_down,
    mute_volume
)

# =========================================
# BRIGHTNESS CONTROL
# =========================================

from .brightness_control import (
    get_brightness,
    brightness_up,
    brightness_down
)

# =========================================
# WINDOW CONTROL
# =========================================

from .window_control import (
    minimize_all_windows,
    close_current_window,
    switch_window,
    show_desktop
)

logger = logging.getLogger(__name__)


class Executor:

    def __init__(self):

        self.tool_registry = ToolRegistry()

        self.register_all_tools()

    # =====================================
    # REGISTER ALL TOOLS
    # =====================================

    def register_all_tools(self):

        print("EXECUTOR FILE LOADED SUCCESSFULLY")

        # =================================
        # APP CONTROL
        # =================================

        self.tool_registry.register_tool(
            "open_application",
            open_application
        )

        self.tool_registry.register_tool(
            "close_application",
            close_application
        )

        self.tool_registry.register_tool(
            "restart_application",
            restart_application
        )

        # =================================
        # SYSTEM CONTROL
        # =================================

        self.tool_registry.register_tool(
            "shutdown_pc",
            shutdown_pc
        )

        self.tool_registry.register_tool(
            "restart_pc",
            restart_pc
        )

        self.tool_registry.register_tool(
            "sleep_pc",
            sleep_pc
        )

        self.tool_registry.register_tool(
            "lock_pc",
            lock_pc
        )

        self.tool_registry.register_tool(
            "logout_pc",
            logout_pc
        )

        self.tool_registry.register_tool(
            "shutdown_freddy",
            shutdown_freddy
        )

        self.tool_registry.register_tool(
            "restart_freddy",
            restart_freddy
        )

        # =================================
        # BROWSER CONTROL
        # =================================

        self.tool_registry.register_tool(
            "open_url",
            open_url
        )

        self.tool_registry.register_tool(
            "search_google",
            search_google
        )

        # =================================
        # FILE CONTROL
        # =================================

        self.tool_registry.register_tool(
            "open_folder",
            open_folder
        )

        self.tool_registry.register_tool(
            "create_folder",
            create_folder
        )

        self.tool_registry.register_tool(
            "take_screenshot",
            take_screenshot
        )

        # =================================
        # PROCESS CONTROL
        # =================================

        self.tool_registry.register_tool(
            "list_processes",
            list_processes
        )

        self.tool_registry.register_tool(
            "kill_process",
            kill_process
        )

        # =================================
        # VOLUME CONTROL
        # =================================

        self.tool_registry.register_tool(
            "volume_up",
            volume_up
        )

        self.tool_registry.register_tool(
            "volume_down",
            volume_down
        )

        self.tool_registry.register_tool(
            "mute_volume",
            mute_volume
        )

        # =================================
        # BRIGHTNESS CONTROL
        # =================================

        self.tool_registry.register_tool(
            "brightness_up",
            brightness_up
        )

        self.tool_registry.register_tool(
            "brightness_down",
            brightness_down
        )

        self.tool_registry.register_tool(
            "get_brightness",
            get_brightness
        )

        # =================================
        # WINDOW CONTROL
        # =================================

        self.tool_registry.register_tool(
            "minimize_all_windows",
            minimize_all_windows
        )

        self.tool_registry.register_tool(
            "close_current_window",
            close_current_window
        )

        self.tool_registry.register_tool(
            "switch_window",
            switch_window
        )

        self.tool_registry.register_tool(
            "show_desktop",
            show_desktop
        )

        logger.info(
            "All PC control tools registered."
        )