import json

def save_price_simple(skin_name, price):
    try:
        with open('prices.json', 'r') as f:
            prices = json.load(f)
    except:
        prices = {}
    
    prices[skin_name] = price
    
    with open('prices.json', 'w') as f:
        json.dump(prices, f, indent=2)
    
    print(f"✅ Сохранено: {skin_name} = ${price}")

def get_price_simple(skin_name):
    try:
        with open('prices.json', 'r') as f:
            prices = json.load(f)
            return prices.get(skin_name, "❌ Скин не найден")
    except:
        return "❌ Файл prices.json не существует"
    