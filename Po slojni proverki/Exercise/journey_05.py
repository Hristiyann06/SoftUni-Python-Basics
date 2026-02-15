budget = float(input())
season = str(input())

if season == "summer":
    place = "Camp"
elif season == "winter":
    place = "Hotel"

if budget <= 100:
    country = "Bulgaria"
    if season == "summer":
        price = budget * 0.3
    elif season == "winter":
        price = budget * 0.7
elif 100 < budget <= 1000:
    country = "Balkans"
    if season == "summer":
        price = budget * 0.4
    elif season == "winter":
        price = budget * 0.8
elif budget > 1000:
    country = "Europe"
    place = "Hotel"
    if season == "summer" or season == "winter":
        price = budget * 0.9

print(f"Somewhere in {country}")
print(f"{place} - {price:.2f}")