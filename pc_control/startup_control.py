import os
import sys
from pathlib import Path
from typing import Dict, Any
from .utility import logger, format_response

class StartupControl:
    """
    Manages applications in Windows Startup.
    Improved: Real shortcut (.lnk) creation using win32com.
    """

    def __init__(self):
        self.startup_folder = Path(os.getenv('APPDATA')) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"

    def _create_shortcut(self, target_path: str, shortcut_name: str):
        """Creates a Windows shortcut using COM."""
        try:
            from win32com.client import Dispatch
            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(str(self.startup_folder / f"{shortcut_name}.lnk"))
            shortcut.Targetpath = target_path
            shortcut.WorkingDirectory = str(Path(target_path).parent)
            shortcut.save()
            return True
        except ImportError:
            # Fallback: create a simple batch file if pywin32 is missing
            with open(self.startup_folder / f"{shortcut_name}.bat", "w") as f:
                f.write(f'start "" "{target_path}"')
            return True
        except Exception as e:
            logger.error(f"Shortcut creation failed: {e}")
            return False

    def handle(self, target: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Adds or removes apps from startup."""
        sub_action = params.get("sub_action", "add")
        
        # Default to Freddy if no target
        if not target or "freddy" in target.lower():
            target_name = "FreddyV2"
            target_path = sys.executable # Path to python interpreter or bundled exe
        else:
            target_name = target
            target_path = target # In real use, we'd need the full path

        try:
            if sub_action == "add":
                if self._create_shortcut(target_path, target_name):
                    return format_response("success", f"Added {target_name} to startup.")
                return format_response("error", "Failed to create startup shortcut.")

            elif sub_action == "remove":
                # Check for both .lnk and .bat
                removed = False
                for ext in [".lnk", ".bat"]:
                    path = self.startup_folder / f"{target_name}{ext}"
                    if path.exists():
                        os.remove(path)
                        removed = True
                if removed:
                    return format_response("success", f"Removed {target_name} from startup.")
                return format_response("error", f"{target_name} not found in startup.")

            return format_response("error", f"Unknown startup action: {sub_action}")

        except Exception as e:
            logger.error(f"Startup control error: {e}")
            return format_response("error", f"Startup control failed: {str(e)}")
