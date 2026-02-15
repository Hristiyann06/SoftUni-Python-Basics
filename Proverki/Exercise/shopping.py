budget = float(input())
video_card = int(input())
proccessor = int(input())
RAM = int(input())

video_card_price_total = video_card * 250
procecessor_price = (video_card_price_total * 0.35) * proccessor
RAM_price_total = (video_card_price_total * 0.10) * RAM

total_sum = video_card_price_total + procecessor_price + RAM_price_total

if video_card > proccessor:
    total_sum = total_sum - total_sum * 0.15

difference = (budget - total_sum)

if difference > 0:
    print(f'You have {difference:.2f} leva left!')
else:
    print(f'Not enough money! You need {abs(difference):.2f} leva more!')

