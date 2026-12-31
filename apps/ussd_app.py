from flask import Blueprint, request, Response
from modules.ussd_engine import process_ussd_session

ussd_bp = Blueprint("ussd", __name__)


@ussd_bp.route("/ussd", methods=["POST"])
def ussd_webhook():
    phone_number = request.values.get("phoneNumber", "")
    text = request.values.get("text", "")
    response_text = process_ussd_session(phone_number, text)
    return Response(response_text, mimetype="text/plain")