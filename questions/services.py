from datetime import timedelta
from django.utils import timezone
from django.db.models import Sum
from .models import Question, Answer, Tag
from django.core.cache import cache


def calculate_best_members():
    since = timezone.now() - timedelta(days=7)
    members = {}

    for model in (Question, Answer):
        posts = (
            model.objects
            .filter(created_at__gte=since)
            .values("id", "author_id", "author__username")
            .annotate(rating=Sum("likes__value", default=0))
        )

        for post in posts:
            user_id = post["author_id"]
            rating = post["rating"]

            if user_id not in members or rating > members[user_id]["rating"]:
                members[user_id] = {
                    "id": user_id,
                    "username": post["author__username"],
                    "rating": rating
                }

    return sorted(
        members.values(),
        key=lambda member: (-member["rating"], member["id"])
    )[:10]


def calculate_popular_tags():
    return list(
        Tag.objects.popular().values("name", "slug")
    )


def get_popular_tags():
    tags = cache.get("popular_tags")

    if tags is None:
        tags = calculate_popular_tags()
        cache.set("popular_tags", tags)

    return tags


def get_best_members():
    members = cache.get("best_members")

    if members is None:
        members = calculate_best_members()
        cache.set("best_members", members)

    return members