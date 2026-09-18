import requests
from datetime import datetime, timezone

from contests.models import Contest


LEETCODE_API_URL = "https://leetcode.com/graphql"


def fetch_leetcode_contests():
    query = """
    query {
        allContests {
            title
            titleSlug
            startTime
            duration
        }
    }
    """

    response = requests.post(
        LEETCODE_API_URL,
        json={"query": query},
        timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    return data["data"]["allContests"]


def sync_leetcode_contests():
    contests = fetch_leetcode_contests()

    synced_count = 0

    for contest in contests:
        start_time = datetime.fromtimestamp(
            contest["startTime"],
            tz=timezone.utc,
        )

        duration_seconds = contest["duration"]

        end_time = datetime.fromtimestamp(
            contest["startTime"] + duration_seconds,
            tz=timezone.utc,
        )

        # Only save upcoming contests
        if start_time < datetime.now(timezone.utc):
            continue

        Contest.objects.update_or_create(
            platform="leetcode",
            contest_id=contest["titleSlug"],
            defaults={
                "name": contest["title"],
                "url": f"https://leetcode.com/contest/{contest['titleSlug']}/",
                "start_time": start_time,
                "end_time": end_time,
                "duration_seconds": duration_seconds,
            },
        )

        synced_count += 1

    return synced_count