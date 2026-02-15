import sys

n = int(input())
max_number = -sys.maxsize
min_number = sys.maxsize

for _ in range(n):
    quantity = int(input())

    if quantity > max_number:
        max_number = quantity
    
    if quantity < min_number:
        min_number = quantity


print(f"Max number: {max_number}")
print(f"Min number: {min_number}")