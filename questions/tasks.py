from celery import shared_task
from django.core.cache import cache
from .services import calculate_popular_tags, calculate_best_members
import requests
from django.conf import settings
from django.core.mail import send_mail
from .models import Answer

@shared_task
def update_popular_tags():
    tags = calculate_popular_tags()

    cache.set("popular_tags", tags)

    return tags


@shared_task
def update_best_members():
    members = calculate_best_members()

    cache.set("best_members", members)

    return members


@shared_task
def publish_new_answer(question_id, answer_id):
    response = requests.post(
        f"{settings.CENTRIFUGO_API_URL}/publish",
        headers={
            "X-API-Key": settings.CENTRIFUGO_API_KEY
        },
        json={
            "channel": f"question:{question_id}",
            "data": {
                "answer_id": answer_id
            }
        },
        timeout=5
    )

    response.raise_for_status()

    result = response.json()

    if "error" in result:
        raise RuntimeError(result["error"])

    return result


@shared_task
def send_answer_email(answer_id):
    answer = Answer.objects.select_related(
        "question__author"
    ).get(id=answer_id)

    question = answer.question

    if not question.author.email:
        return 0

    return send_mail(
        subject="Новый ответ на ваш вопрос",
        message=f'На ваш вопрос "{question.title}" появился новый ответ.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[question.author.email]
    )