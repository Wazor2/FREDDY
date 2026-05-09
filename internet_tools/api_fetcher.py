import requests
import logging

logger = logging.getLogger(__name__)

def fetch_api_data(url, method=\'GET\', headers=None, data=None, json_data=None):
    """Fetches data from a given API endpoint."""
    try:
        logger.info(f"Fetching data from API: {url}")
        response = requests.request(method, url, headers=headers, data=data, json=json_data, timeout=10)
        response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching from API {url}: {e}")
        return {"error": str(e)}
