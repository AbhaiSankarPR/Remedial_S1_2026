import math

a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

discriminant = (b ** 2) - (4 * a * c)

if discriminant > 0:
    root1 = (-b + math.sqrt(discriminant)) / (2 * a)
    root2 = (-b - math.sqrt(discriminant)) / (2 * a)
    print("Two distinct real roots:")
    print(root1)
    print(root2)
elif discriminant == 0:
    root = -b / (2 * a)
    print("One real repeated root:")
    print(root)
else:
    real_part = -b / (2 * a)
    imag_part = math.sqrt(abs(discriminant)) / (2 * a)
    print("Two complex roots:")
    print(f"{real_part} + {imag_part}i")
    print(f"{real_part} - {imag_part}i")