city = str(input())
sells = float(input())
percentage= -1.1
if city == "Sofia":
    if 0 <= sells <= 500:
        percentage = 0.05
    elif 500 <= sells <= 1000:
        percentage = 0.07
    elif 1000 <= sells <=10000:
        percentage = 0.08
    elif sells > 10000:
        percentage = 0.12
if city == "Varna":
    if 0 <= sells <= 500:
        percentage = 0.045
    elif 500 <= sells <= 1000:
        percentage = 0.075
    elif 1000 <= sells <=10000:
        percentage = 0.10
    elif sells > 10000:
        percentage = 0.13
if city == "Plovdiv":
    if 0 <= sells <= 500:
        percentage = 0.055
    elif 500 <= sells <= 1000:
        percentage = 0.08
    elif 1000 <= sells <=10000:
        percentage = 0.12
    elif sells > 10000:
        percentage = 0.145

if percentage >= 0:
    result = percentage * sells
    print(f"{result:.2f}")
else:
    print("error")
