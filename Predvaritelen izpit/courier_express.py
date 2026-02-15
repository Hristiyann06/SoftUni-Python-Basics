weight = float(input())
service = input()
distance = int(input())

price_per_km = 0

if weight < 1:
    price_per_km = 0.03
elif weight < 10:
    price_per_km = 0.05
elif weight < 40:
    price_per_km = 0.10
elif weight < 90:
    price_per_km = 0.15
else:
    price_per_km = 0.20

total_cost = price_per_km * distance


if service == "express":
    markup_rate = 0
    if weight < 1:
        markup_rate = 0.80
    elif weight < 10:
        markup_rate = 0.40
    elif weight < 40:
        markup_rate = 0.05
    elif weight < 90:
        markup_rate = 0.02
    else:
        markup_rate = 0.01

    markup_per_km = price_per_km * markup_rate * weight
    total_cost += markup_per_km * distance

# Output
print(f"The delivery of your shipment with weight of {weight:.3f} kg. would cost {total_cost:.2f} lv.")