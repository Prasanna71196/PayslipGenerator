from django import template
from num2words import num2words

register = template.Library()

@register.filter
def amount_in_words(value):
    try:
        n = int(value)
    except (ValueError, TypeError):
        return ""
    return num2words(n, lang='en_IN').replace(',', '').title()
