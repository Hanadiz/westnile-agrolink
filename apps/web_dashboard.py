import csv
import io
from flask import Blueprint, render_template, request, redirect, url_for, flash, Response
from database.db import db
from database.models import Farmer, Listing, MarketPrice
from modules.ussd_engine import CROPS, ALL_LOCATIONS, process_ussd_session
from packages.africastalking_client import SMSClient

dashboard_bp = Blueprint("dashboard", __name__)
sms_client = SMSClient()


class ListingFilterService:
    """Encapsulates filtering logic for harvest listings (encapsulation)."""

    def __init__(self, args: dict):
        self.crop = args.get("crop", "")
        self.location = args.get("location", "")
        self.status = args.get("status", "")

    def query(self):
        q = Listing.query.join(Farmer)
        if self.crop:
            q = q.filter(Listing.crop_type == self.crop)
        if self.location:
            q = q.filter(Farmer.location == self.location)
        if self.status:
            q = q.filter(Listing.status == self.status)
        return q.order_by(Listing.created_at.desc())


@dashboard_bp.route("/", methods=["GET"])
def index():
    filter_service = ListingFilterService(request.args)
    listings = filter_service.query().all()
    prices = MarketPrice.query.order_by(MarketPrice.crop_type.asc()).all()

    total_open_kg = sum(l.quantity_kg for l in listings if l.status == "OPEN")
    total_farmers = Farmer.query.count()

    return render_template(
        "dashboard.html",
        listings=listings,
        prices=prices,
        crops=list(CROPS.values()),
        locations=list(ALL_LOCATIONS.values()),
        selected_crop=filter_service.crop,
        selected_location=filter_service.location,
        selected_status=filter_service.status,
        total_open_kg=total_open_kg,
        total_farmers=total_farmers,
    )


@dashboard_bp.route("/export-csv", methods=["GET"])
def export_csv():
    filter_service = ListingFilterService(request.args)
    listings = filter_service.query().all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Listing ID", "Farmer Phone", "District / City", "Crop", "Quantity (kg)", "Status", "Created At (UTC)"])
    for item in listings:
        writer.writerow([
            item.id,
            item.farmer.phone_number,
            item.farmer.location,
            item.crop_type,
            f"{item.quantity_kg:.0f}",
            item.status,
            item.created_at.strftime("%Y-%m-%d %H:%M"),
        ])
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=westnile_harvest_listings.csv"},
    )


@dashboard_bp.route("/offer/<int:listing_id>", methods=["POST"])
def send_offer(listing_id):
    listing = Listing.query.get_or_404(listing_id)
    buyer_name = request.form.get("buyer_name", "Arua Agro-Processor").strip()
    offer_price = request.form.get("offer_price", "").strip()
    listing.status = "MATCHED"
    db.session.commit()

    sms_text = (
        f"AgroLink Buyer Offer: {buyer_name} wants to buy your {listing.quantity_kg:.0f}kg "
        f"{listing.crop_type} at UGX {offer_price}/kg. Call buyer to arrange pickup."
    )
    sms_client.send_sms(listing.farmer.phone_number, sms_text)
    flash(f"SMS offer (UGX {offer_price}/kg) dispatched to {listing.farmer.phone_number}!", "success")
    return redirect(url_for("dashboard.index"))


@dashboard_bp.route("/mark-sold/<int:listing_id>", methods=["POST"])
def mark_sold(listing_id):
    listing = Listing.query.get_or_404(listing_id)
    listing.status = "SOLD"
    db.session.commit()
    flash(f"Listing #{listing.id} ({listing.crop_type}) marked as SOLD.", "success")
    return redirect(url_for("dashboard.index"))


@dashboard_bp.route("/update-price/<int:price_id>", methods=["POST"])
def update_price(price_id):
    price_item = MarketPrice.query.get_or_404(price_id)
    new_price = request.form.get("price_ugx_per_kg", type=int)
    if new_price and new_price > 0:
        price_item.price_ugx_per_kg = new_price
        db.session.commit()
        flash(f"Updated {price_item.crop_type} rate to UGX {new_price:,}/kg.", "success")
    return redirect(url_for("dashboard.index"))


@dashboard_bp.route("/simulate-ussd", methods=["POST"])
def simulate_ussd():
    phone = request.form.get("phone", "0772123456")
    ussd_text = request.form.get("ussd_text", "")
    reply = process_ussd_session(phone, ussd_text)
    flash(f"USSD Simulator Response:\n{reply}", "info")
    return redirect(url_for("dashboard.index"))