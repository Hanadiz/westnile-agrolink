from database.db import db
from database.models import Farmer, Listing, MarketPrice

def seed_initial_data():
    if MarketPrice.query.first():
        return

    prices = [
        MarketPrice(crop_type="Cassava (Dried Chips)", price_ugx_per_kg=1200),
        MarketPrice(crop_type="Simsim (Sesame)", price_ugx_per_kg=4800),
        MarketPrice(crop_type="Raw Honey", price_ugx_per_kg=15000),
        MarketPrice(crop_type="Arabica Coffee", price_ugx_per_kg=8500),
        MarketPrice(crop_type="Groundnuts (G-nuts)", price_ugx_per_kg=5500),
        MarketPrice(crop_type="Beans (Nambale/Yellow)", price_ugx_per_kg=3800),
        MarketPrice(crop_type="Shea Nuts", price_ugx_per_kg=2500),
    ]
    db.session.add_all(prices)

    sample_farmer = Farmer(phone_number="+256772000111", name="Grace Candiru", location="Arua City")
    db.session.add(sample_farmer)
    db.session.flush()

    sample_listing = Listing(farmer_id=sample_farmer.id, crop_type="Simsim (Sesame)", quantity_kg=250.0)
    db.session.add(sample_listing)
    db.session.commit()
