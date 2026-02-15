from math import inf

n = int(input())
total_sum = 0
max_num = -inf
for i in range(n):
    new_numbers = int(input())
    total_sum += new_numbers
    if new_numbers > max_num:
        max_num = new_numbers
    
if max_num == total_sum - max_num:
    print("Yes")
    print(f"Sum = {max_num}")
else:
    diff = abs(max_num - (total_sum - max_num))
    print("No")
    print(f"Diff = {diff}") 
    