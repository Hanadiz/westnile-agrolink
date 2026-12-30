from database.models import MarketPrice


class MarketPricingService:
    """Encapsulates market price formatting logic."""

    def get_formatted_prices(self, header: str = "END Today's Arua Market Rates (UGX/kg):") -> str:
        prices = MarketPrice.query.all()
        if not prices:
            return "END Market prices unavailable today."
        lines = [header]
        for p in prices:
            lines.append(f"- {p.crop_type}: {p.price_ugx_per_kg:,}")
        return "\n".join(lines)


# Backwards-compatible helper
def get_formatted_prices() -> str:
    return MarketPricingService().get_formatted_prices()