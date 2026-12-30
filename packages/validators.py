def normalize_ug_phone(phone: str) -> str:
    cleaned = phone.strip().replace(" ", "")
    if cleaned.startswith("0"):
        return "+256" + cleaned[1:]
    if not cleaned.startswith("+"):
        return "+" + cleaned
    return cleaned

def is_valid_quantity(value: str) -> bool:
    try:
        return float(value) > 0
    except ValueError:
        return False
