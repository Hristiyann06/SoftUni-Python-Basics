number_of_tournaments = int(input())
starting_points = int(input())
total_points = 0
tournaments_won = 0
for tournament in range(number_of_tournaments):
    stage = input()
    if stage == "W":
        tournaments_won += 1
        total_points += 2000
    elif stage == "F":
        total_points += 1200
    elif stage == "SF":
        total_points += 720

total_points += starting_points
average_points = (total_points - starting_points) / number_of_tournaments
win_percentage = (tournaments_won / number_of_tournaments) * 100
print(f"Final points: {total_points}")
print(f"Average points: {int(average_points)}")
print(f"{win_percentage:.2f}%")