# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 2
# Question Number: 2.1 (helper module)
"""Helper functions for the retail billing system."""

GST_RATE = 0.18


def calculate_discount(subtotal):
    """Tiered discount: 5% above 1000, 10% above 5000, 15% above 10000."""
    if subtotal > 10000:
        return subtotal * 0.15
    if subtotal > 5000:
        return subtotal * 0.10
    if subtotal > 1000:
        return subtotal * 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def format_currency(value):
    return f"Rs. {value:,.2f}"
