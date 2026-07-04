"""
openf1.py

Reusable OpenF1 API client for TheRaceScript.
"""

import requests
import pandas as pd
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class OpenF1Client:

    BASE_URL = "https://api.openf1.org/v1"

    def __init__(self):

        self.session = requests.Session()

        retry = Retry(
            total=5,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"]
        )

        adapter = HTTPAdapter(max_retries=retry)

        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def fetch(self, endpoint, params=None):
        """
        Fetch any OpenF1 endpoint.

        Example:
            fetch("sessions")
            fetch("laps", {"session_key": 11317})
        """

        url = f"{self.BASE_URL}/{endpoint}"

        try:

            response = self.session.get(
                url,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return pd.DataFrame(data)

        except requests.exceptions.RequestException as e:

            print(f"[ERROR] {e}")

            return pd.DataFrame()

    def save_csv(self, dataframe, filepath):

        dataframe.to_csv(
            filepath,
            index=False
        )

        print(f"Saved -> {filepath}")