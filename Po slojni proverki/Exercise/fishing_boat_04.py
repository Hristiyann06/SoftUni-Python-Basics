budget = int(input())
season = str(input())
fishers = int(input())

if season == "Spring":
    rent_price = 3000
    if fishers <= 6:
        rent_price *= 0.9
    elif 7 <= fishers <= 11:
        rent_price *= 0.85
    elif fishers >= 12:
        rent_price *= 0.75
if season == "Summer":
    rent_price = 4200
    if fishers <= 6:
        rent_price *= 0.9
    elif 7 <= fishers <= 11:
        rent_price *= 0.85
    elif fishers >= 12:
        rent_price *= 0.75
if season == "Autumn":
    rent_price = 4200
    if fishers <= 6:
        rent_price *= 0.9
    elif 7 <= fishers <= 11:
        rent_price *= 0.85
    elif fishers >= 12:
        rent_price *= 0.75
if season == "Winter":
    rent_price = 2600
    if fishers <= 6:
        rent_price *= 0.9
    elif 7 <= fishers <= 11:
        rent_price *= 0.85
    elif fishers >= 12:
        rent_price *= 0.75


if fishers % 2 == 0 and season != "Autumn":
    rent_price = rent_price - rent_price * 0.05
else:
    pass

difference = budget - rent_price

if difference >= 0:
    print(f"Yes! You have {difference:.2f} leva left.")
else:
    print(f"Not enough money! You need {abs(difference):.2f} leva.")