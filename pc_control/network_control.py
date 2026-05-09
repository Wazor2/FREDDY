import subprocess
import socket


class NetworkControl:

    def wifi_on(self):

        subprocess.run(
            'netsh interface set interface "Wi-Fi" enable',
            shell=True
        )

        return {
            "status": "success",
            "result": "WiFi enabled."
        }

    def wifi_off(self):

        subprocess.run(
            'netsh interface set interface "Wi-Fi" disable',
            shell=True
        )

        return {
            "status": "success",
            "result": "WiFi disabled."
        }

    def get_ip(self):

        hostname = socket.gethostname()

        ip = socket.gethostbyname(
            hostname
        )

        return {
            "status": "success",
            "result": ip
        }


# =========================================
# GLOBAL INSTANCE
# =========================================

controller = NetworkControl()


# =========================================
# EXPORTED FUNCTIONS
# =========================================

def wifi_on():
    return controller.wifi_on()


def wifi_off():
    return controller.wifi_off()


def get_ip():
    return controller.get_ip()