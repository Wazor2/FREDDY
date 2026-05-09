import re


class IntentParser:

    def __init__(self):

        # =================================
        # APP ALIASES
        # =================================

        self.app_aliases = {

            "browser": "chrome",
            "google": "chrome",
            "paint": "mspaint",
            "cmd": "command prompt"
        }

        # =================================
        # TYPO FIXES
        # =================================

        self.typo_map = {

            "opne": "open",
            "clsoe": "close",
            "restrat": "restart",
            "volum": "volume",
            "brighness": "brightness"
        }

    # =====================================
    # CLEAN INPUT
    # =====================================

    def clean_text(
        self,
        text
    ):

        text = text.lower().strip()

        for wrong, correct in (
            self.typo_map.items()
        ):

            text = text.replace(
                wrong,
                correct
            )

        return text

    # =====================================
    # NORMALIZE APP NAME
    # =====================================

    def normalize_app(
        self,
        app_name
    ):

        return self.app_aliases.get(
            app_name,
            app_name
        )

    # =====================================
    # MAIN PARSER
    # =====================================

    def parse(
        self,
        user_input
    ):

        user_input = self.clean_text(
            user_input
        )

        # =================================
        # SCREENSHOT
        # =================================

        if (

            "screenshot" in user_input

            or "screen shot" in user_input

            or "capture screen" in user_input

        ):

            return {

                "action":
                "take_screenshot"
            }

        # =================================
        # OPEN APPLICATION
        # =================================

        if user_input.startswith("open"):

            count = 1

            count_match = re.search(
                r"(\\d+)",
                user_input
            )

            if count_match:

                count = int(
                    count_match.group(1)
                )

            cleaned = (
                user_input
                .replace("open", "")
                .replace("windows", "")
                .replace("window", "")
                .strip()
            )

            words = cleaned.split()

            filtered_words = []

            ignore_words = [

                "new",
                "instance",
                "instances"
            ]

            for word in words:

                if (
                    word.isdigit()
                    or word in ignore_words
                ):

                    continue

                filtered_words.append(
                    word
                )

            target = " ".join(
                filtered_words
            )

            target = self.normalize_app(
                target
            )

            return {

                "action":
                "open_application",

                "target":
                target,

                "count":
                count,

                "original":
                user_input
            }

        # =================================
        # CLOSE APPLICATION
        # =================================

        if user_input.startswith("close"):

            target = (

                user_input
                .replace("close", "")
                .strip()
            )

            target = self.normalize_app(
                target
            )

            return {

                "action":
                "close_application",

                "target":
                target
            }
                # =================================
        # FREDDY SELF CONTROL
        # =================================

        if (

            "restart yourself" in user_input
            or "restart freddy" in user_input
            or "reboot yourself" in user_input

        ):

            return {

                "action":
                "restart_freddy"
            }

        if (

            "shutdown yourself" in user_input
            or "close yourself" in user_input
            or "exit yourself" in user_input
            or "shutdown freddy" in user_input

        ):

            return {

                "action":
                "shutdown_freddy"
            }

        # =================================
        # RESTART APPLICATION
        # =================================

        if user_input.startswith("restart"):

            target = (

                user_input
                .replace("restart", "")
                .strip()
            )

            target = self.normalize_app(
                target
            )

            return {

                "action":
                "restart_application",

                "target":
                target
            }

        # =================================
        # GOOGLE SEARCH
        # =================================

        if user_input.startswith("search"):

            query = (

                user_input
                .replace("search", "")
                .strip()
            )

            return {

                "action":
                "search_google",

                "target":
                query
            }

        # =================================
        # OPEN URL
        # =================================

        websites = [

            "youtube",
            "google",
            "gmail",
            "github",
            "instagram",
            "facebook",
            "chatgpt"
        ]

        for site in websites:

            if (
                f"open {site}"
                in user_input
            ):

                return {

                    "action":
                    "open_url",

                    "target":
                    f"https://www.{site}.com"
                }

        # =================================
        # OPEN FOLDER
        # =================================

        folders = [

            "desktop",
            "downloads",
            "documents",
            "pictures",
            "music",
            "videos"
        ]

        for folder in folders:

            if (
                f"open {folder}"
                in user_input
            ):

                return {

                    "action":
                    "open_folder",

                    "target":
                    folder
                }

        # =================================
        # PROCESS CONTROL
        # =================================

        if "list processes" in user_input:

            return {

                "action":
                "list_processes"
            }

        if user_input.startswith("kill"):

            target = (

                user_input
                .replace("kill", "")
                .strip()
            )

            return {

                "action":
                "kill_process",

                "target":
                target
            }

        # =================================
        # VOLUME CONTROL
        # =================================

        if "volume" in user_input:

            if (

                "up" in user_input
                or "increase" in user_input
                or "raise" in user_input
                or "higher" in user_input
                or "louder" in user_input

            ):

                return {

                    "action":
                    "volume_up"
                }

            if (

                "down" in user_input
                or "decrease" in user_input
                or "lower" in user_input
                or "reduce" in user_input
                or "quieter" in user_input

            ):

                return {

                    "action":
                    "volume_down"
                }

            if "mute" in user_input:

                return {

                    "action":
                    "mute_volume"
                }

        # =================================
        # BRIGHTNESS CONTROL
        # =================================

        if "brightness" in user_input:

            if (

                "up" in user_input
                or "increase" in user_input
                or "raise" in user_input
                or "higher" in user_input

            ):

                return {

                    "action":
                    "brightness_up"
                }

            if (

                "down" in user_input
                or "decrease" in user_input
                or "lower" in user_input
                or "reduce" in user_input

            ):

                return {

                    "action":
                    "brightness_down"
                }

            if (

                "get" in user_input
                or "current" in user_input
                or "show" in user_input

            ):

                return {

                    "action":
                    "get_brightness"
                }

        # =================================
        # WINDOW CONTROL
        # =================================

        if "minimize all" in user_input:

            return {

                "action":
                "minimize_all_windows"
            }

        if "close current window" in user_input:

            return {

                "action":
                "close_current_window"
            }

        # =================================
        # SYSTEM CONTROL
        # =================================

        system_commands = {

            "shutdown pc":
            "shutdown_pc",

            "restart pc":
            "restart_pc",

            "sleep pc":
            "sleep_pc",

            "lock pc":
            "lock_pc",

            "logout pc":
            "logout_pc",

            "shutdown freddy":
            "shutdown_freddy",

            "restart freddy":
            "restart_freddy"
        }

        for phrase, action in (
            system_commands.items()
        ):

            if phrase in user_input:

                return {

                    "action":
                    action
                }

        # =================================
        # NO MATCH
        # =================================

        return None