from math import ceil

series = str(input())
episode_lenght = int(input())
break_lenght =int(input())

lunch_time = break_lenght / 8
rest = break_lenght / 4

total_time_needed = episode_lenght + lunch_time + rest
time_left = break_lenght - lunch_time - rest
difference = abs(episode_lenght - time_left)
difference = ceil(difference)

if time_left >= episode_lenght:
    print(f"You have enough time to watch {series} and left with {difference} minutes free time.")
else:
    print(f"You don't have enough time to watch {series}, you need {difference} more minutes.")