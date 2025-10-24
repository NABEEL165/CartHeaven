from django import template

register = template.Library()


@register.filter(name='discount_percentage')
def discount_percentage(original_price, selling_price):
    """Calculate discount percentage between original and selling price"""
    try:
        original = float(original_price)
        selling = float(selling_price)
        
        if original <= 0 or selling >= original:
            return 0
        
        discount = ((original - selling) / original) * 100
        return int(discount)
    except (ValueError, TypeError, ZeroDivisionError):
        return 0
