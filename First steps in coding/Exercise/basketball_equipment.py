annual_tax = int(input())

shoes = annual_tax - (annual_tax * 0.4)
jersey = shoes - (shoes * 0.2)
ball = jersey / 4
accessories = ball / 5

total_sum = annual_tax + shoes + jersey + ball + accessories

print(total_sum)