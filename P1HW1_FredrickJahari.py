# jahari fredrick
# november 3 2026
# P1HW1
# caculate an exponent and add and subtract user-entered intergers.


print("-----Calculating Exponents-----")
print()

base = int(input("Enter an integer as the base value:"))
exponent = int(input("Enter an integer as the exponet:"))

power = base ** exponent

print()
print(base, "raised to the power of", exponent, "is",
      power, "!!")
print()
print("-----Addition and Subtraction-----")
print()


starting_number = int(input("Enter a starting integer: "))
number_to_add = int(input("Enter an integer to add: "))
number_to_subtract = int(input("enter an integer to subtract:"))

result = starting_number + number_to_add - number_to_subtract

print()
print(starting_number, "+", number_to_add, "-",
      number_to_subtract, "is equal to", result)
      
    
