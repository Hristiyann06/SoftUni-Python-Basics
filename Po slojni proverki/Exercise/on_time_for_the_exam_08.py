hour_of_exam = int(input())
minutes_of_exam = int(input())
hour_of_arrival = int(input())
minutes_of_arrival = int(input())

time_of_exam = hour_of_exam * 60 + minutes_of_exam
time_of_arrival = hour_of_arrival * 60 + minutes_of_arrival

if time_of_arrival > time_of_exam:
    print("Late")
    differnce = time_of_arrival - time_of_exam
    if differnce < 60:
        print(f"{differnce} minutes after the start")
    else:
        hours = differnce // 60
        minutes = differnce % 60
        print(f"{hours}:{minutes:02d} hours after the start")
elif time_of_arrival == time_of_exam or time_of_exam - time_of_arrival <= 30:
    print("On time")
    difference = time_of_exam - time_of_arrival
    if difference != 0:
        print(f"{difference} minutes before the start")
    else:
        pass
else:
    print("Early")
    difference = time_of_exam - time_of_arrival
    if difference < 60:
        print(f"{difference} minutes before the start")
    else:
        hours = difference // 60
        minutes = difference % 60
        print(f"{hours}:{minutes:02d} hours before the start")
