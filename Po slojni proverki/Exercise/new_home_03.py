flowers = str(input())
quantity = int(input())
budget = int(input())

price = 0

if flowers == "Roses":
    price = 5
    if quantity > 80:
        price *= 0.9
if flowers == "Dahlias":
    price = 3.80
    if quantity > 90:
        price *= 0.85
if flowers == "Tulips":
    price = 2.80
    if quantity > 80:
        price *=0.85
if flowers == "Narcissus":
    price = 3
    if quantity < 120:
        price *= 1.15
if flowers == "Gladiolus":
    price = 2.50
    if quantity < 80:
        price *= 1.2
needed_sum = price * quantity
difference = (budget - needed_sum)
if difference >= 0:
    print(f"Hey, you have a great garden with {quantity} {flowers} and {difference:.2f} leva left.")
else:
    print(f"Not enough money, you need {abs(difference):.2f} leva more.")
