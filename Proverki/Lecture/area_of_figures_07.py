from math import pi

figure = str(input())


if figure == "square":
    square_side = float(input())
    area_square = square_side * square_side
    print(f"{area_square:.3f}")
elif figure == "rectangle":
    rectangle_side_a = float(input())
    rectangle_side_b = float(input())
    area_rectangle = (rectangle_side_a * rectangle_side_b)
    print(f"{area_rectangle:.3f}")
elif figure == "circle":
    radius = float(input())
    area_circle = pi * radius * radius
    print(f"{area_circle:.3f}")
elif figure == "triangle":
    triangle_side = float(input())
    triangle_height = float(input())
    area_triangle = (triangle_side * triangle_height) / 2
    print(f"{area_triangle:.3f}")