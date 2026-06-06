from django import template

register = template.Library()


@register.filter
def split(value, delimiter=','):
    """
    Split a string by delimiter.
    - split:"," → returns a flat list of strings (for simple loops)
    - split:"|" → returns a list of tuples split further on "," (for multi-var loops)
    """
    if delimiter == '|':
        rows = []
        for row in value.split('|'):
            row = row.strip()
            parts = [p.strip() for p in row.split(',', maxsplit=2)]
            rows.append(tuple(parts))
        return rows
    return [item.strip() for item in value.split(delimiter)]
