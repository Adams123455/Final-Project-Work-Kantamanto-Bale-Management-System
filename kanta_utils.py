def validate_price(price_str):
    result = 0
    try:
        price = float(price_str)
        if price > 0:
            result = price
    except ValueError:
        result = 0
    return result

def change_currency(amount):
    return "GHS" + str(round(amount, 2))

def list_length(list):
    return len(list)