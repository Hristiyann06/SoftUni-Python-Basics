number = int(input())

if  0 <= number <= 100:
    bonus_points = 5
elif 100 < number <=1000:
    bonus_points = number / 5
elif number > 1000:
    bonus_points = number / 10
else:
    bonus_points = 0

if number % 2 == 0:
    more_bonus_points = 1
elif number % 5 == 0 and number % 2 >> 0 and number > 0:
    more_bonus_points = 2
else:
    more_bonus_points = 0

total_bonus_points = bonus_points + more_bonus_points
total_sum = number + total_bonus_points

print(total_bonus_points)
print(total_sum)