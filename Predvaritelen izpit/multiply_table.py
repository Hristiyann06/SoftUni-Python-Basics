number = int(input())

last_digit = number % 10
middle_digit = (number // 10) % 10
first_digit = number // 100

for i in range(1, last_digit + 1):
    for j in range(1, middle_digit + 1):
        for k in range(1, first_digit + 1):
            result = i * j * k
            print(f"{i} * {j} * {k} = {result};")
