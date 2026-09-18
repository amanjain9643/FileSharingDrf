import requests
from datetime import datetime

from contests.models import Contest


CODECHEF_API_URL = "https://www.codechef.com/api/list/contests/all"


def fetch_codechef_contests():
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json",
    }

    response = requests.get(
        CODECHEF_API_URL,
        headers=headers,
        timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    return data.get("future_contests", [])


def sync_codechef_contests():
    contests = fetch_codechef_contests()

    synced_count = 0

    for contest in contests:
        start_time = datetime.fromisoformat(
            contest["contest_start_date_iso"]
        )

        end_time = datetime.fromisoformat(
            contest["contest_end_date_iso"]
        )

        Contest.objects.update_or_create(
            platform="codechef",
            contest_id=contest["contest_code"],
            defaults={
                "name": contest["contest_name"],
                "url": f"https://www.codechef.com/{contest['contest_code']}",
                "start_time": start_time,
                "end_time": end_time,
                "duration_seconds": int(
                    (end_time - start_time).total_seconds()
                ),
            },
        )

        synced_count += 1

    return synced_count