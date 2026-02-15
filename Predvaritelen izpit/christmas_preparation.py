paper_rolls = int(input())
cloth_rolls = int(input())
glue_litres = float(input())
discount_percentage = int(input())

paper_price_per_roll = 5.80
cloth_price_per_roll = 7.20
glue_price_per_litres = 1.20

total_price = (paper_price_per_roll * paper_rolls) + (cloth_price_per_roll * cloth_rolls) + (glue_price_per_litres * glue_litres)

price_after_discount = total_price - (total_price * (discount_percentage / 100))
formatted = f"{price_after_discount:.3f}"
print(formatted)
