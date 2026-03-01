from django import template

register = template.Library()

@register.filter
def is_maintenance(reason):
    """Checks if the history reason starts with our special maintenance tag."""
    if reason and str(reason).startswith("MAINTENANCE|"):
        return True
    return False

@register.filter
def get_maint_cost(reason):
    """Extracts the cost from the middle of the string."""
    try:
        return str(reason).split("|")[1]
    except:
        return "0.00"

@register.filter
def get_maint_desc(reason):
    """Extracts the description from the end of the string."""
    try:
        return str(reason).split("|")[2]
    except:
        return reason