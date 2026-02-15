quantity_nylon = int(input())
quantity_paint = int(input())
quantity_thinner = int(input())
hours_for_work = int(input())

nylon_price = quantity_nylon * 1.50
paint_price = quantity_paint * 14.50
thinner_price = quantity_thinner * 5.00
bags_price = 0.40
materials_price = (nylon_price + 3) \
                    + (paint_price + (paint_price * 0.10)) \
                    + thinner_price + bags_price
workers_price = (materials_price * 0.30) * hours_for_work
total_price = materials_price + workers_price
print(total_price)