trip_price = float(input())
number_of_puzzles = int(input())
number_of_dolls = int(input())
number_of_bears = int(input())
number_of_minions = int(input())
number_of_trucks = int(input())

puzzle_price = 2.60
doll_price = 3
bear_price = 4.10
minion_price = 8.20
truck_price = 2

whole_order = number_of_puzzles + number_of_dolls + number_of_bears + number_of_minions + number_of_trucks
total_price = number_of_puzzles * puzzle_price + number_of_dolls * doll_price + number_of_bears * bear_price + number_of_minions * minion_price + number_of_trucks * truck_price

if whole_order > 50:
    total_price = total_price - total_price / 4
else:
    total_price = total_price

loan = total_price / 10

final_price = total_price - loan

if trip_price < final_price:
    print(f'Yes! {final_price - trip_price:.2f} lv left.')
else:
    print(f'Not enough money! {trip_price - final_price:.2f} lv needed.')
