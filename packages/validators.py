class PhoneValidator:
    """Encapsulates Ugandan phone normalization and validation."""

    @staticmethod
    def normalize(phone: str) -> str:
        cleaned = phone.strip().replace(" ", "")
        if cleaned.startswith("0"):
            return "+256" + cleaned[1:]
        if not cleaned.startswith("+"):
            return "+" + cleaned
        return cleaned


class QuantityValidator:
    """Encapsulates quantity validation."""

    @staticmethod
    def is_valid(value: str) -> bool:
        try:
            return float(value) > 0
        except (ValueError, TypeError):
            return False


# Backwards-compatible module-level helpers
def normalize_ug_phone(phone: str) -> str:
    return PhoneValidator.normalize(phone)


def is_valid_quantity(value: str) -> bool:
    return QuantityValidator.is_valid(value)