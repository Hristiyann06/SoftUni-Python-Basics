
deposit = float(input())
months_of_deposit = int(input())
annual_interest_rate = float(input())
annual_interest_rate = deposit * (annual_interest_rate / 100)
monthly_interest = annual_interest_rate / 12
sum = deposit + months_of_deposit * monthly_interest
print(sum)
