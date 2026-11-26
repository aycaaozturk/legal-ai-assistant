import requests
import time
# returns the law we want with metadata

BASE_URL = "https://recht.nulegal.eu"
#none = null

def request_with_retry(
    url: str,                        # address for the request
    params: dict | None = None,      # query parameters, can be dict or null
    retries: int = 3,              # retry 3 times (first try + 3 retires)
    timeout: int = 10            # if no response in 10 secs, stop the exe  -> timeout exception
) -> dict:
    """
    Sends a GET request and retries if the request fails.

    Example:
    retries=3
    -> first request
    -> retry 1
    -> retry 2
    -> retry 3
    """

    last_error = None

    for attempt in range(retries + 1):
        try:
            response = requests.get(
                url,
                params=params,
                timeout=timeout
            )

            response.raise_for_status()

            return response.json()

        except requests.RequestException as error: # error object
            last_error = error # if error occurs, saves it with ladt error

            print(
                f"Request failed "
                f"(attempt {attempt + 1}/{retries + 1}): "
                f"{error}"
            )

            if attempt < retries:
                time.sleep(2)  # wait for 2 secs without sending any requests

                # example: reques1 -> failed -> wait 2 secs -> request2 -> ...
                # because e.g. the server my be down for a short time period etc

    raise last_error



def search_laws(
    query: str,    # the law we want
    limit: int = 5  # bring this many responses
) -> dict:

    url = f"{BASE_URL}/v1/search"  # endpoint: search

    params = {
        "q": query,
        "limit": limit
    }

    return request_with_retry(
        url=url,
        params=params
    )




# get the complete text, not snippet/summary

def get_norm(    # specific section in a law
    law: str,
    reference: str
) -> dict:

    url = f"{BASE_URL}/v1/norm/{law}/{reference}"

    return request_with_retry(url=url)


def get_law(law: str) -> dict:   # general info

    url = f"{BASE_URL}/v1/law/{law}"

    return request_with_retry(url=url)