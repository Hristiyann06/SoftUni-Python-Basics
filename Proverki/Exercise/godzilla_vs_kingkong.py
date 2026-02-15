film_budget = float(input())
statists = int(input())
equipment_price = float(input())

total_equipment_price = equipment_price * statists
decor = film_budget / 10

if statists > 150:
    total_equipment_price = total_equipment_price - total_equipment_price / 10
else:
    total_equipment_price = total_equipment_price

total_price = decor + total_equipment_price

difference = (film_budget - total_price)

if difference > 0:
    print("Action!")
    print(f'Wingard starts filming with {(difference):.2f} leva left.')
else:
    print("Not enough money!")
    print(f'Wingard needs {abs(difference):.2f} leva more.')
