lily_years = int(input())
washing_machine_price = float(input())
toy_price = int(input())
money = 0

for i in range(1, lily_years + 1):
    if i % 2 == 0:
        money += (10 * (i // 2)) - 1
    else:
        money += toy_price

if money >= washing_machine_price:
    N = money - washing_machine_price
    print(f"Yes! {N:.2f}")
else:
    M = washing_machine_price - money
    print(f"No! {M:.2f}")
