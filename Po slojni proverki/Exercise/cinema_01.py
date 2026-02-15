type = str(input())
r = int(input())
c = int(input())

if type == "Premiere":
    price = 12
if type == "Normal":
    price = 7.5
if type == "Discount":
    price = 5

capacity = c * r
total_earnings = capacity * price

print(f"{total_earnings:.2f}")