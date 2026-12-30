from datetime import datetime, timezone
from database.db import db


class BaseModel(db.Model):
    """Abstract base model providing shared timestamp behaviour (inheritance + abstraction)."""

    __abstract__ = True
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict:
        """Polymorphic serialization method overridden by subclasses."""
        return {"id": self.id, "created_at": self.created_at.isoformat() if self.created_at else None}


class Farmer(BaseModel):
    """Encapsulates farmer identity and location; inherits id + created_at from BaseModel."""

    __tablename__ = "farmers"
    phone_number = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), default="Smallholder Farmer")
    location = db.Column(db.String(50), nullable=False)
    listings = db.relationship("Listing", backref="farmer", lazy=True)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({"phone_number": self.phone_number, "name": self.name, "location": self.location})
        return data


class Listing(BaseModel):
    """Encapsulates a harvest listing and its lifecycle status."""

    __tablename__ = "listings"
    farmer_id = db.Column(db.Integer, db.ForeignKey("farmers.id"), nullable=False)
    crop_type = db.Column(db.String(50), nullable=False)
    quantity_kg = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="OPEN")

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "farmer_id": self.farmer_id,
            "crop_type": self.crop_type,
            "quantity_kg": self.quantity_kg,
            "status": self.status,
        })
        return data


class MarketPrice(BaseModel):
    """Encapsulates a reference market price for a crop."""

    __tablename__ = "market_prices"
    crop_type = db.Column(db.String(50), unique=True, nullable=False)
    price_ugx_per_kg = db.Column(db.Integer, nullable=False)
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({"crop_type": self.crop_type, "price_ugx_per_kg": self.price_ugx_per_kg})
        return data