packages_of_pens = int(input())
packages_of_markers = int(input())
liters_of_cleaning_agent = int(input())
discount = int(input())

pen_price = packages_of_pens * 5.80
marker_price = packages_of_markers * 7.20
cleaning_agent_price = liters_of_cleaning_agent * 1.20

total_price = (pen_price + marker_price + cleaning_agent_price) 
total_price_after_discount = total_price - (total_price * (discount / 100))
print(total_price_after_discount)