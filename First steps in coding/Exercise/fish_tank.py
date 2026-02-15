from math import floor
lenght = int(input())
width = int(input())
height = int(input())
percent = float(input())

volume_in_centimeters = lenght * height * width - (lenght * height * width * (percent / 100))
volume_in_liters = volume_in_centimeters * 0.001

print(volume_in_liters)