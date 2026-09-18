from django.db import models


class Contest(models.Model):
    PLATFORM_CHOICES = [
        ("codeforces", "Codeforces"),
        ("leetcode", "LeetCode"),
        ("atcoder", "AtCoder"),
        ("codechef", "CodeChef"),
    ]

    name = models.CharField(max_length=255)
    platform = models.CharField(
        max_length=20,
        choices=PLATFORM_CHOICES
    )

    contest_id = models.CharField(max_length=255)

    url = models.URLField()

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    duration_seconds = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["start_time"]
        constraints = [
            models.UniqueConstraint(
                fields=["platform", "contest_id"],
                name="unique_platform_contest"
            )
        ]

    def __str__(self):
        return f"{self.platform} - {self.name}"