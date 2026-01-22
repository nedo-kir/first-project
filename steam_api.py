import time

def get_csgo_skin_price(skin_name="AK-47 | Redline"):
    mock_prices = {
        "AK-47 | Redline": {"price": 15.50, "currency": "USD"},
        "AWP | Dragon Lore": {"price": 1850.00, "currency": "USD"},
        "M4A4 | Howl": {"price": 3200.00, "currency": "USD"},
        "Gloves | Sport Gloves": {"price": 450.00, "currency": "USD"},
        "Knife | Karambit": {"price": 800.00, "currency": "USD"}
    }
    
    print(f"🔍 Ищу цену для: {skin_name}")
    time.sleep(0.1)
    
    if skin_name in mock_prices:
        return mock_prices[skin_name]
    else:
        import random
        price = round(random.uniform(5, 100), 2)
        return {"price": price, "currency": "USD", "estimated": True}

def get_multiple_prices(skin_list):
    results = {}
    for skin in skin_list:
        results[skin] = get_csgo_skin_price(skin)
        time.sleep(0.1)
    return results

if __name__ == "__main__":
    print("Тест модуля")
    print(get_csgo_skin_price("AK-47 | Redline"))