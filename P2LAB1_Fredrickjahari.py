#  jahari fredrick
# november 26, 2026
# P2Lab- Circle calc
# caculating the diameter circumference and the area of the circle


# pseudocode
# ask the user for the radius and convert it to a float 
# calculate the diameter the circumfernce and the area 
# Display the results with 1, 2, and 3, decimal places.


import math


radius = float(input("what is the radius of the circle?"))

diameter = 2 * radius
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

print(f"\nThe diameter of the circle is {diameter:.1f}")
print(f"\nThe circumference of the circle is {circumference:.2f}")
print(f"\nThe area of the circle is {area:.3f}")