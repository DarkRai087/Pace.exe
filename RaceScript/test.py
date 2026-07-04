from Src.api.openf1 import OpenF1Client

client = OpenF1Client()

laps = client.fetch(
    "laps",
    {
        "session_key": 11317
    }
)

print(laps.head())

print(len(laps))