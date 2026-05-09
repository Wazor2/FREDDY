from pathlib import Path
import pyautogui


class ScreenshotControl:

    # =========================================
    # TAKE SCREENSHOT
    # =========================================
    def take_screenshot(self):

        try:

            screenshot = pyautogui.screenshot()

            save_path = (
                Path.home()
                / "Desktop"
                / "freddy_screenshot.png"
            )

            screenshot.save(save_path)

            return {
                "status": "success",
                "result": (
                    f"Screenshot saved to "
                    f"{save_path}"
                )
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }


# =========================================
# GLOBAL INSTANCE
# =========================================

controller = ScreenshotControl()


# =========================================
# EXPORTED FUNCTIONS
# =========================================

def take_screenshot():
    return controller.take_screenshot()