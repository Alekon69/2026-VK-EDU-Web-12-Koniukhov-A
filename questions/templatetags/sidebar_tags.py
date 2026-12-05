from django import template
from questions.services import get_popular_tags, get_best_members

register = template.Library()


@register.inclusion_tag("sidebar.html")
def show_sidebar():
    return {
        "popular_tags": get_popular_tags(),
        "best_members": get_best_members(),
    }