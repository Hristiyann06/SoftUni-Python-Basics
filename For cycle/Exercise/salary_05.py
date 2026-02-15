number_of_browsers = int(input())
salary = int(input())

for i in range(number_of_browsers):
    browser = input()
    if browser == "Facebook":
        salary -= 150
    elif browser == "Instagram":
        salary -= 100
    elif browser == "Reddit":
        salary -= 50


if salary <= 0:
        print("You have lost your salary.")
else:
        money_left = salary
        print(money_left)