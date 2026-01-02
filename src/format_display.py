

def format_display(context, currency_keys=[], percent_keys=[], date_keys=[]):
    """
    In-place updates the dictionary to turn numbers into pretty strings.
    """
    for key, val in context.items():
        if val is None:
            context[key] = "-"  # Handle missing data gracefully
            continue
            
        if key in currency_keys:
            # Format as Currency: $1,234.56
            context[key] = f"${val:,.2f}"
            
        elif key in percent_keys:
            # Format as Percent: 12.5%
            context[key] = f"{val:.1%}"
            
        elif key in date_keys:
            # Format Date: Jan 01, 2025 (Assuming val is a datetime object)
            try:
                context[key] = val.strftime("%b %d, %Y")
            except:
                pass # Keep original if not a date object
    
    return context