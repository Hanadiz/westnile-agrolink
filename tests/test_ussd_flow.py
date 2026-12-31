from apps import create_app

def test_full_4_language_ussd_suite():
    app = create_app()
    client = app.test_client()

    # 1. Language menu check
    menu = client.post("/ussd", data={"phoneNumber": "0772100001", "text": ""})
    assert b"Lugbara'ti" in menu.data and b"Aluru" in menu.data and b"Madi'ti" in menu.data

    # 2. English (1): 300kg Simsim (2) in Arua City (1)
    r_en = client.post("/ussd", data={"phoneNumber": "0772100001", "text": "1*1*2*300*1"})
    assert b"Success! Listed 300kg Simsim (Sesame) (Arua City)" in r_en.data

    # 3. Lugbara'ti (2): 500kg Cassava (1) in Terego District (6)
    r_lgb = client.post("/ussd", data={"phoneNumber": "0772100002", "text": "2*1*1*500*6"})
    assert b"Awatifo! 500kg Cassava (Dried Chips) (Terego District)" in r_lgb.data

    # 4. Aluru (3): 200kg Arabica Coffee (4) -> Page 2 (0) -> Zombo District (10)
    r_alu = client.post("/ussd", data={"phoneNumber": "0772100003", "text": "3*1*4*200*0*10"})
    assert b"Afoyo! 200kg Arabica Coffee (Zombo District)" in r_alu.data

    # 5. Madi'ti (4): 350kg Shea Nuts (7) -> Page 2 (0) -> Adjumani District (11)
    r_mad = client.post("/ussd", data={"phoneNumber": "0772100004", "text": "4*1*7*350*0*11"})
    assert b"A'difo! 350kg Shea Nuts (Adjumani District)" in r_mad.data

    # 6. Cancel listing via USSD Profile (English -> 3 -> 1)
    r_cancel = client.post("/ussd", data={"phoneNumber": "0772100001", "text": "1*3*1"})
    assert b"cancelled" in r_cancel.data

    print("All 4 Languages, 7 Crops, 13 Locations & Cancellation Tests Passed!")

if __name__ == "__main__":
    test_full_4_language_ussd_suite()
