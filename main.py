from steam_api import get_csgo_skin_price, get_multiple_prices
from price_manager import save_price_simple, get_price_simple


def main():
    print("=" * 40)
    print("🎮 CS:GO PRICE TRACKER")
    print("=" * 40)
    
    # Список популярных скинов
    popular_skins = [
        "AK-47 | Redline",
        "AWP | Dragon Lore", 
        "M4A4 | Howl",
        "Knife | Karambit",
        "Gloves | Sport Gloves"
    ]
    
    while True:
        print("\n1. Узнать цену скина")
        print("2. Обновить цены популярных скинов")
        print("3. Показать сохранённые цены")
        print("4. Выход")
        
        choice = input("\nВыберите действие (1-4): ")
        
        if choice == "1":
            skin = input("Введите название скина: ")
            price_data = get_csgo_skin_price(skin)
            
            print(f"\n💰 {skin}")
            print(f"   Цена: ${price_data['price']} {price_data['currency']}")
            
            save = input("Сохранить эту цену? (y/n): ")
            if save.lower() == 'y':
                save_price_simple(skin, price_data['price'])
        
        elif choice == "2":
            print("\n🔄 Обновляю цены...")
            for skin in popular_skins:
                price_data = get_csgo_skin_price(skin)
                save_price_simple(skin, price_data['price'])
                print(f"   ✅ {skin}: ${price_data['price']}")
        
        elif choice == "3":
            print("\n📋 Сохранённые цены:")
            for skin in popular_skins:
                price = get_price_simple(skin)
                print(f"   • {skin}: {price}")
        
        elif choice == "4":
            print("👋 Выход...")
            break
        
        else:
            print("❌ Неверный выбор")

if __name__ == "__main__":
    main()