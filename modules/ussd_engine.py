from abc import ABC, abstractmethod
from database.db import db
from database.models import Farmer, Listing, MarketPrice
from packages.africastalking_client import SMSClient
from packages.validators import normalize_ug_phone, is_valid_quantity

CROPS = {
    "1": "Cassava (Dried Chips)",
    "2": "Simsim (Sesame)",
    "3": "Raw Honey",
    "4": "Arabica Coffee",
    "5": "Groundnuts (G-nuts)",
    "6": "Beans (Nambale/Yellow)",
    "7": "Shea Nuts",
}

LOCATIONS_PAGE_1 = {
    "1": "Arua City",
    "2": "Arua District",
    "3": "Koboko District",
    "4": "Madi-Okollo District",
    "5": "Maracha District",
    "6": "Terego District",
    "7": "Yumbe District",
}

LOCATIONS_PAGE_2 = {
    "8": "Nebbi District",
    "9": "Pakwach District",
    "10": "Zombo District",
    "11": "Adjumani District",
    "12": "Moyo District",
    "13": "Obongi District",
}

ALL_LOCATIONS = {**LOCATIONS_PAGE_1, **LOCATIONS_PAGE_2}

LANG_MAP = {"1": "en", "2": "lgb", "3": "alu", "4": "mad"}


class LanguagePack(ABC):
    """Abstract base for localized USSD strings (abstraction + polymorphism)."""

    code: str = "en"

    @abstractmethod
    def texts(self) -> dict:
        raise NotImplementedError


class EnglishPack(LanguagePack):
    code = "en"

    def texts(self) -> dict:
        return {
            "main_menu": "CON WestNile AgroLink\n1. List Harvest for Sale\n2. Check Arua Prices\n3. My Profile & Cancel",
            "select_crop": "CON Select Crop:\n1. Cassava\n2. Simsim\n3. Raw Honey\n4. Arabica Coffee\n5. Groundnuts\n6. Beans\n7. Shea Nuts",
            "enter_qty": "CON Enter quantity of {crop} in KG (e.g. 150):",
            "invalid_crop": "END Invalid crop choice. Please dial again.",
            "invalid_qty": "END Invalid weight. Enter a positive number.",
            "loc_p1": "CON Location (1/2):\n1. Arua City\n2. Arua Dist\n3. Koboko\n4. Madi-Okollo\n5. Maracha\n6. Terego\n7. Yumbe\n0. More",
            "loc_p2": "CON Location (2/2):\n8. Nebbi\n9. Pakwach\n10. Zombo\n11. Adjumani\n12. Moyo\n13. Obongi\n00. Back",
            "invalid_loc": "END Invalid location. Please dial again.",
            "success": "END Success! Listed {qty:.0f}kg {crop} ({loc}). Buyer offers will arrive via SMS.",
            "sms_confirm": "AgroLink: {qty:.0f}kg {crop} in {loc} is now live for Arua buyers.",
            "no_profile": "END No listings yet. Dial again and select 1 to sell harvest.",
            "profile_menu": "CON Farmer: {name} ({loc})\nActive Listings: {count}\n1. Cancel Latest Open Listing\n0. Exit",
            "cancelled": "END Your latest open listing has been cancelled.",
            "none_to_cancel": "END No open listings available to cancel.",
            "price_header": "END Arua Market Rates (UGX/kg):",
            "bye": "END Thank you for using WestNile AgroLink.",
        }


class LugbaraPack(LanguagePack):
    code = "lgb"

    def texts(self) -> dict:
        return {
            "main_menu": "CON WestNile AgroLink\n1. E'yo okuzu (Sell)\n2. E'yo be Arua (Prices)\n3. E'yo amani (Profile)",
            "select_crop": "CON Mba E'yo:\n1. Gbanda (Cassava)\n2. Anyu (Simsim)\n3. Awa (Honey)\n4. Kawa (Coffee)\n5. Fulukutu (G-nuts)\n6. Kpokpo (Beans)\n7. Kua (Shea Nuts)",
            "enter_qty": "CON Si kilo {crop} ni (e.g. 150):",
            "invalid_crop": "END E'yo ni ayi ku. Efi obia.",
            "invalid_qty": "END Kilo ni ayi ku. Si namba.",
            "loc_p1": "CON Angu (1/2):\n1. Arua City\n2. Arua Dist\n3. Koboko\n4. Madi-Okollo\n5. Maracha\n6. Terego\n7. Yumbe\n0. E'yo anzi",
            "loc_p2": "CON Angu (2/2):\n8. Nebbi\n9. Pakwach\n10. Zombo\n11. Adjumani\n12. Moyo\n13. Obongi\n00. Vuti",
            "invalid_loc": "END Angu ni ayi ku. Efi obia.",
            "success": "END Awatifo! {qty:.0f}kg {crop} ({loc}) efi ra. E'yo be ni emu SMS ma.",
            "sms_confirm": "AgroLink: {qty:.0f}kg {crop} ({loc}) efi ra Arua ma.",
            "no_profile": "END E'yo okuzu yo. Efi obia mba 1.",
            "profile_menu": "CON {name} ({loc})\nE'yo okuzu: {count}\n1. Ku e'yo okuzu (Cancel)\n0. Fu",
            "cancelled": "END E'yo okuzu ni oku ra.",
            "none_to_cancel": "END E'yo okuzu yo.",
            "price_header": "END E'yo Be Arua (UGX/kg):",
            "bye": "END Awatifo.",
        }


class AluruPack(LanguagePack):
    code = "alu"

    def texts(self) -> dict:
        return {
            "main_menu": "CON WestNile AgroLink\n1. Catu Cam (Sell)\n2. Nen Bei me Arua (Prices)\n3. Profile Para",
            "select_crop": "CON Yer Cam:\n1. Mogo (Cassava)\n2. Nyim (Simsim)\n3. Kic (Honey)\n4. Kawa (Coffee)\n5. Njugu (G-nuts)\n6. Muranga (Beans)\n7. Yao (Shea Nuts)",
            "enter_qty": "CON Ket kilo pa {crop} (e.g. 150):",
            "invalid_crop": "END Yer maber. Dwog cen.",
            "invalid_qty": "END Ket namba pa kilo maber.",
            "loc_p1": "CON Kabedo (1/2):\n1. Arua City\n2. Arua Dist\n3. Koboko\n4. Madi-Okollo\n5. Maracha\n6. Terego\n7. Yumbe\n0. Mukene",
            "loc_p2": "CON Kabedo (2/2):\n8. Nebbi\n9. Pakwach\n10. Zombo\n11. Adjumani\n12. Moyo\n13. Obongi\n00. Dwog",
            "invalid_loc": "END Kabedo pe atir. Dwog cen.",
            "success": "END Afoyo! {qty:.0f}kg {crop} ({loc}) oketere. Jukato bino cwayo SMS.",
            "sms_confirm": "AgroLink: {qty:.0f}kg {crop} i {loc} oketere pi jukato me Arua.",
            "no_profile": "END Cam moko pe. Dwog cen yer 1.",
            "profile_menu": "CON {name} ({loc})\nCam ma oketere: {count}\n1. Kwany Cam (Cancel)\n0. Wok",
            "cancelled": "END Cam ma iketo okwanyere.",
            "none_to_cancel": "END Cam moko pe me kwanyo.",
            "price_header": "END Bei me Arua (UGX/kg):",
            "bye": "END Afoyo matek.",
        }


class MaditiPack(LanguagePack):
    code = "mad"

    def texts(self) -> dict:
        return {
            "main_menu": "CON WestNile AgroLink\n1. E'yo Gwezu (Sell)\n2. E'yo Be Arua (Prices)\n3. Profile Ama",
            "select_crop": "CON Mba E'yo:\n1. Gbanda (Cassava)\n2. Anyu (Simsim)\n3. Awa (Honey)\n4. Kawa (Coffee)\n5. Fulukutu (G-nuts)\n6. Kpokpo (Beans)\n7. Kua (Shea Nuts)",
            "enter_qty": "CON Si kilo {crop} ni (e.g. 150):",
            "invalid_crop": "END E'yo ni ayi ku. Efi obia.",
            "invalid_qty": "END Si namba kilo ni ayi.",
            "loc_p1": "CON Angu (1/2):\n1. Arua City\n2. Arua Dist\n3. Koboko\n4. Madi-Okollo\n5. Maracha\n6. Terego\n7. Yumbe\n0. E'yo anzi",
            "loc_p2": "CON Angu (2/2):\n8. Nebbi\n9. Pakwach\n10. Zombo\n11. Adjumani\n12. Moyo\n13. Obongi\n00. Vuti",
            "invalid_loc": "END Angu ni ayi ku. Efi obia.",
            "success": "END A'difo! {qty:.0f}kg {crop} ({loc}) efi ra. E'yo be ni emu SMS ma.",
            "sms_confirm": "AgroLink: {qty:.0f}kg {crop} ({loc}) efi ra Arua ma.",
            "no_profile": "END E'yo gwezu yo. Efi obia mba 1.",
            "profile_menu": "CON {name} ({loc})\nE'yo gwezu: {count}\n1. Ku e'yo gwezu (Cancel)\n0. Fu",
            "cancelled": "END E'yo gwezu ni oku ra.",
            "none_to_cancel": "END E'yo gwezu yo.",
            "price_header": "END E'yo Be Arua (UGX/kg):",
            "bye": "END A'difo.",
        }


LANG_PACKS = {
    "en": EnglishPack(),
    "lgb": LugbaraPack(),
    "alu": AluruPack(),
    "mad": MaditiPack(),
}


class UssdSession:
    """Encapsulates a single USSD session (encapsulation)."""

    def __init__(self, phone_number: str, text: str):
        self.phone = normalize_ug_phone(phone_number)
        self.steps = text.strip().split("*") if text else []
        self.lang_code = LANG_MAP.get(self.steps[0]) if self.steps else None
        self.sms = SMSClient()

    @property
    def pack(self) -> LanguagePack:
        return LANG_PACKS.get(self.lang_code, EnglishPack())

    def format_prices(self) -> str:
        prices = MarketPrice.query.all()
        if not prices:
            return "END Market prices unavailable."
        t = self.pack.texts()
        lines = [t["price_header"]]
        for p in prices:
            lines.append(f"- {p.crop_type}: {p.price_ugx_per_kg:,}")
        return "\n".join(lines)

    def handle(self) -> str:
        steps, phone = self.steps, self.phone

        if not steps or steps == [""]:
            return "CON WestNile AgroLink\nSelect Language:\n1. English\n2. Lugbara'ti\n3. Aluru\n4. Madi'ti"

        if not self.lang_code:
            return "END Invalid choice. Dial again and select 1, 2, 3, or 4."

        t = self.pack.texts()

        if len(steps) == 1:
            return t["main_menu"]

        action = steps[1]

        if action == "2":
            return self.format_prices()

        if action == "3":
            return self._handle_profile(steps, phone, t)

        if action == "1":
            return self._handle_listing(steps, phone, t)

        return "END Invalid option."

    def _handle_profile(self, steps, phone, t) -> str:
        farmer = Farmer.query.filter_by(phone_number=phone).first()
        if not farmer:
            return t["no_profile"]
        if len(steps) == 2:
            return t["profile_menu"].format(name=farmer.name, loc=farmer.location, count=len(farmer.listings))
        if len(steps) == 3 and steps[2] == "1":
            latest_open = Listing.query.filter_by(farmer_id=farmer.id, status="OPEN").order_by(Listing.id.desc()).first()
            if not latest_open:
                return t["none_to_cancel"]
            db.session.delete(latest_open)
            db.session.commit()
            return t["cancelled"]
        return t["bye"]

    def _handle_listing(self, steps, phone, t) -> str:
        if len(steps) == 2:
            return t["select_crop"]
        if len(steps) == 3:
            if steps[2] not in CROPS:
                return t["invalid_crop"]
            return t["enter_qty"].format(crop=CROPS[steps[2]])
        if len(steps) == 4:
            if not is_valid_quantity(steps[3]):
                return t["invalid_qty"]
            return t["loc_p1"]
        if len(steps) >= 5:
            if steps[-1] == "0":
                return t["loc_p2"]
            if steps[-1] == "00":
                return t["loc_p1"]

            crop = CROPS.get(steps[2])
            qty = float(steps[3])
            location = ALL_LOCATIONS.get(steps[-1])
            if not (crop and location):
                return t["invalid_loc"]

            farmer = Farmer.query.filter_by(phone_number=phone).first()
            if not farmer:
                farmer = Farmer(phone_number=phone, location=location)
                db.session.add(farmer)
                db.session.flush()
            else:
                farmer.location = location

            db.session.add(Listing(farmer_id=farmer.id, crop_type=crop, quantity_kg=qty))
            db.session.commit()

            self.sms.send_sms(phone, t["sms_confirm"].format(qty=qty, crop=crop, loc=location))
            return t["success"].format(qty=qty, crop=crop, loc=location)

        return "END Invalid option."


def process_ussd_session(phone_number: str, text: str) -> str:
    """Backwards-compatible entry point used by the USSD webhook and tests."""
    return UssdSession(phone_number, text).handle()