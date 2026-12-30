from datetime import datetime, timezone
from database.db import db

class Farmer(db.Model):
    __tablename__ = "farmers"
    id = db.Column(db.Integer, primary_key=True)
    phone_number = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), default="Smallholder Farmer")
    location = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    listings = db.relationship("Listing", backref="farmer", lazy=True)

class Listing(db.Model):
    __tablename__ = "listings"
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey("farmers.id"), nullable=False)
    crop_type = db.Column(db.String(50), nullable=False)
    quantity_kg = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="OPEN")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

class MarketPrice(db.Model):
    __tablename__ = "market_prices"
    id = db.Column(db.Integer, primary_key=True)
    crop_type = db.Column(db.String(50), unique=True, nullable=False)
    price_ugx_per_kg = db.Column(db.Integer, nullable=False)
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
