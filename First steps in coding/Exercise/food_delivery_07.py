quantity_chicken_menu = int(input())
quantity_fish_menu = int(input())
quantity_vegetarian_menu = int(input())

price_chicken_menu = quantity_chicken_menu * 10.35
price_fish_menu = quantity_fish_menu * 12.40
price_vegetarian_menu = quantity_vegetarian_menu * 8.15
delivery_price = 2.50

total_price_for_menus = price_chicken_menu + price_fish_menu + price_vegetarian_menu
desert_price = total_price_for_menus * 0.20
final_price = total_price_for_menus + desert_price + delivery_price 

print(final_price)