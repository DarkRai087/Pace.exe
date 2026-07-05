"""
sessions.py

Downloads all available F1 sessions from OpenF1
and stores them locally.
"""

import os

from Src.api.openf1 import OpenF1Client


def download_sessions():

    client = OpenF1Client()

    print("Downloading sessions...")

    sessions = client.fetch("sessions")

    if sessions.empty:
        print("No sessions downloaded.")
        return

    os.makedirs("data/raw", exist_ok=True)

    filepath = "data/raw/sessions.csv"

    client.save_csv(sessions, filepath)

    print(f"\nDownloaded {len(sessions)} sessions")

    print("\nColumns:")

    print(sessions.columns.tolist())

    print("\nPreview:")

    print(sessions.head())


if __name__ == "__main__":
    download_sessions()