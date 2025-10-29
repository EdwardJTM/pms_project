from django import template

register = template.Library()

@register.filter
def filter_attr(queryset, arg):
    """
    Filter a queryset by attribute
    Usage: {{ items|filter_attr:"attr_name=value" }}
    """
    if not queryset:
        return queryset
    
    try:
        attr_name, value = arg.split('=')
        return [item for item in queryset if getattr(item, attr_name, None) == value]
    except (ValueError, AttributeError):
        return queryset