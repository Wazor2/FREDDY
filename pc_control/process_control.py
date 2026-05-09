import psutil
import subprocess


class ProcessControl:

    # =========================================
    # LIST PROCESSES
    # =========================================
    def list_processes(self):

        try:

            processes = []

            for proc in psutil.process_iter(
                ["pid", "name"]
            ):

                try:

                    processes.append({
                        "pid": proc.info["pid"],
                        "name": proc.info["name"]
                    })

                except:
                    pass

            return {
                "status": "success",
                "result": processes[:25]
            }

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }

    # =========================================
    # KILL PROCESS
    # =========================================
    def kill_process(self, process_name):

        try:

            subprocess.run(
                f"taskkill /f /im {process_name}.exe",
                shell=True,
                capture_output=True
            )

            return {
                "status": "success",
                "result": (
                    f"Killed process "
                    f"{process_name}"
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

controller = ProcessControl()


# =========================================
# EXPORTED FUNCTIONS
# =========================================

def list_processes():
    return controller.list_processes()


def kill_process(process_name):
    return controller.kill_process(process_name)