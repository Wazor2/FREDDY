import requests
import json
import logging

logger = logging.getLogger(__name__)


class OllamaInterface:

    def __init__(self, host="http://localhost:11434"):
        self.host = host

    # =========================
    # NORMAL GENERATE
    # =========================
    def generate(self, model_name, prompt):

        url = f"{self.host}/api/generate"

        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False
        }

        try:

            logger.info(
                f"Sending generate request to Ollama for model {model_name}"
            )

            response = requests.post(
                url,
                json=payload
            )

            response.raise_for_status()

            data = response.json()

            return data.get(
                "response",
                ""
            )

        except Exception as e:

            logger.error(
                f"Ollama generate error: {e}"
            )

            return f"Error: {e}"

    # =========================
    # STREAM GENERATE
    # =========================
    def generate_stream(
        self,
        model_name,
        prompt
    ):

        url = f"{self.host}/api/generate"

        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": True
        }

        try:

            logger.info(
                f"Streaming response from model {model_name}"
            )

            response = requests.post(
                url,
                json=payload,
                stream=True
            )

            response.raise_for_status()

            for line in response.iter_lines():

                if line:

                    data = json.loads(
                        line.decode("utf-8")
                    )

                    chunk = data.get(
                        "response",
                        ""
                    )

                    yield chunk

        except Exception as e:

            logger.error(
                f"Streaming error: {e}"
            )

            yield f"\nError: {e}"