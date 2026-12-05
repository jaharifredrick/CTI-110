# jahari Fredrick
# dec 4, 2026
# P2LAB2
# find how much gas vehicle needs for a road trip

vehicles = {

     "camaro": 18.21,
    "prius": 52.36,
    "model s": 110,
    "silverado": 26

} 



keys = vehicles.keys()
print(keys)

vehicle = input("\nEnter a vehicle to see its MPG: ").strip().lower()
mpg = vehicles[vehicle]

print(f"\nThe {vehicle.title()} gets {mpg} mpg.")

miles = float(input(f"\nHow many miles will you drive the {vehicle.title()}? "))
gallons = miles / mpg

print(f"\n{gallons:.2f} gallon(s) of gas are needed to drive the {vehicle.title()} {miles} miles.")