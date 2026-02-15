name_of_actor = input()
points_from_academy = float(input())
number_of_judges = int(input())

for i in range(number_of_judges):
    judje_name = input()
    points_from_judge = float(input())
    points_from_academy += (len(judje_name) * points_from_judge) / 2
    if points_from_academy > 1250.5:
        break

   
   
if points_from_academy > 1250.5:
        print(f"Congratulations, {name_of_actor} got a nominee for leading role with {points_from_academy:.1f}!")
else:
        needed_points = 1250.5 - points_from_academy
        print(f"Sorry, {name_of_actor} you need {needed_points:.1f} more!")