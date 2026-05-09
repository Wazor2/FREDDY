import os
from pathlib import Path
import pyautogui


class FileControl:

    # =========================================
    # FIND REAL WINDOWS SPECIAL FOLDER
    # =========================================
    def find_special_folder(self, folder_name):

        home = Path.home()

        possible_paths = {

            "desktop": [
                home / "Desktop",
                home / "OneDrive" / "Desktop"
            ],

            "downloads": [
                home / "Downloads",
                home / "OneDrive" / "Downloads"
            ],

            "documents": [
                home / "Documents",
                home / "OneDrive" / "Documents"
            ],

            "pictures": [
                home / "Pictures",
                home / "OneDrive" / "Pictures"
            ],

            "music": [
                home / "Music",
                home / "OneDrive" / "Music"
            ],

            "videos": [
                home / "Videos",
                home / "OneDrive" / "Videos"
            ]
        }

        folder_name = (
            folder_name
            .lower()
            .strip()
        )

        if folder_name not in possible_paths:

            return None

        for path in possible_paths[
            folder_name
        ]:

            if path.exists():

                return path

        return None

    # =========================================
    # OPEN FOLDER
    # =========================================
    def open_folder(self, folder_name):

        try:

            folder_path = (
                self.find_special_folder(
                    folder_name
                )
            )

            if not folder_path:

                return {
                    "status": "error",
                    "result":
                    f"Folder not found: "
                    f"{folder_name}"
                }

            os.startfile(
                str(folder_path)
            )

            return {
                "status": "success",
                "result":
                f"Opened {folder_name}"
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    # =========================================
    # CREATE FOLDER
    # =========================================
    def create_folder(self, folder_name):

        try:

            new_folder = (
                Path.cwd()
                / folder_name
            )

            new_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            return {
                "status": "success",
                "result":
                f"Created folder "
                f"{folder_name}"
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    # =========================================
    # TAKE SCREENSHOT
    # =========================================
    def take_screenshot(self):

        try:

            screenshot = (
                pyautogui.screenshot()
            )

            desktop = (
                self.find_special_folder(
                    "desktop"
                )
            )

            if not desktop:

                desktop = Path.home()

            save_path = (
                desktop
                / "freddy_screenshot.png"
            )

            screenshot.save(save_path)

            return {
                "status": "success",
                "result":
                f"Screenshot saved to "
                f"{save_path}"
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }


# =========================================
# GLOBAL INSTANCE
# =========================================

controller = FileControl()


# =========================================
# EXPORTED FUNCTIONS
# =========================================

def open_folder(folder_name):
    return controller.open_folder(folder_name)


def create_folder(folder_name):
    return controller.create_folder(folder_name)


def take_screenshot():
    return controller.take_screenshot()