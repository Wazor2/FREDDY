import pyautogui


class WindowControl:

    def minimize_all_windows(self):

        pyautogui.hotkey(
            "win",
            "d"
        )

        return {
            "status": "success",
            "result": "Minimized all windows."
        }

    def close_current_window(self):

        pyautogui.hotkey(
            "alt",
            "f4"
        )

        return {
            "status": "success",
            "result": "Closed current window."
        }

    def switch_window(self):

        pyautogui.hotkey(
            "alt",
            "tab"
        )

        return {
            "status": "success",
            "result": "Switched window."
        }

    def show_desktop(self):

        pyautogui.hotkey(
            "win",
            "d"
        )

        return {
            "status": "success",
            "result": "Showing desktop."
        }


# =========================================
# GLOBAL INSTANCE
# =========================================

controller = WindowControl()


# =========================================
# EXPORTED FUNCTIONS
# =========================================

def minimize_all_windows():
    return controller.minimize_all_windows()


def close_current_window():
    return controller.close_current_window()


def switch_window():
    return controller.switch_window()


def show_desktop():
    return controller.show_desktop()