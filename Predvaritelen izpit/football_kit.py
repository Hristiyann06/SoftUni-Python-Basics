jersey_price = float(input())
winning_price = float(input())

shorts_price = jersey_price * 0.75
socks_price = shorts_price * 0.20
shoes_price = (jersey_price + shorts_price) * 2
discount_percentage = 0.15

total_price = (jersey_price + shorts_price + socks_price + shoes_price) 
final_price = total_price - (total_price * discount_percentage)

money_needed = winning_price - final_price
if final_price >= winning_price:
    print("Yes, he will earn the world-cup replica ball!")
    print(f"His sum is {final_price:.2f} lv.")
else:
    print("No, he will not earn the world-cup replica ball.")
    print(f"He needs {money_needed:.2f} lv. more.")