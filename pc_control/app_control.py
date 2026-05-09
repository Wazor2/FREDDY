import os
import time
import subprocess


# =========================================
# APP PATHS
# =========================================

APP_MAP = {

    "chrome":
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",

    "browser":
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",

    "google":
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",

    "notepad":
    "notepad.exe",

    "calculator":
    "calc.exe",

    "paint":
    "mspaint.exe",

    "mspaint":
    "mspaint.exe",

    "cmd":
    "cmd.exe",

    "command prompt":
    "cmd.exe",

    "spotify":
    r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe"
}


# =========================================
# RESOLVE APP
# =========================================

def resolve_app(app_name):

    app_name = (
        app_name
        .lower()
        .strip()
    )

    return APP_MAP.get(
        app_name,
        app_name
    )


# =========================================
# OPEN APPLICATION
# =========================================

def open_application(
    app_name,
    count=1
):

    try:

        app = resolve_app(
            app_name
        )

        count = max(
            1,
            int(count)
        )

        # =================================
        # SINGLE CHROME WINDOW
        # =================================

        if (
            "chrome.exe"
            in app.lower()
            and count == 1
        ):

            expanded = os.path.expandvars(
                app
            )

            subprocess.Popen(
                [
                    expanded,
                    "--new-window"
                ]
            )

            return {

                "status":
                "success",

                "result":
                "Opened Chrome"
            }

        # =================================
        # MULTIPLE CHROME WINDOWS
        # =================================

        for i in range(count):

            if (
                "chrome.exe"
                in app.lower()
            ):

                expanded = os.path.expandvars(
                    app
                )

                profile_path = (
                    f"%TEMP%\\freddy_chrome_{i}"
                )

                profile_path = os.path.expandvars(
                    profile_path
                )

                subprocess.Popen(

                    [
                        expanded,
                        "--new-window",
                        f"--user-data-dir={profile_path}"
                    ]
                )

            # =================================
            # NORMAL EXE
            # =================================

            elif (
                app.endswith(".exe")
                or ":" in app
            ):

                expanded = os.path.expandvars(
                    app
                )

                subprocess.Popen(
                    expanded,
                    shell=True
                )

            # =================================
            # SHELL APPS
            # =================================

            else:

                subprocess.Popen(
                    app,
                    shell=True
                )

            time.sleep(1)

        return {

            "status":
            "success",

            "result":
            f"Opened {count} "
            f"window(s) of "
            f"{app_name}"
        }
            # =================================
        # FALLBACK WINDOWS SEARCH
        # =================================

        try:

            subprocess.Popen(

                f'start "" "shell:AppsFolder\\{app_name}"',

                shell=True
            )

            return {

                "status":
                "success",

                "result":
                f"Tried opening {app_name}"
            }

        except:
            pass

    except Exception as e:

        return {

            "status":
            "error",

            "result":
            str(e)
        }

# =========================================
# CLOSE APPLICATION
# =========================================

def close_application(
    app_name
):

    try:

        app = resolve_app(
            app_name
        )

        exe_name = (
            os.path.basename(app)
        )

        subprocess.run(

            f'taskkill /f /im "{exe_name}"',

            shell=True,
            capture_output=True
        )

        return {

            "status":
            "success",

            "result":
            f"Closed {app_name}"
        }

    except Exception as e:

        return {

            "status":
            "error",

            "result":
            str(e)
        }


# =========================================
# RESTART APPLICATION
# =========================================

def restart_application(
    app_name
):

    close_application(
        app_name
    )

    time.sleep(1)

    return open_application(
        app_name
    )