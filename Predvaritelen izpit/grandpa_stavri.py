days = int(input())

total_sum = 0
average = 0 
all_litres = 0
for i in range(days):
    rakia_litres = float(input())
    rakia_degree = float(input())
    sum = rakia_litres * rakia_degree
    total_sum += sum
    all_litres += rakia_litres

average = total_sum / all_litres

if average < 38:
    print(f"Liter: {all_litres:.2f}")
    print(f"Degrees: {average:.2f}")
    print("Not good, you shuld baking!")
if 38 <= average <= 42 :
    print(f"Liter: {all_litres:.2f}")
    print(f"Degrees: {average:.2f}")
    print("Super!")
if average > 42:
    print(f"Liter: {all_litres:.2f}")
    print(f"Degrees: {average:.2f}")
    print("Dilution with distilled water!")





