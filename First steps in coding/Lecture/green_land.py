square_meters = float(input())

price_per_square_meter = 7.61
discount = 0.18

total_price = square_meters * price_per_square_meter
final_price = total_price - (total_price * discount)

print(f"The final price is: {final_price} lv.")
print(f"The discount is: {total_price * discount} lv.")
