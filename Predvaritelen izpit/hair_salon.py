target = int(input())

earned_money = 0

while True:
    command = input()

    if command == "closed":
        break

    service_type = input()

    if command == "haircut":
        if service_type == "mens":
            earned_money += 15
        elif service_type == "ladies":
            earned_money += 20
        elif service_type == "kids":
            earned_money += 10

    elif command == "color":
        if service_type == "touch up":
            earned_money += 20
        elif service_type == "full color":
            earned_money += 30

    if earned_money >= target:
        break

if earned_money >= target:
    print("You have reached your target for the day!")
else:
    diff = target - earned_money
    print(f"Target not reached! You need {diff}lv. more.")

print(f"Earned money: {earned_money}lv.")