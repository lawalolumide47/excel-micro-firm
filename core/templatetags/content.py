from django import template
from core.models import ContentBlock

register = template.Library()


@register.simple_tag
def c(key, default=""):
    try:
        return ContentBlock.objects.get(key=key).value or default
    except ContentBlock.DoesNotExist:
        return default