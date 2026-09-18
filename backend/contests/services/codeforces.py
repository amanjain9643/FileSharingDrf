import requests
from datetime import datetime, timezone

from contests.models import Contest


CODEFORCES_API_URL = "https://codeforces.com/api/contest.list"


def fetch_codeforces_contests():
    response = requests.get(
        CODEFORCES_API_URL,
        params={"gym": "false"},
        timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    if data["status"] != "OK":
        raise Exception(data.get("comment", "Codeforces API error"))

    return data["result"]


def sync_codeforces_contests():
    contests = fetch_codeforces_contests()

    synced_count = 0

    for contest in contests:

        # We only want contests that haven't started yet.
        if contest["phase"] != "BEFORE":
            continue

        start_time = datetime.fromtimestamp(
            contest["startTimeSeconds"],
            tz=timezone.utc,
        )

        end_time = datetime.fromtimestamp(
            contest["startTimeSeconds"] + contest["durationSeconds"],
            tz=timezone.utc,
        )

        Contest.objects.update_or_create(
            platform="codeforces",
            contest_id=str(contest["id"]),
            defaults={
                "name": contest["name"],
                "url": f"https://codeforces.com/contest/{contest['id']}",
                "start_time": start_time,
                "end_time": end_time,
                "duration_seconds": contest["durationSeconds"],
            },
        )

        synced_count += 1

    return synced_count