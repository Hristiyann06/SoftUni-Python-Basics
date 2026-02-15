a = int(input())
b = int(input())
symbol = str(input())

result = 0

if symbol == "+":
    result = a + b
    print(f"{a} {symbol} {b} = {result} - even" if result % 2 == 0 else f"{a} {symbol} {b} = {result} - odd")

if symbol == "-":
    result = a - b
    print(f"{a} {symbol} {b} = {result} - even" if result % 2 == 0 else f"{a} {symbol} {b} = {result} - odd")

if symbol == "*":
    result = a * b
    print(f"{a} {symbol} {b} = {result} - even" if result % 2 == 0 else f"{a} {symbol} {b} = {result} - odd")

if symbol == "/":
    if b != 0:
        result = a / b
        print(f'{a} / {b} = {result}')
    else:
        print(f'Cannot divide {a} by zero')
              
if symbol == "%":
    if b != 0:
        result = a % b
        print(f'{a} % {b} = {result}')
    else:
        print(f'Cannot divide {a} by zero')