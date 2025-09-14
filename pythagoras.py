import math

# First we need to ask the user for their A and B sides of the triangle
a = int(input("A length of the triangle side: "))
b = int(input("B length of the triangle side: "))

# Calculate the hypotenuse (C) using the Pythagorean theorem
c = math.sqrt(a ** 2 + b ** 2)

# Output the result
print(f"C equals to {c} cm")
