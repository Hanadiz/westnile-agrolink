from database.db import db
from database.models import Farmer, Listing, MarketPrice


class DatabaseSeeder:
    """Encapsulates initial database seeding logic."""

    DEFAULT_PRICES = {
        "Cassava (Dried Chips)": 1200,
        "Simsim (Sesame)": 4800,
        "Raw Honey": 15000,
        "Arabica Coffee": 8500,
        "Groundnuts (G-nuts)": 5500,
        "Beans (Nambale/Yellow)": 3800,
        "Shea Nuts": 2500,
    }

    def run(self) -> None:
        if MarketPrice.query.first():
            return

        for crop, price in self.DEFAULT_PRICES.items():
            db.session.add(MarketPrice(crop_type=crop, price_ugx_per_kg=price))

        farmer = Farmer(phone_number="+256772000111", name="Grace Candiru", location="Arua City")
        db.session.add(farmer)
        db.session.flush()

        db.session.add(Listing(farmer_id=farmer.id, crop_type="Simsim (Sesame)", quantity_kg=250.0))
        db.session.commit()


def seed_initial_data() -> None:
    """Backwards-compatible wrapper used by the app factory."""
    DatabaseSeeder().run()