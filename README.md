# WestNile AgroLink 🌾📱
**Multilingual USSD & SMS Agricultural Market Linkage Platform for West Nile, Uganda**  
*Submitted for the Pearl of Africa Innovation Series (PAIS) — Arua City & STI Secretariat*

## Overview
WestNile AgroLink connects rural smallholder farmers across **Arua City and all 12 West Nile districts** directly to bulk produce buyers and agro-processors using basic feature phones (`*384*123#`), requiring zero smartphones or internet connectivity.

## Key Features
- **4 Local Languages:** Full USSD & SMS support in **English, Lugbara'ti, Aluru, and Madi'ti**.
- **7 Priority West Nile Crops:** Cassava (Dried Chips), Simsim (Sesame), Raw Honey, Arabica Coffee, Groundnuts, Beans, and Shea Nuts.
- **Complete Sub-Regional Coverage (13 Units):** Arua City, Arua District, Koboko, Madi-Okollo, Maracha, Terego, Yumbe, Nebbi, Pakwach, Zombo, Adjumani, Moyo, and Obongi.
- **Buyer & Processor Web Portal:** Live harvest filtering, editable Arua market reference rates, one-click SMS offer dispatch, CSV export, and an interactive USSD demo simulator.

## Quick Start
```bash
pip install -r requirements.txt
cp .env.example .env
python run.py
```
Open `http://localhost:5000` for the Buyer Portal & Live USSD Simulator, or run `python -m tests.test_ussd_flow` to verify all 4 languages.
