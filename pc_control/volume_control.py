import logging
import pyautogui

logger = logging.getLogger(__name__)


class VolumeControl:

    # =========================================
    # VOLUME UP
    # =========================================
    def volume_up(self, amount=5):

        try:

            for _ in range(amount):

                pyautogui.press(
                    "volumeup"
                )

            return {
                "status": "success",
                "result": (
                    f"Increased volume "
                    f"by {amount}"
                )
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    # =========================================
    # VOLUME DOWN
    # =========================================
    def volume_down(self, amount=5):

        try:

            for _ in range(amount):

                pyautogui.press(
                    "volumedown"
                )

            return {
                "status": "success",
                "result": (
                    f"Decreased volume "
                    f"by {amount}"
                )
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    # =========================================
    # MUTE
    # =========================================
    def mute_volume(self):

        try:

            pyautogui.press(
                "volumemute"
            )

            return {
                "status": "success",
                "result": "Volume muted."
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }


# =============================================
# GLOBAL INSTANCE
# =============================================

controller = VolumeControl()


# =============================================
# EXPORTED FUNCTIONS
# =============================================

def volume_up(amount=5):
    return controller.volume_up(amount)


def volume_down(amount=5):
    return controller.volume_down(amount)


def mute_volume():
    return controller.mute_volume()