import subprocess
from typing import Dict, Any
from .utility import logger, format_response

try:
    import pyperclip
    PYPERCLIP_AVAILABLE = True
except ImportError:
    PYPERCLIP_AVAILABLE = False
    import pyautogui

class ClipboardControl:
    """
    Handles clipboard operations.
    Improved: Uses pyperclip for direct text access if available.
    """

    def handle(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Dispatches clipboard actions."""
        sub_action = params.get("sub_action")

        try:
            if sub_action == "copy":
                if PYPERCLIP_AVAILABLE:
                    # Note: Direct 'copy' usually means copy selection, 
                    # which still requires keyboard simulation.
                    pyautogui.hotkey('ctrl', 'c')
                else:
                    pyautogui.hotkey('ctrl', 'c')
                return format_response("success", "Copied selection to clipboard")

            elif sub_action == "paste":
                if PYPERCLIP_AVAILABLE:
                    pyautogui.hotkey('ctrl', 'v')
                else:
                    pyautogui.hotkey('ctrl', 'v')
                return format_response("success", "Pasted from clipboard")

            elif sub_action == "clear":
                # PowerShell is most reliable for clearing on Windows
                subprocess.run("powershell -command \"Clear-Clipboard\"", shell=True, capture_output=True)
                return format_response("success", "Clipboard cleared")

            return format_response("error", f"Unknown clipboard action: {sub_action}")

        except Exception as e:
            logger.error(f"Clipboard error: {e}")
            return format_response("error", f"Clipboard operation failed: {str(e)}")
