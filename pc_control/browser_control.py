import webbrowser
import subprocess
import os
import logging
from urllib.parse import quote_plus

logger = logging.getLogger(__name__)


class BrowserControl:

    def __init__(self):

        self.chrome_path = (
            r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        )

    # =========================================
    # OPEN URL
    # =========================================
    def open_url(self, url):

        try:

            if not url.startswith(
                ("http://", "https://")
            ):

                url = "https://" + url

            # =====================================
            # CHROME NEW WINDOW
            # =====================================
            if os.path.exists(
                self.chrome_path
            ):

                subprocess.Popen([
                    self.chrome_path,
                    "--new-window",
                    url
                ])

            else:

                webbrowser.open(url)

            return {
                "status": "success",
                "result": f"Opened {url}"
            }

        except Exception as e:

            logger.error(e)

            return {
                "status": "error",
                "result": str(e)
            }

    # =========================================
    # GOOGLE SEARCH
    # =========================================
    def search_google(self, query):

        try:

            search_url = (
                "https://www.google.com/search?q="
                + quote_plus(query)
            )

            return self.open_url(
                search_url
            )

        except Exception as e:

            return {
                "status": "error",
                "result": str(e)
            }


# =============================================
# GLOBAL INSTANCE
# =============================================

controller = BrowserControl()


# =============================================
# EXPORTED FUNCTIONS
# =============================================

def open_url(url):
    return controller.open_url(url)


def search_google(query):
    return controller.search_google(query)