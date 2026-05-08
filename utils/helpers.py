import locale

def format_currency(amount: float) -> str:
    # Basic formatting, could be extended to locale specific
    return f"₹{amount:,.2f}"

def format_date(date_str: str) -> str:
    # Could be extended to custom formats
    return date_str
