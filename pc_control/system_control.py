import os
import subprocess


# =========================================
# SHUTDOWN PC
# =========================================

def shutdown_pc():

    os.system(
        "shutdown /s /t 1"
    )

    return {

        "status": "success",

        "result":
        "PC shutdown initiated."
    }


# =========================================
# RESTART PC
# =========================================

def restart_pc():

    os.system(
        "shutdown /r /t 1"
    )

    return {

        "status": "success",

        "result":
        "PC restart initiated."
    }


# =========================================
# SLEEP PC
# =========================================

def sleep_pc():

    os.system(
        "rundll32.exe powrprof.dll,SetSuspendState 0,1,0"
    )

    return {

        "status": "success",

        "result":
        "PC entering sleep mode."
    }


# =========================================
# LOCK PC
# =========================================

def lock_pc():

    os.system(
        "rundll32.exe user32.dll,LockWorkStation"
    )

    return {

        "status": "success",

        "result":
        "PC locked."
    }


# =========================================
# LOGOUT PC
# =========================================

def logout_pc():

    os.system(
        "shutdown /l"
    )

    return {

        "status": "success",

        "result":
        "User logged out."
    }


# =========================================
# SHUTDOWN FREDDY
# =========================================

def shutdown_freddy():

    os._exit(0)


# =========================================
# RESTART FREDDY
# =========================================

def restart_freddy():

    import os
    import subprocess

    bat_path = (
        r"C:\Users\omman\OneDrive\Desktop\FREDDY_V2.bat"
    )

    subprocess.Popen(
        [
            "cmd",
            "/c",
            "start",
            "",
            bat_path
        ]
    )

    os._exit(0)