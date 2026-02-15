number_of_pages = int(input())
pages_per_hour = int(input())
days = int(input())

hours_needed = (number_of_pages / pages_per_hour) / days
print(int(hours_needed))