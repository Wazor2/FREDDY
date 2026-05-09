import pyautogui
from typing import Dict, Any
from .utility import logger, format_response

class MediaControl:
    """
    Handles media playback.
    Note: Most media control is standardized via global media keys.
    """

    def handle(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Dispatches media control keys with robust error handling."""
        sub_action = params.get("sub_action")
        logger.info(f"Media action: {sub_action}")

        try:
            # Using pyautogui to simulate hardware media keys
            if sub_action == "play_pause":
                pyautogui.press("playpause")
                return format_response("success", "Toggled media play/pause")

            elif sub_action == "next":
                pyautogui.press("nexttrack")
                return format_response("success", "Skipped to next track")

            elif sub_action == "previous":
                pyautogui.press("prevtrack")
                return format_response("success", "Returned to previous track")

            return format_response("error", f"Unknown media action: {sub_action}")

        except Exception as e:
            logger.error(f"Media control error: {e}")
            return format_response("error", f"Media control failed: {str(e)}")
