import os
from pathlib import Path

import pandas as pd
from tqdm import tqdm

from Src.api.openf1 import OpenF1Client


ENDPOINTS = [
    "laps",
    "weather",
    "position",
    "stints",
    "race_control"
]


class BulkDownloader:

    def __init__(self):

        self.client = OpenF1Client()

        self.output = Path("data/raw")

        self.output.mkdir(parents=True, exist_ok=True)

    def download_session(self, session):

        session_key = session["session_key"]

        year = session["year"]

        folder = self.output / str(year) / str(session_key)

        folder.mkdir(parents=True, exist_ok=True)

        print(f"\nSession {session_key}")

        for endpoint in ENDPOINTS:

            try:

                df = self.client.fetch(
                    endpoint,
                    {
                        "session_key": session_key
                    }
                )

                file = folder / f"{endpoint}.csv"

                df.to_csv(file, index=False)

                print(
                    f"{endpoint:<15}"
                    f"{len(df):>8} rows"
                )

            except Exception as e:

                print(endpoint, e)

    def run(self):

        sessions = pd.read_csv(
            "data/raw/sessions.csv"
        )

        race_sessions = sessions[
            sessions["session_name"] == "Race"
        ]

        print(
            f"\nFound {len(race_sessions)} race sessions.\n"
        )

        for _, session in tqdm(
            race_sessions.iterrows(),
            total=len(race_sessions)
        ):

            self.download_session(session)


if __name__ == "__main__":

    BulkDownloader().run()